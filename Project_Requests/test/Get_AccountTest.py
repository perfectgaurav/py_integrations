from Client.client_requests.ApiClientImpl import ApiClientImpl

from Project_Requests.test.EspoTestBase import EspoTestBase
from Project_Requests.keywords.AccountKeywords import AccountKeywords


class GetAccountsTest(EspoTestBase):

    api_client = ApiClientImpl()
    AccountKeyword = AccountKeywords(api_client).get_all_accounts()
    assert AccountKeyword == 200
    print("Response Code:", AccountKeyword)

    def __init__(self):
        super().__init__()

    # def test_get_accounts(self):
    #     account_keywords = AccountKeywords(self.api_client)
    #     account_list = self.get_all_accounts(account_keywords)
    #     assert account_list.get_status_code() == 200
    #     print("Response Code:", account_list.get_status_code())
    #
    # def get_all_accounts(self, account_keywords):
    #     # Call the method to get all accounts
    #     return account_keywords.get_all_accounts()

