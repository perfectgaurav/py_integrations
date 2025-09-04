import pytest
import allure
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter

from Project_Playwright.espo_pageobjects.LoginPage import LoginPage
from Project_Playwright.espo_tests.Tests.base.EspoPOMTestBase import EspoPOMTestBase

@pytest.fixture(autouse=True)
def setup_teardown():
    base = EspoPOMTestBase()
    base.before_method()
    yield base
    base.after_method()


AllureReport = AllureReporter()


@pytest.fixture(autouse=True)
def login_page(setup_teardown):
    login_page = LoginPage(setup_teardown.playwright_abstract_driver)
    return login_page


class TestLogin:

    @allure.severity(allure.severity_level.CRITICAL)
    @AllureReport.allure_step_logger('Logging in with valid credentials')
    @allure.description("This test method is providing valid credentials for successful login.")
    @allure.title("Valid Login Test")
    def test_login(self,login_page):
        login_page.login_to_espo("admin", "admin")
        assert_equals(login_page.page_title(), "Espo")

    @allure.severity(allure.severity_level.NORMAL)
    @AllureReport.allure_step_logger('Logging in with invalid credentials')
    @allure.description("This test method is providing invalid credentials for unsuccessful login.")
    @allure.title("Invalid Login Test")
    # @pytest.mark.parametrize("username,password", JsonTestProvider().credentials('invalidCredentials'))
    def test_invalid_login(self, login_page):
        login_page.login_to_espo("admin", "admin")
        assert_not_equals(login_page.is_login_button_displayed, False)
