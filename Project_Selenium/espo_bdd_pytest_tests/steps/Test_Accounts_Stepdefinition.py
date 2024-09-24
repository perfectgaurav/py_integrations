import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from Core.utilities.validate import assert_equals
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Selenium.espo_bdd_pytest_tests.steps.base.BddTestBase import BddTestBase
from Project_Selenium.espo_bdd_pytest_tests.config.EspoConfigHolder import EspoConfigHolder
from Project_Selenium.espo_pageobjects.LoginPage import LoginPage

scenarios('../features/account_feature/account_test.feature')


@pytest.fixture
def context(request):
    class Context:
        pass

    context = Context()
    context.base = BddTestBase()
    context.base.before_method()
    context.login_page = LoginPage(context.base.selenium_abstract_driver)

    def teardown():
        context.base.after_method()

    request.addfinalizer(teardown)
    return context


@given('I am on the login page')
def step_given_on_login_page(context):
    pass


AllureReport = AllureReporter()


@AllureReport.allure_step_logger('Inserting valid credentials')
@given('I am logged in to Espo with valid credentials')
def step_given_logged_in(context):
    context.login_page.login_to_syndigo(EspoConfigHolder.get_instance().username, EspoConfigHolder.get_instance().password)


@AllureReport.allure_step_logger('Search for the given account name')
@when(parsers.parse('I search for the account "{account_name}"'))
def step_when_search_account(context, account_name):
    context.login_page.search_account_name(account_name)


@AllureReport.allure_step_logger('Updating given details for the account')
@when(parsers.parse('I edit the account details with address "{address}", phone "{phone}", and email "{email}"'))
def step_when_edit_account(context, address, phone, email):
    context.edit_result = context.login_page.edit_account(address, phone, email)


@AllureReport.allure_step_logger('Details successfully updated')
@then('the account should be updated successfully')
def step_then_check_edit_account(context):
    assert_equals(context.edit_result, EspoConfigHolder.get_instance().edit_test)
