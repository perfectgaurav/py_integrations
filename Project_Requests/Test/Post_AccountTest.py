import pytest
from Core.utilities.validate import assert_equals
from Project_Requests.Test.EspoTestBase import EspoTestBase
from Project_Requests.keywords.AccountKeywords import AccountKeywords
from Project_Requests.keywords.model.Account import Account


class CreateAccountTest(EspoTestBase):

    def __init__(self):
        super().__init__()
        self.account_data = Account("Kaushik", "Kaushik@example.com", "+91 91899989878", "www.example.com")
        self.account_keywords = AccountKeywords(self.api_client)

    def create_account(self):
        return self.account_keywords.create_account(self.account_data).get_status_code()

    def delete_account_test(self):
        return self.account_keywords.delete_account(self.account_data)


@pytest.fixture
def create_account_test():
    return CreateAccountTest()


def test_create_account(create_account_test):
    assert_equals(create_account_test.create_account(), 200, "Response code doesn't match.")
    assert_equals(create_account_test.delete_account_test().get_status_code(), 200, "Failed to edit account.")
