import allure
import pytest
from Core.utilities.AssertUtil import *
from Project_API.api_espo_pom_tests.EspoPOMTestBase import EspoTestBase
from Project_API.api_espo_keywords.AccountKeywords import AccountKeywords
from Project_API.api_espo_keywords.model.Account import Account
from Client.client_api.api.ApiUtil import ApiUtil
from Reporter.allure_reporter.allure_report import AllureReporter


@pytest.fixture(autouse=True)
def setup_teardown():
    base = EspoTestBase()
    yield base


@pytest.fixture(autouse=True)
def account_data():
    return Account("Gaurav", "initial@example.com", "+91 91899989878", "www.example.com")


@pytest.fixture(autouse=True)
def account_keywords(setup_teardown):
    return AccountKeywords(setup_teardown.api_client)


AllureReport = AllureReporter()


@AllureReport.allure_step_logger("Creating an account")
def account_creation(account_keywords, account_data):
    return account_keywords.create_account(account_data)


@AllureReport.allure_step_logger("Setting id of the newly created account")
def set_account_id(account_data, response):
    created_account = ApiUtil.from_json(response)
    account_id = created_account.get("id")
    account_data.set_id(account_id)


@AllureReport.allure_step_logger("Editing the account details")
def edit_account(account_keywords, account_data, updated_name):
    account_data.set_name(updated_name)
    edit_response = account_keywords.edit_account(account_data)
    updated_account = ApiUtil.from_json(edit_response.get_payload())
    assert_equals(updated_account["name"], updated_name, "Failed to update account name.")
    return updated_account


@AllureReport.allure_step_logger("Deleting the account")
def account_deletion(account_keywords, account_data):
    return account_keywords.delete_account(account_data).get_status_code()


class TestPutAccount:
    @allure.severity(allure.severity_level.NORMAL)
    @AllureReport.allure_step_logger("Test: Modifying details of the account")
    def test_put_account(self, account_keywords, account_data):
        response = account_creation(account_keywords, account_data)
        set_account_id(account_data, response)
        updated_name = "Kaushik"
        edited_account = edit_account(account_keywords, account_data, updated_name)
        assert_equals(updated_name, edited_account['name'])
        account_deletion(account_keywords, account_data)
