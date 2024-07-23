import pytest
from Reporter.allure_reporter.allure_report import AllureReporter
from pytest_bdd import scenarios, given, then
from Client.client_api.ApiClientImpl import ApiClientImpl
from Core.utilities.validate import assert_not_null
from Project_API.api_espo_keywords.AccountKeywords import AccountKeywords

scenarios('../features/get_feature/get_test.feature')


@pytest.fixture
def context():
    class Context:
        pass

    context = Context()
    return context


AllureReport = AllureReporter()


@given('I have initialized GetAccountsTest')
@AllureReport.allure_step_logger('Initiated')
def step_given_initialized(context):
    context.api_client = ApiClientImpl()
    context.account_keyword = AccountKeywords(context.api_client)


@then('I retrieve all accounts')
@AllureReport.allure_step_logger('All Accounts')
def step_then_retrieve_accounts(context):
    accounts = context.account_keyword.get_all_accounts()
    assert_not_null(accounts)
