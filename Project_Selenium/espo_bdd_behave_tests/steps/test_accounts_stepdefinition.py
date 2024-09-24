from Core.utilities.validate import assert_equals
from Reporter.allure_reporter.allure_report import AllureReporter
from behave import given, when, then
from Project_Selenium.espo_bdd_behave_tests.steps.base.EspoBehaveTestBase import EspoPOMTestBase
from Project_Selenium.espo_bdd_behave_tests.config.EspoConfigHolder import EspoConfigHolder
from Project_Selenium.espo_pageobjects.LoginPage import LoginPage


@given('I am on login page')
def step_impl(context):
    context.base = EspoPOMTestBase()
    context.base.before_method()
    context.login_page = LoginPage(context.base.selenium_abstract_driver)


AllureReport = AllureReporter()


@AllureReport.allure_step_logger('Inserting Username and Password')
@given('I am logged in to Espo with valid credentials')
def step_given_logged_in(context):
    context.login_page.login_to_syndigo(EspoConfigHolder.get_instance().username, EspoConfigHolder.get_instance().password)


@AllureReport.allure_step_logger('Search for account name')
@when('I search for the account "{account_name}"')
def step_when_search_account(context, account_name):
    context.login_page.search_account_name(account_name)


@AllureReport.allure_step_logger('Update details')
@when('I edit the account details with address "{address}", phone "{phone}", and email "{email}"')
def step_when_edit_account(context, address, phone, email):
    context.edit_result = context.login_page.edit_account(address, phone, email)


@AllureReport.allure_step_logger('Details updated')
@then('the account should be updated successfully')
def step_then_check_edit_account(context):
    assert_equals(context.edit_result, EspoConfigHolder.get_instance().edit_test)
    context.base.after_method()
