from Client.client_requests.ApiClientImpl import ApiClientImpl
from behave import given, when, then
from Core.utilities.validate import assert_not_null
from Project_Requests.request_espo_keywords.AccountKeywords import AccountKeywords
from Reporter.allure_reporter.allure_report import AllureReporter

from Project_Requests.request_espo_keywords.model.Account import Account


@given('I have initialized CreateAccountTest with account data')
def step_given_initialized(context):
    context.api_client = ApiClientImpl()
    context.account_keywords = AccountKeywords(context.api_client)


@when('I create an account')
@AllureReporter.allure_step_logger("Create Account")
def step_when_create_account(context):
    context.account_data = Account("Kaushik", "Kaushik@example.com", "+91 91899989878", "www.example.com")
    context.creation_result = context.account_keywords.create_account(context.account_data)


@then('the account should be created successfully')
@AllureReporter.allure_step_logger("Verify Account Creation")
def step_then_verify_account_creation(context):
    assert_not_null(context.creation_result)
    context.account_keywords.delete_account(context.account_data)
