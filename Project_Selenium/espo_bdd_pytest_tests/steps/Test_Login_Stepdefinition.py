import allure
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from Core.utilities.validate import assert_equals, assert_not_equals
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Selenium.espo_bdd_pytest_tests.steps.base.BddTestBase import BddTestBase
from Project_Selenium.espo_bdd_pytest_tests.config.EspoConfigHolder import EspoConfigHolder
from Project_Selenium.espo_pageobjects.LoginPage import LoginPage

scenarios('../features/login_feature/login_test.feature')


@pytest.fixture
def context(request):
    class Context:
        pass

    context = Context()
    context.base = BddTestBase()
    context.base.before_method()
    context.login_page = LoginPage(context.base.selenium_abstract_driver)
    context.webdriver = context.login_page.web_driver

    def teardown():
        context.base.after_method()

    request.addfinalizer(teardown)
    return context


@given('I am on the login page')
def login_page(context):
    pass


AllureReport = AllureReporter()


@AllureReport.allure_step_logger('Inserting valid credentials')
@when(parsers.parse('I log in with username "{username}" and password "{password}"'))
def login(context):
    context.login_page.login_to_syndigo(EspoConfigHolder.get_instance().username,
                                        EspoConfigHolder.get_instance().password)


@AllureReport.allure_step_logger('Checking for successful login')
@then('I should be logged in successfully')
def check_login(context):
    assert_equals(context.login_page.page_title(), EspoConfigHolder.get_instance().page_title)
    context.base.after_method()


@AllureReport.allure_step_logger('Inserting invalid credentials')
@when(parsers.parse('I log in with username "{invalid_username}" and password "{invalid_password}"'))
def invalid_credentials(context):
    context.login_page.login_to_syndigo(EspoConfigHolder.get_instance().username,
                                        EspoConfigHolder.get_instance().invalid_password)


@AllureReport.allure_step_logger('Checking for unsuccessful login')
@then('I should not be logged in')
def check_invalid_login(context):
    assert_not_equals(context.login_page.is_login_button_displayed, EspoConfigHolder.get_instance().page_title)
