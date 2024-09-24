from Core.utilities.validate import assert_equals, assert_not_equals
from Reporter.allure_reporter.allure_report import AllureReporter
from behave import given, when, then
from Project_Selenium.espo_bdd_behave_tests.steps.base.EspoBehaveTestBase import EspoPOMTestBase
from Project_Selenium.espo_bdd_pytest_tests.config.EspoConfigHolder import EspoConfigHolder
from Project_Selenium.espo_pageobjects.LoginPage import LoginPage


@given('I am on the login page')
def login_page(context):
    context.base = EspoPOMTestBase()
    context.base.before_method()
    context.login_page = LoginPage(context.base.selenium_abstract_driver)


AllureReport = AllureReporter()


@AllureReport.allure_step_logger('Inserting Username and Password')
@when('I log in with username "username" and password "password"')
def login(context):
    context.login_page.login_to_syndigo(EspoConfigHolder.get_instance().username, EspoConfigHolder.get_instance().password)


@AllureReport.allure_step_logger('Check successful login')
@then('I should be logged in successfully')
def check_login(context):
    assert_equals(context.login_page.page_title(), EspoConfigHolder.get_instance().page_title)
    context.base.after_method()


@AllureReport.allure_step_logger('Inserting username and invalid password')
@when('I log in with username "invalid_username" and password "invalid_password"')
def invalid_credentials(context):
    context.login_page.login_to_syndigo(EspoConfigHolder.get_instance().username,
                                        EspoConfigHolder.get_instance().invalid_password)


@AllureReport.allure_step_logger('Check unsuccessful login')
@then('I should not be logged in')
def check_invalid_login(context):
    assert_not_equals(context.login_page.page_title(), EspoConfigHolder.get_instance().page_title)
    context.base.after_method()
