import pytest
from Client.client_requests.api.ApiUtil import ApiUtil
from pytest_bdd import scenarios, given, when, then
from Client.client_requests.ApiClientImpl import ApiClientImpl
from Core.utilities.validate import assert_equals
from Project_Requests.request_espo_keywords.AccountKeywords import AccountKeywords
from Project_Requests.request_espo_keywords.model.Account import Account
from Reporter.allure_reporter.allure_report import AllureReporter

scenarios('../features/delete_feature/delete_test.feature')


@pytest.fixture
def context():
    class Context:
        pass

    context = Context()
    return context


@given('I have initialized DeleteAccountTest with account data')
@AllureReporter.allure_step_logger('Initiated')
def step_given_initialized(context):
    context.api_client = ApiClientImpl()
    context.account_keyword = AccountKeywords(context.api_client)


@when('I create an account for deletion')
@AllureReporter.allure_step_logger('Creating an Account')
def step_when_create_account(context):
    context.account_data = Account("Gaurav", "initial@example.com", "+91 91899989878", "www.example.com")
    context.created_account = ApiUtil.from_json(context.account_keyword.create_account(context.account_data))
    context.account_id = context.created_account.get("id")
    context.account_data.set_id(context.account_id)


@when('I delete the account')
@AllureReporter.allure_step_logger('Deleting the Account')
def step_when_delete_account(context):
    context.deletion_status_code = context.account_keyword.delete_account(context.account_data).get_status_code()


@AllureReporter.allure_step_logger('Verify Account Deletion')
@then('the account should be deleted successfully')
def step_then_verify_account_deletion(context):
    assert_equals(context.deletion_status_code, 200, "Failed to delete account.")
