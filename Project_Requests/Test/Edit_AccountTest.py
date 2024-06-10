from Client.client_requests.ApiClientImpl import ApiClientImpl
from Project_Requests.keywords.AccountKeywords import AccountKeywords
from Project_Requests.keywords.model.Account import Account
from Project_Requests.Test.EspoTestBase import EspoTestBase


class Edit_AccountTest(EspoTestBase):
    api_client = ApiClientImpl()
    account_data = Account("Gaurav", "example@example.com", "1234567890", "http://example.com")
    AccountKeyword = AccountKeywords(api_client).edit_account(account_data)

