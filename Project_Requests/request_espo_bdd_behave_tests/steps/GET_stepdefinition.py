from Client.client_requests.ApiClientImpl import ApiClientImpl
from behave import given, then
from Core.utilities.validate import *
from Project_Requests.request_espo_keywords.AccountKeywords import AccountKeywords


@given('I have initialized GetAccountsTest')
def step_given_initialized(context):
    context.api_client = ApiClientImpl()
    context.account_keywords = AccountKeywords(context.api_client)


@then('I retrieve all accounts')
def step_then_retrieve_accounts(context):
    accounts = context.account_keywords.get_all_accounts()
    assert_not_null(accounts)
