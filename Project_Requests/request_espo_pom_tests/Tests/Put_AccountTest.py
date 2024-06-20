import pytest
from Core.utilities.validate import assert_equals
from Project_Requests.request_espo_pom_tests.EspoPOMTestBase import EspoTestBase
from Project_Requests.request_espo_keywords.AccountKeywords import AccountKeywords
from Project_Requests.request_espo_keywords.model.Account import Account
from Client.client_requests.api.ApiUtil import ApiUtil
from Reporter.allure_reporter.allure_report import AllureReporter


class EditAccountTest(EspoTestBase):

    def __init__(self):
        super().__init__()
        self.account_data = Account("Gaurav", "initial@example.com", "+91 91899989878", "www.example.com")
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

    @AllureReporter.allure_step_logger("Edit Account")
    def edit_account(self, updated_name):
        self.account_data.set_name(updated_name)
        edit_response = self.account_keywords.edit_account(self.account_data)
        updated_account = ApiUtil.from_json(edit_response.get_payload())
        assert_equals(updated_account["name"], updated_name, "Failed to update account name.")
        return updated_account

    @AllureReporter.allure_step_logger("Delete Account")
    def delete_account_test(self):
        return self.account_keywords.delete_account(self.account_data).get_status_code()


@pytest.fixture
def edit_account_test():
    return EditAccountTest()


def test_edit_account(edit_account_test):
    edit_account_test.create_account_with_id()
    updated_name = "Kaushik"
    response = edit_account_test.edit_account(updated_name)
    assert_equals(updated_name, response['name'])
    edit_account_test.delete_account_test()
