import pytest
import allure
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Selenium.espo_data.JsonTestProvider import JsonTestProvider
from Project_Selenium.espo_data.TestDataProvider import TestDataProvider
from Project_Selenium.espo_pageobjects.LoginPage import LoginPage
from Project_Selenium.espo_pom_tests.Tests.base.EspoPOMTestBase import EspoPOMTestBase


@pytest.fixture(autouse=True)
def setup_teardown():
    base = EspoPOMTestBase()
    base.before_method()
    yield base
    base.after_method()


AllureReport = AllureReporter()


@pytest.fixture(autouse=True)
def login_page(setup_teardown):
    login_page = LoginPage(setup_teardown.selenium_abstract_driver)
    return login_page


class TestLogin:

    @AllureReport.allure_step_logger('Logging in with valid credentials')
    @reporting_meta_data(issue_id="XRAYP-433")
    @AllureReporter.allure_step_logger('Logging in with valid credentials')
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("This test method is providing valid credentials for successful login.")
    @allure.title("Valid Login Test")
    @pytest.mark.parametrize("username,password,pagetitle", TestDataProvider().credentials('verifyLogin'))
    def test_login(self, login_page, username, password, pagetitle):
        login_page.login_to_espo(username, password)
        assert_equals(login_page.page_title(), pagetitle)

    @AllureReport.allure_step_logger('Logging in with invalid credentials')
    @reporting_meta_data(issue_id="XRAYP-428")
    @AllureReporter.allure_step_logger('Logging in with invalid credentials')
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("This test method is providing invalid credentials for unsuccessful login.")
    @allure.title("Invalid Login Test")
    @pytest.mark.parametrize("username,password", JsonTestProvider().credentials('invalidCredentials'))
    def test_invalid_login(self, login_page, username, password):
        login_page.login_to_espo(username, password)
        assert_equals(login_page.is_login_button_displayed, False)
