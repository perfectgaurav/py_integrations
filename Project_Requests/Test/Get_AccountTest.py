import pytest
from Core.utilities.validate import assert_equals
from Project_Requests.Test.EspoTestBase import EspoTestBase
from Project_Requests.keywords.AccountKeywords import AccountKeywords


class GetAccountsTest(EspoTestBase):

    def __init__(self):
        super().__init__()
        self.account_keywords = AccountKeywords(self.api_client)

    def get_all_accounts(self):
        return self.account_keywords.get_all_accounts().get_status_code()


@pytest.fixture
def get_accounts_test():
    return GetAccountsTest()


def test_get_all_accounts(get_accounts_test):
    assert_equals(get_accounts_test.get_all_accounts(), 200, "Response code didn't match.")
