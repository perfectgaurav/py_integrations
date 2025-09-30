import allure
import pytest
from Client.client_api.api.ApiUtil import ApiUtil
from Core.utilities.AssertUtil import *

from Reporter.allure_reporter.allure_report import AllureReporter

from Project_Playwright_Api.api_espo_keywords.AccountKeywords import AccountKeywords
from Project_Playwright_Api.api_espo_keywords.model.Account import Account
from Project_Playwright_Api.api_espo_pom_tests.EspoPOMTestBase import EspoTestBase


@pytest.fixture(autouse=True)
def setup_teardown():
    base = EspoTestBase()
    yield base


@pytest.fixture(autouse=True)
def account_data():
    return Account("Gaurav", "initial@example.com", "+11111111109", "www.example.com")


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


@AllureReport.allure_step_logger("Deleting the account")
def delete_account(account_keywords, account_data):
    return account_keywords.delete_account(account_data)


class TestDeleteAccount:
    @allure.severity(allure.severity_level.BLOCKER)
    @AllureReport.allure_step_logger("Testing account deletion")
    def test_delete_account(self, account_keywords, account_data):
        response = account_creation(account_keywords, account_data)
        set_account_id(account_data, response)
        delete_status = delete_account(account_keywords, account_data)
        assert_equals(delete_status, 200, "Failed to delete account.")
