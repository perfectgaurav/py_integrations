from Client.client_requests.ApiClientImpl import ApiClientImpl
from Client.client_requests.api.ApiUtil import ApiUtil
from behave import given, when, then
from Core.utilities.validate import assert_equals
from Project_Requests.request_espo_keywords.AccountKeywords import AccountKeywords
from Project_Requests.request_espo_keywords.model.Account import Account
from Reporter.allure_reporter.allure_report import AllureReporter


@given('I have initialized EditAccountTest with account data')
def step_given_initialized(context):
    context.api_client = ApiClientImpl()
    context.account_keywords = AccountKeywords(context.api_client)


@AllureReporter.allure_step_logger('Creating an Account')
@when('I create an account for editing')
def step_when_create_account(context):
    context.account_data = Account("Gaurav", "Gaurav@example.com", "+91 91899989878", "www.example.com")
    context.account_keywords.create_account(context.account_data)


@AllureReporter.allure_step_logger('Editing the Account')
@when('I edit the account with updated name "{updated_name}"')
def step_when_edit_account(context, updated_name):
    context.account_data.set_name(updated_name)
    context.edit_response = context.account_keywords.edit_account(context.account_data)
    context.updated_account = ApiUtil.from_json(context.edit_response.get_payload())


@AllureReporter.allure_step_logger('Verify Account Update')
@then('the account should be updated successfully with name "{updated_name}"')
def step_then_verify_account_update(context, updated_name):
    assert_equals(context.updated_account['name'], updated_name, "Failed to update account name.")
    context.account_keywords.delete_account(context.account_data)
