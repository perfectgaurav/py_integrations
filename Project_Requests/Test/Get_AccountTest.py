import pytest
from Core.utilities.validate import *
from Project_Requests.Test.EspoTestBase import EspoTestBase
from Project_Requests.keywords.AccountKeywords import AccountKeywords


class GetAccountsTest(EspoTestBase):

    def __init__(self):
        super().__init__()
        self.account_keywords = AccountKeywords(self.api_client)

    def get_all_accounts(self):
        return self.account_keywords.get_all_accounts()


@pytest.fixture
def get_accounts_test():
    return GetAccountsTest()


def test_get_all_accounts(get_accounts_test):
    assert_not_null(get_accounts_test.get_all_accounts())
