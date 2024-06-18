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


class TestLogin:
    @AllureReporter.allure_step_logger('Test Login')
    def test_login(self, login_page):
        login_page.login_to_espo('nagarro', 'nagarro@123')
        assert_equals(login_page.page_title(), EspoConfigHolder.get_instance().page_title)

    @AllureReporter.allure_step_logger('Test Invalid Login')
    def test_invalid_login(self, login_page):
        login_page.login_to_espo('wronguser', 'wrongpass')
        assert_not_equals(login_page.is_login_button_displayed, False)