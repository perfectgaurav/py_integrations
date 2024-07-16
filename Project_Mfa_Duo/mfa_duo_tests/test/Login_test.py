import pytest
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Mfa_Duo.mfa_duo_pageobjects.LoginPage import LoginPage
from Project_Mfa_Duo.mfa_duo_tests.DuoMfaTestBase import DuoMfaTestBase
from Project_Mfa_Duo.Mfa_data.TestDataProvider import TestDataProvider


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
    @AllureReporter.allure_step_logger('mfa_test Login')
    @pytest.mark.parametrize("username,password,pagetitle,app_username,encryption_key",
                             TestDataProvider().credentials('verifyLogin'))
    def test_login(self, login_page, username, password, pagetitle, app_username, encryption_key):
        login_page.setUserName(username)
        login_page.clickContinue()
        login_page.setPassword(password)
        login_page.clickLogin()
        login_page.setPasscode(app_username, encryption_key)
        login_page.clickSubmit()
        assert_equals(login_page.page_title(), pagetitle)
