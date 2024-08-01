import pytest
import allure
from Core.annotation.ReportingMetaData import reporting_meta_data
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

    @reporting_meta_data(issue_id="KAN-T1")  # to update xray step in existing issue or to pass issue id for zephyr #
    @allure.severity(allure.severity_level.CRITICAL)
    @AllureReport.allure_step_logger('Logging in with valid credentials')
    @allure.description("This test method is providing valid credentials for successful login.")
    @allure.title("Valid Login Test")
    @pytest.mark.parametrize("username,password,pagetitle", TestDataProvider().credentials('verifyLogin'))
    def test_login(self, login_page, username, password, pagetitle):
        login_page.login_to_espo(username, password)
        assert_equals(login_page.page_title(), pagetitle)

    @reporting_meta_data(issue_id="KAN-T2")  # tto update xray step in existing issue or to pass issue id for zephyr #
    @allure.severity(allure.severity_level.NORMAL)
    @AllureReport.allure_step_logger('Logging in with invalid credentials')
    @allure.description("This test method is providing invalid credentials for unsuccessful login.")
    @allure.title("Invalid Login Test")
    @pytest.mark.parametrize("username,password", JsonTestProvider().credentials('invalidCredentials'))
    def test_invalid_login(self, login_page, username, password):
        login_page.login_to_espo(username, password)
        assert_equals(login_page.is_login_button_displayed, False)
