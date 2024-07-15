import datetime
import inspect
import os
import pytest
from collections import defaultdict
from Core.utilities.file_reader import get_absolute_framework, get_absolute
from Reporter.driven_reporter.create_report import CreateReport
from Reporter.driven_reporter.create_graph import CreateGraph
from Reporter.email_reporter.email_reporter import EMailReporter
from Reporter.rally_reporter.rally_reporter import RallyReport
from Reporter.slack_reporter.slack_reporter import SlackReport
from Reporter.teams_reporter.teams_reporter import TeamsReport
from Reporter.jira_reporter.jira_reporter import JiraReport

from Project_Selenium.espo_pom_tests.Config.EspoConfigHolder import EspoConfigHolder

# Dictionary to store test case durations grouped by test class
test_durations_by_class = defaultdict(list)


@pytest.fixture(scope="session", autouse=True)
def create_test_duration_lists(request):
    yield
    # Create variables dynamically for each test class
    for class_name, durations in test_durations_by_class.items():
        # Assign the list of durations to a variable with the class name
        globals()[class_name] = durations


# Initialize various reporter objects
customized_report = CreateReport()


# Hook to capture and store test results during test execution
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
    if not hasattr(item.session, 'results'):
        item.session.results = {}
    if rep.when == 'setup' and rep.skipped:
        item.session.results[item.nodeid] = rep
    elif rep.when == 'call':
        item.session.results[item.nodeid] = rep
        class_name = (rep.nodeid).split(":")[2]  # Get the name of the test class
        test_durations_by_class[class_name].append(round(rep.duration, 2))


# Fixture to summarize and report test results
@pytest.fixture(scope='function', autouse=True)
def summary_report(request):
    yield
    if hasattr(request.node, 'rep_setup') and request.node.rep_setup.passed and hasattr(request.node,
                                                                                        'rep_call') and request.node.rep_call.failed:
        summarize_result(request)


# Function to initialize the test session
def pytest_sessionstart(session):
    session.start_date = datetime.datetime.now()
    session.results = {}


# Function to finalize the test session and generate reports
def pytest_sessionfinish(session):
    start_date = session.start_date
    end_date = datetime.datetime.now()
    execution_time = end_date - start_date
    customized_report.create_report_output(session, execution_time, test_durations_by_class)

    caller_frame = inspect.stack()[1]
    # Extract the file path from the frame
    caller_file_path = caller_frame[1]
    project_path = caller_file_path

    logs_path = get_absolute(relative_path=EspoConfigHolder.get_instance().logs_directory, project_path=project_path)

    def read_log_file(logs_directory):
        log_files = sorted(os.listdir(logs_directory))
        latest_log_file = os.path.join(logs_directory, log_files[-1])
        with open(latest_log_file, 'r') as file:
            log_content = file.read()
        return log_content

    html_path = get_absolute_framework('Core\\utilities\\html_attachment\\logs.html')
    with open(html_path, 'r') as html_open:
        html_text = "".join(line.strip() for line in html_open)

    logs = read_log_file(logs_path).replace('\n', '<br>')
    code_replace = html_text.replace("{LOGS}", logs)

    customized_report.attach(code_replace, 'Logs', type_attachment="HTML")

    # Create and send reports to Driven Report, Teams, Slack, and Email
    driven_report = CreateGraph()
    driven_report.generate_graph(session)

    teams_report = TeamsReport()
    teams_report.create_teams_message_and_send(session, start_date, end_date)

    slack_report = SlackReport()
    slack_report.create_slack_message_and_send(session, start_date, end_date)

    email_report = EMailReporter()
    email_report.send_email(session, start_date, end_date)

    jira_report = JiraReport()
    jira_report.create_jira_issue(collect_failed_test_results(session.results))


# Function to summarize the test results and attach them to Allure report
def summarize_result(results):
    # Create a path to the result_model.html file
    test_case = results.fspath.purebasename
    path = get_absolute_framework('Core\\utilities\\html_attachment\\result_model.html')
    with open(path, "r") as html:
        file_text = "".join(line.strip() for line in html)

    # Check if the node has the 'result' attribute
    if not hasattr(results.node, 'result'):
        results.node.result = []

    # Create summary rows and column names based on the test case type
    if "format" in test_case.lower():
        summary = "".join(f"<tr><td>{result.expected}</td>"
                          f"<td>{result.actual}</td>"
                          f"<td>{result.column}</td>"
                          f"<td>{result.table}</td>"
                          f"<td>{result.reason}</td>"
                          f"</tr>" for result in results.node.result)
        column_name = """<th>Expected Pattern</th>
                         <th>Actual</th>
                         <th>Column Name</th>
                         <th>Table Name</th>
                         <th>Reason</th>"""
    else:
        summary = "".join(
            f"<tr>{'' if all(result.expected is None for result in results.node.result) else '<td>' + str(result.expected) + '</td>'}"
            f"<td>{result.actual}</td>"
            f"{'' if all(result.column is None for result in results.node.result) else '<td>' + str(result.column) + '</td>'}"
            f"{'' if all(result.table is None for result in results.node.result) else '<td>' + str(result.table) + '</td>'}"
            f"<td>{result.reason}</td>"
            f"</tr>" for result in results.node.result)
        if all(result.column is None for result in results.node.result) and all(
                result.table is None for result in results.node.result):
            column_name = """<th>Expected</th>
                             <th>Actual</th>
                             <th>Reason</th>"""
        elif all(result.column is None for result in results.node.result):
            column_name = """<th>Expected</th>
                             <th>Actual</th>
                             <th>Table Name</th>
                             <th>Reason</th>"""
        elif all(result.table is None for result in results.node.result):
            column_name = """<th>Expected</th>
                             <th>Actual</th>
                             <th>Column Name</th>
                             <th>Reason</th>"""
        elif all(result.expected is None for result in results.node.result):
            column_name = """<th>Actual</th>
                             <th>Column Name</th>
                             <th>Table Name</th>
                             <th>Reason</th>"""
        else:
            column_name = """<th>Expected</th>
                             <th>Actual</th>
                             <th>Column Name</th>
                             <th>Table Name</th>
                             <th>Reason</th>"""

    # Replace placeholders in the HTML template with actual data
    summary_report = file_text.replace("{TABLE_ROWS}", summary).replace("{ROWS_NAME}", column_name)

    # Attach summary report to Allure, Customized Report and create Jira and Rally issues
    test_case_name = results.keywords.node.location[2]
    customized_report.attach(summary_report, name=test_case_name, type_attachment="HTML")

    jira_report = JiraReport()
    jira_report.create_jira_issue(extract_failed_test_results(results))

    rally_report = RallyReport()
    rally_report.create_rally_issue(results)


def extract_failed_test_results(request):
    failed_results = {
        'test_results': []
    }
    nodeid = request.node.nodeid
    rep = request.node.rep_call
    if rep.failed:
        failed_results['test_results'].append({
            'expected': rep.longreprtext,  # Example of what you might want to include
            'actual': str(rep.outcome),
            'reason': rep.longreprtext,
            'failed': True,
            'head_line': nodeid.split('::')[-1]  # Use the test name as the headline
        })
    return failed_results


def collect_failed_test_results(session_results):
    failed_results = {}
    for nodeid, rep in session_results.items():
        if rep.when == 'call' and rep.failed:
            failed_results[nodeid] = {
                'test_results': [{
                    'expected': rep.longreprtext,  # Example of what you might want to include
                    'actual': str(rep.outcome),
                    'reason': rep.longreprtext,
                    'failed': True,
                    'head_line': nodeid.split('::')[-1]  # Use the test name as the headline
                }]
            }
    return failed_results
