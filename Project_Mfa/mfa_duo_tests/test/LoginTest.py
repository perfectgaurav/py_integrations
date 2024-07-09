import pytest
from Core.utilities.AssertUtil import assert_not_equals
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Mfa.mfa_data.TestDataProvider import TestDataProvider
from Project_Mfa.mfa_duo_tests.MFATestBase import MFATestBase
from Project_Mfa.mfa_pageobjects.LoginPage import LoginPage


@pytest.fixture(autouse=True)
def setup_teardown():
    base = MFATestBase()
    base.before_method()
    yield base
    base.after_method()


@pytest.fixture(autouse=True)
def login_page(setup_teardown):
    login_page = LoginPage(setup_teardown.selenium_abstract_driver)
    return login_page


class TestLogin:
    @AllureReporter.allure_step_logger('espo_pom_tests Login')
    @pytest.mark.parametrize("username,password", TestDataProvider().credentials('verifyLogin'))
    def test_login(self, login_page, username, password):
        login_page.login_to_espo( username, password)
        assert_not_equals(login_page.is_verify_button_displayed(), False)
