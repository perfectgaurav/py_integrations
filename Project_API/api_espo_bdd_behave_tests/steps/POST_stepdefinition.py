from Client.client_api.ApiClientImpl import ApiClientImpl
from behave import given, when, then
from Core.utilities.validate import assert_not_null
from Project_API.api_espo_keywords.AccountKeywords import AccountKeywords
from Reporter.allure_reporter.allure_report import AllureReporter
from Client.client_api.api.ApiUtil import ApiUtil
from Project_API.api_espo_keywords.model.Account import Account


@given('I have initialized CreateAccountTest with account data')
def step_given_initialized(context):
    context.api_client = ApiClientImpl()
    context.account_keywords = AccountKeywords(context.api_client)
    context.account_data = Account("Kaushik", "Kaushik@example.com", "+91 91899989878", "www.example.com")


AllureReport = AllureReporter()


@when('I create an account')
@AllureReport.allure_step_logger("Create Account")
def step_when_create_account(context):
    context.created_account = ApiUtil.from_json(context.account_keywords.create_account(context.account_data))
    context.account_id = context.created_account.get("id")
    context.account_data.set_id(context.account_id)


@then('the account should be created successfully')
@AllureReport.allure_step_logger("Verify Account Creation")
def step_then_verify_account_creation(context):
    assert_not_null(context.created_account)
    context.account_keywords.delete_account(context.account_data)
