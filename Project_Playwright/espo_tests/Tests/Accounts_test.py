import pytest
import allure
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter

from Project_Playwright.espo_data.JsonTestProvider import JsonTestProvider
from Project_Playwright.espo_pageobjects.AccountsPage import AccountsPage
from Project_Playwright.espo_pageobjects.LoginPage import LoginPage
from Project_Playwright.espo_tests.Config.EspoConfigHolder import EspoConfigHolder
from Project_Playwright.espo_tests.Tests.base.EspoPOMTestBase import EspoPOMTestBase


@pytest.fixture(autouse=True)
def setup_teardown():
    base = EspoPOMTestBase()
    base.before_method()
    yield base
    base.after_method()


AllureReport = AllureReporter()


@pytest.fixture
def login_page(setup_teardown):
    return LoginPage(setup_teardown.playwright_abstract_driver)

@pytest.fixture
def account_page(setup_teardown):
    return AccountsPage(setup_teardown.playwright_abstract_driver)


class TestEdit:

    @AllureReport.allure_step_logger("Logging in with valid credentials")
    def login_to_espo(self, login_page, username, password):
        return login_page.login_to_espo(username, password)

    @AllureReport.allure_step_logger("Searching for the account")
    def search_account(self, account_page, account):
        return account_page.search_account_name(account)

    @AllureReport.allure_step_logger("Updating the details in the account")
    def edit_account(self, account_page, address, phone, website):
        return account_page.edit_account(address, phone, website)

    @AllureReport.allure_step_logger("Modifying the details of the provided account")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("This test method modifies account details with user-provided parameters.")
    @allure.title("Edit Account Test")
    @pytest.mark.parametrize(
        "username,password,account,address,phone,website",
        JsonTestProvider().credentials("updateDetailsOnOverview"),
    )
    def test_edit_account(self, login_page, account_page, username, password, account, address, phone, website):
        self.login_to_espo(login_page, username, password)
        self.search_account(account_page, account)
        result = self.edit_account(account_page, address, phone, website)
        expected = EspoConfigHolder.get_instance().edit_test
        assert_equals(result, expected)
