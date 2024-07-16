import pytest
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Mfa_Duo.mfa_duo_pageobjects.LoginPage import LoginPage
from Project_Mfa_Duo.mfa_duo_tests.DuoMfaTestBase import DuoMfaTestBase
from Project_Mfa_Duo.mfa_duo_tests.config.configholder import configholder


@pytest.fixture(autouse=True)
def setup_teardown():
    base = DuoMfaTestBase()
    base.before_method()
    yield base
    base.after_method()


@pytest.fixture(autouse=True)
def login_page(setup_teardown):
    login_page = LoginPage(setup_teardown.selenium_abstract_driver)
    return login_page


class TestLogin:
    @AllureReporter.allure_step_logger('Mfa_tests Login')
    def test_login(self, login_page):
        login_page.setUserName(configholder.get_instance().email)
        login_page.clickContinue()
        login_page.setPassword(configholder.get_instance().password)
        login_page.clickLogin()
        login_page.clickTextMe()
        login_page.setPasscode(configholder.get_instance().user_name, configholder.get_instance().encryption_key,
                               configholder.get_instance().numbers)
        login_page.clickSubmit()
