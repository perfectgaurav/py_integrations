import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from Client.client_requests.ApiClientImpl import ApiClientImpl
from Client.client_requests.api.ApiUtil import ApiUtil
from Core.utilities.validate import assert_equals
from Project_Requests.request_espo_keywords.AccountKeywords import AccountKeywords
from Project_Requests.request_espo_keywords.model.Account import Account
from Reporter.allure_reporter.allure_report import AllureReporter

scenarios('../features/put_feature/put_test.feature')


@pytest.fixture
def context():
    class Context:
        pass

    context = Context()
    return context


@given('I have initialized EditAccountTest with account data')
def step_given_initialized(context):
    context.api_client = ApiClientImpl()
    context.account_keyword = AccountKeywords(context.api_client)


@when('I create an account for editing')
@AllureReporter.allure_step_logger('Creating an Account')
def step_when_create_account(context):
    context.account_data = Account("Gaurav", "Gaurav@example.com", "+91 91899989878", "www.example.com")
    context.created_account = ApiUtil.from_json(context.account_keyword.create_account(context.account_data))
    context.account_id = context.created_account.get("id")
    context.account_data.set_id(context.account_id)


@when(parsers.parse('I edit the account with updated name "{account_name}"'))
@AllureReporter.allure_step_logger('Editing the Account')
def step_when_edit_account(context, account_name):
    context.account_data.set_name(account_name)
    context.edit_response = context.account_keyword.edit_account(context.account_data)
    context.updated_account = ApiUtil.from_json(context.edit_response.get_payload())


@then(parsers.parse('the account should be updated successfully with name "{account_name}"'))
@AllureReporter.allure_step_logger('Verify Account Update')
def step_then_verify_account_update(context, account_name):
    assert_equals(context.updated_account['name'], account_name, "Failed to update account name.")
    context.account_keyword.delete_account(context.account_data)
