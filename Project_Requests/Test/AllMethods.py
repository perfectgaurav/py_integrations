import pytest
from Core.utilities.validate import *
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Requests.Test.EspoTestBase import EspoTestBase
from Project_Requests.keywords.AccountKeywords import AccountKeywords
from Project_Requests.keywords.model.Account import Account


class AllMethods(EspoTestBase):

    def __init__(self):
        super().__init__()
        self.account_data = Account("Kaushik", "Kaushik@example.com", "+91 91899989878", "www.example.com")
        self.account_keywords = AccountKeywords(self.api_client)

    @AllureReporter.allure_step_logger("Create Account")
    def create_account(self):
        return self.account_keywords.create_account(self.account_data)

    @AllureReporter.allure_step_logger("Get All Accounts")
    def get_all_accounts(self):
        return self.account_keywords.get_all_accounts()

    @AllureReporter.allure_step_logger("Delete Account")
    def delete_account_test(self):
        return self.account_keywords.delete_account(self.account_data).get_status_code()


@pytest.fixture
def accounts_test():
    return AllMethods()


def test_get_all_accounts(accounts_test):
    assert_not_null(accounts_test.get_all_accounts(), "Response code didn't match.")


def test_create_account(accounts_test):
    assert_not_null(accounts_test.create_account())
    accounts_test.delete_account_test()


def test_delete_account(accounts_test):
    accounts_test.create_account()
    assert_equals(accounts_test.delete_account_test(), 200, "Failed to delete account.")
