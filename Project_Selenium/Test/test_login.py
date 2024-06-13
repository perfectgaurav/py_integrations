import subprocess

import pytest
from Project_Selenium.Page_objects.LoginPage import LoginPage
from Core.utilities.validate import *
from Project_Selenium.Test.EspoPOMTestBase import EspoPOMTestBase
from Reporter.allure_reporter.allure_report import AllureReporter


class LoginTest(EspoPOMTestBase):

    def __init__(self):
        super().__init__()
        self.login_page = LoginPage(self.before_method())

    @AllureReporter.allure_step_logger("Login to Espo")
    def login_to_espo(self, username, password):
        return self.login_page.login_to_espo(username, password)

    @AllureReporter.allure_step_logger("Search Account")
    def search_account(self):
        self.login_page.search_account_name("Mona Mary")

    @AllureReporter.allure_step_logger("Edit Account")
    def edit_account(self):
        return self.login_page.edit_account("Sec 18, Gurugram", "9021342111", "example.com")

    def teardown(self):
        self.after_method()


@pytest.fixture
def login_test():
    login_test_instance = LoginTest()
    yield login_test_instance
    login_test_instance.teardown()


def test_login_to_espo(login_test):
    assert_equals(login_test.login_to_espo("admin", "95128846"), "Calendar")


def test_invalid_credentials(login_test):
    assert_not_equals(login_test.login_to_espo("admin", "123415"), "Calendar")
