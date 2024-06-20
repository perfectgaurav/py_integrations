import pytest
from Client.client_requests.api.ApiUtil import ApiUtil
from Core.utilities.validate import *
from Project_Requests.request_espo_pom_tests.EspoPOMTestBase import EspoTestBase
from Project_Requests.request_espo_keywords.AccountKeywords import AccountKeywords
from Project_Requests.request_espo_keywords.model.Account import Account
from Reporter.allure_reporter.allure_report import AllureReporter


class CreateAccountTest(EspoTestBase):

    def __init__(self):
        super().__init__()
        self.account_data = Account("Kaushik", "Kaushik@example.com", "+91 91899989878", "www.example.com")
        self.account_keywords = AccountKeywords(self.api_client)

    def create_account(self):
        return self.account_keywords.create_account(self.account_data)

    @AllureReporter.allure_step_logger("Set Account Id")
    def set_account_id(self, response):
        created_account = ApiUtil.from_json(response)
        account_id = created_account.get("id")
        self.account_data.set_id(account_id)

    @AllureReporter.allure_step_logger("Create Account")
    def create_account_with_id(self):
        response = self.create_account()
        self.set_account_id(response)
        return response

    @AllureReporter.allure_step_logger("Delete Account")
    def delete_account_test(self):
        return self.account_keywords.delete_account(self.account_data).get_status_code()


@pytest.fixture
def create_account_test():
    return CreateAccountTest()


def test_create_account(create_account_test):
    assert_not_null(create_account_test.create_account_with_id())
    create_account_test.delete_account_test()
