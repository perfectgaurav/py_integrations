import datetime
from collections import defaultdict
import pytest
from Core.reporting.api.IReportManager import IReportManager
from Core.reporting.api.TestReportLogger import TestReportLogger
from Core.reporting.api.TestStatus import TestStatus
from Core.utilities.ScreenshotUtility import ScreenshotUtility
from Reporter.allure_reporter.allure_report import AllureReporter
from Reporter.driven_reporter.create_graph import CreateGraph
from Reporter.driven_reporter.create_report import *
from Reporter.driven_reporter.create_report import CreateReport
from Reporter.email_reporter.email_reporter import EMailReporter
from Reporter.jira_reporter.jira_reporter import JiraReport
from Reporter.rally_reporter.rally_reporter import RallyReport
from Reporter.slack_reporter.slack_reporter import SlackReport
from Reporter.teams_reporter.teams_reporter import TeamsReport
from Reporter.testrail_reporter.testrail_reporter import TestRailReport
from Reporter.zephyr_reporter.listeners.ZephyrListener import ZephyrListener
from Reporter.xray_cloud_reporter.listeners.XrayCloudListeners import XrayCloudListener
from Reporter.testrail_reporter.listeners.TestRailListeners import TestRailListener
from Project_Selenium.espo_pom_tests.Config.EspoConfigHolder import EspoConfigHolder
from Reporter.database_reporter.db_reporter import DatabaseResults

# Dictionary to store test case durations grouped by test class
test_durations_by_class = defaultdict(list)
xray_listener = XrayCloudListener()
customized_report = CreateReport()
driven_report = CreateGraph()
teams_report = TeamsReport()
slack_report = SlackReport()
email_report = EMailReporter()
jira_report = JiraReport()
rally_report = RallyReport()
zephyr_listener = ZephyrListener()


# ----Initialize Xray Reporter-------
@pytest.fixture(scope="session", autouse=True)
def setup_xray_reporter_and_create_test_duration_lists(request):
    # Setup Xray Reporter
    xray_listener.generate_token()
    xray_listener.create_test_execution()

    yield
    # Create variables dynamically for each test class
    for class_name, durations in test_durations_by_class.items():
        # Assign the list of durations to a variable with the class name
        globals()[class_name] = durations


# ----Initialize Zephyr Reporter-------
@pytest.fixture(scope="session", autouse=True)
def setup_zephyr_reporter():
    zephyr_listener.create_test_cycle()


# Set the time limit for the entire test run
TIME_LIMIT = datetime.timedelta(seconds=30)


# Fixture to store the start time of the test suite
@pytest.fixture(scope="session", autouse=True)
def start_timer():
    start_time = datetime.datetime.now()
    yield start_time


# Fixture to check if the time limit has been exceeded
@pytest.fixture(autouse=True)
def check_time_limit(request, start_timer):
    elapsed_time = datetime.datetime.now() - start_timer
    if elapsed_time > TIME_LIMIT:
        pytest.skip(f"Time limit exceeded: {elapsed_time} (limit was {TIME_LIMIT})")


# Hook to modify collected items based on specific test names and order them
def pytest_collection_modifyitems(config, items):
    if priority_testcases:
        # Create lists to hold selected and deselected items
        selected_items = []
        deselected_items = []

        # Iterate through the SPECIFIC_TEST_NAMES in the specified order
        for test_name in priority_testcases:
            for item in items:
                if test_name in item.nodeid:
                    selected_items.append(item)

        # Any item not in selected_items is deselected
        deselected_items = [item for item in items if item not in selected_items]

        # Modify the items in place
        items[:] = selected_items

        # Hook to handle deselection of items not in the specific list
        if deselected_items:
            config.hook.pytest_deselected(items=deselected_items)


# Hook to capture and store test results during test execution
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
    if not hasattr(item.session, 'results'):
        item.session.results = {}
    if rep.when == 'setup' and rep.skipped:
        item.session.results[item.nodeid] = rep
    elif rep.when == 'call':
        item.session.results[item.nodeid] = rep
        # Get the name of the test class
        class_name = rep.nodeid.split("::")[0].split('/')[-1].replace(".py", "")
        test_durations_by_class[class_name].append(round(rep.duration, 2))

        # Set test status
        test_status = TestStatus.parse_pytest_status(rep)
        item.test_status = test_status


# Fixture to provide test status
@pytest.fixture
def status_of_test(request):
    return request.node.test_status


# Fixture to summarize and report test results
@pytest.fixture(scope='function', autouse=True)
def summary_report(request):
    yield
    if (hasattr(request.node, 'rep_setup') and request.node.rep_setup.passed
            and hasattr(request.node, 'rep_call') and request.node.rep_call.failed):
        summarize_result(request)


# Function to initialize the test session
def pytest_sessionstart(session):
    session.start_date = datetime.datetime.now()
    session.results = {}


# Hook to print test status after each test
def pytest_runtest_logreport(report):
    if report.when == 'call':
        after_test_actions(report)
    if report.outcome == "failed":
        failed_test_actions(report)


def failed_test_actions(report):
    screenshot_name = (report.nodeid.split('::')[-1])
    if '[' in screenshot_name:
        screenshot_name = screenshot_name.split('[')[0]
    screenshot_path = ScreenshotUtility(f"{screenshot_name}_{report.outcome}").capture_screenshot()
    return screenshot_name, screenshot_path


def failed_test_actions(report):
    screenshot_name, screenshot_path = take_screenshot(report)
    AllureReporter().attach_screenshot(screenshot_name, screenshot_path)
    # -----attaching screenshot to failed test in xray-------
    xray_listener.update_attachment(screenshot_name, screenshot_path)
    # Initialization and implementation of test rail report
    testrail_report(report, screenshot_path)


def after_test_actions(report):
    screenshot_name, screenshot_path = take_screenshot(report)
    method_steps = TestReportLogger(IReportManager).description_for_test_steps()
    status = report.outcome
    method_name = report.nodeid.split('::')[-1]
    database_reporter.update_test_case_result(method_name, report.outcome)
    report_path = os.path.join(os.environ.get("SystemDrive").upper(),
                               f"\\Driven_Reports\\Reports\\Report_{time.strftime('%Y%m%d')}")
    if not os.path.exists(report_path):
        copy_directory(get_absolute_framework("Reporter\\driven_reporter\\template\\"),
                       report_path)
    copy_directory(get_absolute_framework("Reporter\\driven_reporter\\template"), report_path)
    script_path = "script\\output.txt"
    if not os.path.exists(os.path.join(report_path, script_path)):
        file = open(os.path.join(report_path, script_path), 'w')
        remove_duplicates_from_file(file)
    create_js_data(os.path.join(report_path, script_path), os.path.join(report_path, "script\\output.js"))
    # ------TestRail------------
    testrail_reporter.collect_test_case_results(method_name, status)
    testrail_reporter.on_finish(screenshot_path)
    # ----updating zephyr status--------
    zephyr_listener.update_test_execution(method_name, report.outcome)
    # ----updating test steps in zephyr when passed-------
    zephyr_listener.add_test_steps(method_name, method_steps)

    # ----attaching test steps in xray------
    xray_listener.attach_test_to_test_execution(report.nodeid.split('::')[-1])
    # ----updating test steps in xray-------
    xray_listener.update_test_with_status(method_steps, report.outcome)

    class_name = report.nodeid.split("::")[0].split('/')[-1].replace(".py", "")
    if report.nodeid.count('::') == 2:
        test_name = report.nodeid.split("::")[2]
    else:
        test_name = report.nodeid.split("::")[1]
    if "[" in test_name:
        test_name = test_name.split('[')[0]
    write_to_text_file(os.path.join(os.environ.get("SystemDrive").upper(),
                                    f"\\Driven_Reports\\Reports\\Report_{time.strftime('%Y%m%d')}",
                                    "script\\output.txt"),
                       class_name + '.' + test_name + '.' + report.outcome + '.' + str(
                           method_steps).replace("'", '').strip(
                           '[').strip(']'))


# Pytest fixture to reset _test_steps before each test
@pytest.fixture(autouse=True)
def reset_test_steps_fixture():
    TestReportLogger().reset_test_steps()


# Function to finalize the test session and generate reports
def pytest_sessionfinish(session):
    start_date = session.start_date
    end_date = datetime.datetime.now()
    execution_time = end_date - start_date
    customized_report.create_report_output(execution_time, test_durations_by_class)

    driven_report.generate_graph(session)

    teams_report.create_teams_message_and_send(session, start_date, end_date)

    slack_report.create_slack_message_and_send(session, start_date, end_date)

    email_report.send_email(session, start_date, end_date)

    env_properties_path = os.path.join(os.getcwd(), "environment.properties")
    with open(env_properties_path, "w") as f:
        f.write(f"URL: {EspoConfigHolder.get_instance().application_url}\n")
        f.write(f"Browser: {EspoConfigHolder.get_instance().initiate_browser}\n")
        f.write(f"Environment: {EspoConfigHolder.get_instance().environment}")


def testrail_report(report, screenshot_path):
    testrail_report = TestRailReport()
    testrail_report.add_test_run()
    testrail_report.log_test_result(report, TestReportLogger(IReportManager).description_for_test_steps(),
                                    screenshot_path)


# Function to summarize the test results and attach them to Allure report
def summarize_result(results):
    jira_report.create_jira_issue(extract_failed_test_results(results))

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
