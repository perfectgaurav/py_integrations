import datetime
import pytest
from Core.utilities.file_reader import get_absolute_framework
from Reporter.driven_reporter.create_report import CreateReport
from Reporter.driven_reporter.create_graph import CreateGraph
from Reporter.email_reporter.email_reporter import EMailReporter
from Reporter.rally_reporter.rally_reporter import RallyReport
from Reporter.slack_reporter.slack_reporter import SlackReport
from Reporter.teams_reporter.teams_reporter import TeamsReport
from Reporter.jira_reporter.jira_reporter import JiraReport
from collections import defaultdict


# Dictionary to store test case durations grouped by test class
test_durations_by_class = defaultdict(list)
# @pytest.hookimpl(tryfirst=True, hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     rep = outcome.get_result()
#     if rep.when == "call":
#         print("REP-- ", (rep.nodeid).split(":")[2])
#         class_name = (rep.nodeid).split(":")[2]  # Get the name of the test class
#         test_durations_by_class[class_name].append(round(rep.duration, 2))


@pytest.fixture(scope="session", autouse=True)
def create_test_duration_lists(request):
    yield
    # Create variables dynamically for each test class
    for class_name, durations in test_durations_by_class.items():
        # Assign the list of durations to a variable with the class name
        globals()[class_name] = durations


@pytest.fixture(scope="session", autouse=True)
def print_test_durations(request):
    yield
    print("\nTest Durations by Class:")
    for class_name, durations in test_durations_by_class.items():
        print(f"{class_name} = {durations}")
# Initialize various reporter objects
customized_report = CreateReport()


# Hook to capture and store test results during test execution
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
    if rep.when == 'setup' and rep.skipped:
        item.session.results[item] = rep
    elif rep.when == 'call':
        item.session.results[item] = rep
        print("REP-- ", (rep.nodeid).split(":")[2])
        class_name = (rep.nodeid).split(":")[2]  # Get the name of the test class
        test_durations_by_class[class_name].append(round(rep.duration, 2))


# Fixture to summarize and report test results
@pytest.fixture(scope='function', autouse=True)
def summary_report(request):
    yield
    if request.node.rep_setup.passed and request.node.rep_call.failed:
        summarize_result(request)


# Function to initialize the test session
def pytest_sessionstart(session):
    session.start_date = datetime.datetime.now()
    session.results = dict()


# Function to finalize the test session and generate reports
def pytest_sessionfinish(session):
    customized_report.create_report_output(session,test_durations_by_class)
    start_date = session.start_date
    end_date = datetime.datetime.now()

    # Create and send reports to Driven Report, Teams, Slack, and Email
    driven_report = CreateGraph()
    driven_report.generate_graph(session)

    teams_report = TeamsReport()
    teams_report.create_teams_message_and_send(session, start_date, end_date)

    slack_report = SlackReport()
    slack_report.create_slack_message_and_send(session, start_date, end_date)

    email_report = EMailReporter()
    email_report.send_email(session, start_date, end_date)


# Function to summarize the test results and attach them to Allure report
def summarize_result(results):
    # Create a path to the result_model.html file
    test_case = results.fspath.purebasename
    path = get_absolute_framework('Core\\utilities\\html_attachment\\result_model.html')
    html = open(path, "r")
    file_text = ""
    for line in html.readlines():
        file_text += line.strip()
    html.close()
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

    # Attach summary report to Allure , Customized Report and create Jira and Rally issues
    test_case_name = results.keywords.node.location[2]
    customized_report.attach(summary_report, name=test_case_name, type_attachment="HTML")

    jira_report = JiraReport()
    jira_report.create_jira_issue(results)

    rally_report = RallyReport()
    rally_report.create_rally_issue(results)
