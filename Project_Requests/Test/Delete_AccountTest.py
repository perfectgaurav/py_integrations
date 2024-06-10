import pytest
from Client.client_requests.api.ApiUtil import ApiUtil
from Core.utilities.validate import assert_equals
from Project_Requests.Test.EspoTestBase import EspoTestBase
from Project_Requests.keywords.AccountKeywords import AccountKeywords
from Project_Requests.keywords.model.Account import Account


class DeleteAccountTest(EspoTestBase):

    def __init__(self):
        super().__init__()
        self.account_keywords = AccountKeywords(self.api_client)
        self.account_data = Account("Gaurav", "initial@example.com", "+91 91899989878", "www.example.com")

    def create_account(self):
        return self.account_keywords.create_account(self.account_data)

    def delete_account_test(self):
        return self.account_keywords.delete_account(self.account_data)



@pytest.fixture
def delete_account_test():
    return DeleteAccountTest()


def test_delete_account(delete_account_test):
    assert_equals(delete_account_test.create_account(), 200, "Failed to create account.")
    assert_equals(delete_account_test.delete_account_test(), 200, "Failed to edit account.")

