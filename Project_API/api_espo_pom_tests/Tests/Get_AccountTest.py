import pytest
import allure
from Core.utilities.AssertUtil import *
from Project_API.api_espo_pom_tests.EspoPOMTestBase import EspoTestBase
from Project_API.api_espo_keywords.AccountKeywords import AccountKeywords
from Reporter.allure_reporter.allure_report import AllureReporter


@pytest.fixture(autouse=True)
def setup_teardown():
    base = EspoTestBase()
    yield base


@pytest.fixture(autouse=True)
def accounts_page(setup_teardown):
    account_keywords = AccountKeywords(setup_teardown.api_client)
    return account_keywords


AllureReport = AllureReporter()


class TestGetAccounts:
    @allure.severity(allure.severity_level.MINOR)
    @AllureReport.allure_step_logger("Retrieving all accounts")
    def test_get_all_accounts(self, accounts_page):
        assert_not_null(accounts_page.get_all_accounts())
