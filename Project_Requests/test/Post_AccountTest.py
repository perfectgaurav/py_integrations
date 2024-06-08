from Client.client_requests.ApiClientImpl import ApiClientImpl
from Client.client_requests.api.IApiRequest import IApiRequest

from Project_Requests.keywords.AccountKeywords import AccountKeywords
from Project_Requests.keywords.model.Account import Account
from Project_Requests.test.EspoTestBase import EspoTestBase
from Client.client_requests.api.IApiResponse import IApiResponse


class CreateAccountTest(EspoTestBase):
    api_client = ApiClientImpl()
    account_data = Account("Gaurav", "example@example.com", "1234567890", "http://example.com")
    AccountKeyword = AccountKeywords(api_client).create_account(account_data)

