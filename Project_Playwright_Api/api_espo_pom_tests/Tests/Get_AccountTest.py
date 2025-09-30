import allure
import pytest
from Core.utilities.AssertUtil import assert_not_null
from Reporter.allure_reporter.allure_report import AllureReporter

from Project_Playwright_Api.api_espo_keywords.AccountKeywords import AccountKeywords
from Project_Playwright_Api.api_espo_pom_tests.EspoPOMTestBase import EspoTestBase

AllureReport = AllureReporter()


@pytest.fixture(scope="function")
def setup_teardown():
    base = EspoTestBase()
    yield base
    base.cleanup()


@pytest.fixture(scope="function")
def accounts_page(setup_teardown):
    return AccountKeywords(setup_teardown.api_client)


class TestGetAccounts:
    @allure.severity(allure.severity_level.MINOR)
    @AllureReport.allure_step_logger("Retrieving all accounts")
    def test_get_all_accounts(self, accounts_page):
        assert_not_null(accounts_page.get_user_details())
