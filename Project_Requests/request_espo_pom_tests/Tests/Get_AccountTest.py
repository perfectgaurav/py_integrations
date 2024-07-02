import pytest
from Core.utilities.validate import *
from Project_Requests.request_espo_pom_tests.EspoPOMTestBase import EspoTestBase
from Project_Requests.request_espo_keywords.AccountKeywords import AccountKeywords
from Reporter.allure_reporter.allure_report import AllureReporter


@pytest.fixture(autouse=True)
def setup_teardown():
    base = EspoTestBase()
    yield base


@pytest.fixture(autouse=True)
def accounts_page(setup_teardown):
    account_keywords = AccountKeywords(setup_teardown.api_client)
    return account_keywords

@pytest.mark.usefixtures("screenshot_on_finish")
class TestGetAccounts:
    @AllureReporter.allure_step_logger("Get All Accounts")
    def test_get_all_accounts(self, accounts_page):
        assert_not_null(accounts_page.get_all_accounts())
