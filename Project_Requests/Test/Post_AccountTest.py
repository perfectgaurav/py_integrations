import pytest
from Core.utilities.validate import assert_equals
from Project_Requests.Test.EspoTestBase import EspoTestBase
from Project_Requests.keywords.AccountKeywords import AccountKeywords
from Project_Requests.keywords.model.Account import Account

class CreateAccountTest(EspoTestBase):

    def __init__(self):
        super().__init__()
        self.account_data = Account("Sanyam", "example@example.com", "+91 91989989878", "www.example.com")
        self.account_keywords = AccountKeywords(self.api_client)

    def create_account(self):
        response_code = self.account_keywords.create_account(self.account_data)
        assert_equals(response_code, 200, "Response code doesn't match.")

@pytest.fixture
def create_account_test():
    return CreateAccountTest()

def test_create_account(create_account_test):
    create_account_test.create_account()
