import pytest
from Core.utilities.validate import assert_equals
from Project_Requests.Test.EspoTestBase import EspoTestBase
from Project_Requests.keywords.AccountKeywords import AccountKeywords


class DeleteAccountTest(EspoTestBase):

    def __init__(self):
        super().__init__()
        self.account_id = "6665db302f1dc928e"
        self.account_keywords = AccountKeywords(self.api_client)

    def delete_account(self):
        response = self.account_keywords.delete_account(self.account_id)
        assert_equals(response.get_status_code(), 200, "Response code didn't match.")


@pytest.fixture
def delete_account_test():
    return DeleteAccountTest()


def test_delete_account(delete_account_test):
    delete_account_test.delete_account()
