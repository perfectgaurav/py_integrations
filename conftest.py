import datetime
import allure
import pytest
from Core.Util.file_reader import get_absolute_framework
from Reporter.customize_reporter.create_report import CreateReport
from Reporter.email_reporter.mail_reporter import EMailReporter
from Reporter.rally_reporter.rally_reporter import RallyReport
from Reporter.slack_reporter.report_slack import SlackReport
from allure_commons.types import AttachmentType
from Reporter.teams_report.client_teams import TeamsReport
from Reporter.jira_bug_logging.jira_reporter import JiraReport
from Reporter.jira_bug_logging.Config.jira_config import JiraConfiguration
from Reporter_Config.config import ReporterConfiguration
from Reporter.results_in_DB.Config.db_config import DBConfiguration
from Reporter.results_in_DB.DB_reporter import DBReporter

# Initialize configuration
jira_config = JiraConfiguration()
reporter_config = ReporterConfiguration()
db_config = DBConfiguration()


# Hook to capture test results and store them
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()

    # Set a report attribute for each phase of a call: setup, call, teardown
    setattr(item, "rep_" + rep.when, rep)
    if rep.when == 'setup' and rep.skipped:
        item.session.results[item] = rep
    elif rep.when == 'call':
        item.session.results[item] = rep


# Fixture to generate summary report
@pytest.fixture(scope='function', autouse=True)
def summary_report(request):
    yield
    if request.node.rep_setup.passed and request.node.rep_call.failed:
        summarize_result(request)


# Function to capture test session start time
def pytest_sessionstart(session):
    session.start_date = datetime.datetime.now()
    session.results = dict()


# Function to send Teams report after test session finishes
def pytest_sessionfinish(session):
    cr = CreateReport()
    cr.create_report_output(session)
    start_date = session.start_date
    end_date = datetime.datetime.now()

    # Collect failed, passed, and skipped test names
    failed_test_name = [result.head_line for result in session.results.values() if result.failed]
    passed_test_name = [result.head_line for result in session.results.values() if result.passed]
    skipped_test_case_name = [result.head_line for result in session.results.values() if result.skipped]

    # Calculate total test count
    total_amount = len(skipped_test_case_name) + len(failed_test_name) + len(passed_test_name)
    teams_config = reporter_config.json_config("teams_config")
    # Create a TeamsReport instance
    teams_report = TeamsReport(teams_config["teams_report_url"])
    # Create and send the Teams message
    teams_report.create_teams_message_and_send(start_date=start_date, end_date=end_date, total_count=total_amount,
                                               failed=failed_test_name, passed=passed_test_name,
                                               skipped=skipped_test_case_name)

    slack_config = reporter_config.json_config("slack_config")
    slack_report = SlackReport(slack_config["slack_token"], slack_config["slack_channel"])
    slack_report.create_slack_message_and_send(start_date=start_date, end_date=end_date,
                                               failed=failed_test_name, passed=passed_test_name,
                                               skipped=skipped_test_case_name)

    email_config = reporter_config.json_config("email_config")
    mail_reporter = EMailReporter()
    mail_reporter.send_email(sender_email=email_config["sender_email"],
                             sender_password=email_config["sender_password"],
                             recipient_email=email_config["recipient_email"],
                             smtp_server=email_config["smtp_server"],
                             smtp_port=email_config["smtp_port"],
                             start_date=start_date,
                             end_date=end_date,
                             total_cases=total_amount,
                             passed=len(passed_test_name),
                             failed=len(failed_test_name),
                             skipped=len(skipped_test_case_name))

    dbtype = db_config.json_config("db_type")
    database_config = db_config.json_config(f"{dbtype}")
    database_reporter = DBReporter(database_type=dbtype)
    database_reporter.check_and_create_database(database_name=database_config['database'],
                                                total_test_cases=total_amount, passed=len(passed_test_name),
                                                failed=len(failed_test_name), skipped=len(skipped_test_case_name),
                                                test_case_name=[result.head_line for result in session.results.values()],
                                                result=[result.outcome for result in session.results.values()],
                                                start_execution=start_date, end_execution=end_date)


# Function to summarize the test results and attach them to Allure report
def summarize_result(results):
    # Create a path to the result_model.html file
    test_case = results.fspath.purebasename
    path = get_absolute_framework('Reporter\\html_attachment\\result_model.html')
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

    summary_report = file_text.replace("{TABLE_ROWS}", summary).replace("{ROWS_NAME}", column_name)
    allure.attach(summary_report, name="Summary", attachment_type=AttachmentType.HTML)

    jira_config = reporter_config.json_config("jira_config")
    jira_report = JiraReport()
    jira_report.create_jira_issue(results=results,
                                  jira_report_url=jira_config['jira_report_url'],
                                  username=jira_config['username'],
                                  password=jira_config['password'],
                                  project_key=jira_config['project_key'],
                                  severity=jira_config['severity'],
                                  detected_phase=jira_config['detected_phase'],
                                  injected_phase=jira_config['injected_phase']
                                  )

    rally_config = reporter_config.json_config("rally_config")
    rally_report = RallyReport()
    rally_report.create_rally_issue(results=results,
                                    server=rally_config['server'],
                                    user=rally_config['user'],
                                    password=rally_config['password'],
                                    api_key=rally_config['api_key'],
                                    workspace=rally_config['workspace'],
                                    project=rally_config['project'],
                                    priority=rally_config['priority'],
                                    severity=rally_config['severity'])
