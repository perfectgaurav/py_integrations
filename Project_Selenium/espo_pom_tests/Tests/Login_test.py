import pytest
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Selenium.espo_data.JsonTestProvider import JsonTestProvider
from Project_Selenium.espo_data.TestDataProvider import TestDataProvider
from Project_Selenium.espo_pageobjects.LoginPage import LoginPage
from Project_Selenium.espo_pom_tests.EspoPOMTestBase import EspoPOMTestBase


@pytest.fixture(autouse=True)
def setup_teardown():
    base = EspoPOMTestBase()
    base.before_method()
    yield base
    base.after_method()


@pytest.fixture(autouse=True)
def login_page(setup_teardown):
    login_page = LoginPage(setup_teardown.selenium_abstract_driver)
    return login_page


@pytest.mark.usefixtures("screenshot_on_finish")
class TestLogin:

    @AllureReporter.allure_step_logger('espo_pom_tests Login')
    @pytest.mark.parametrize("username,password,pagetitle", TestDataProvider().credentials('verifyLogin'))
    def test_login(self, login_page, username, password, pagetitle):
        login_page.login_to_espo(username, password)
        assert_equals(login_page.page_title(), pagetitle)

    @AllureReporter.allure_step_logger('espo_pom_tests Invalid Login')
    @pytest.mark.parametrize("username,password", JsonTestProvider().credentials('invalidCredentials'))
    def test_invalid_login(self, login_page, username, password):
        login_page.login_to_espo(username, password)
        assert_not_equals(login_page.is_login_button_displayed, False)
