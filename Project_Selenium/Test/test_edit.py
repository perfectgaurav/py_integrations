import pytest
from Core.utilities.validate import *
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Selenium.Config.EspoConfigHolder import EspoConfigHolder
from Project_Selenium.Page_objects.LoginPage import LoginPage
from Project_Selenium.Test.EspoPOMTestBase import EspoPOMTestBase


@pytest.fixture()
def setup_teardown(request):
    base = EspoPOMTestBase()
    base.before_method()
    yield base
    base.after_method()


@pytest.fixture()
def login_page(setup_teardown):
    login_page = LoginPage(setup_teardown.selenium_abstract_driver)
    return login_page


class TestEdit:
    @AllureReporter.allure_step_logger("Login to Espo")
    def login_to_espo(self, login_page, username, password):
        return login_page.login_to_espo(username, password)

    @AllureReporter.allure_step_logger("Search Account")
    def search_account(self, login_page):
        login_page.search_account_name("Mona Mary")

    @AllureReporter.allure_step_logger("Edit Account")
    def edit_account(self, login_page):
        return login_page.edit_account("Sec 18, Gurugram", "9021342111", "example.com")

    def test_edit_account(self,login_page):
        test_edit = TestEdit()
        test_edit.login_to_espo(login_page, EspoConfigHolder.get_instance().username,
                                EspoConfigHolder.get_instance().password)
        test_edit.search_account(login_page)
        assert_equals(test_edit.edit_account(login_page), EspoConfigHolder.get_instance().edit_test)
