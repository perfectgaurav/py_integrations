import pytest

from Project_Selenium.Config.EspoConfigHolder import EspoConfigHolder
from Project_Selenium.Page_objects.LoginPage import LoginPage
from Core.utilities.validate import *
from Project_Selenium.Test.EspoPOMTestBase import EspoPOMTestBase
from Reporter.allure_reporter.allure_report import AllureReporter


class EditTest(EspoPOMTestBase):

    def __init__(self, request):
        super().__init__(request)
        self.login_page = LoginPage(self.before_method())

    @AllureReporter.allure_step_logger("Login to Espo")
    def login_to_espo(self, username, password):
        return self.login_page.login_to_espo(username, password)

    @AllureReporter.allure_step_logger("Search Account")
    def search_account(self):
        self.login_page.search_account_name("Mona Mary")

    @AllureReporter.allure_step_logger("Edit Account")
    def edit_account(self):
        return self.login_page.edit_account("Sec 18,Gurugram", "9021342111", "example.com")

    def teardown(self):
        self.after_method()


@pytest.fixture
def edit_test(request):
    login_test_instance = EditTest(request)
    yield login_test_instance
    login_test_instance.teardown()


def test_edit_account(edit_test):
    edit_test.login_to_espo(EspoConfigHolder.get_instance().username, EspoConfigHolder.get_instance().password)
    edit_test.search_account()
    assert_equals(edit_test.edit_account(), EspoConfigHolder.get_instance().edit_test)
