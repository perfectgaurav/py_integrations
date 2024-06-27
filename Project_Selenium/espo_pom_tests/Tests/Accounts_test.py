import pytest
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Selenium.espo_pom_tests.Config.EspoConfigHolder import EspoConfigHolder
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


class TestEdit:
    @AllureReporter.allure_step_logger("Login to Espo")
    def login_to_espo(self, login_page, username, password):
        return login_page.login_to_espo(username, password)

    @AllureReporter.allure_step_logger("Search Account")
    def search_account(self, login_page, search):
        login_page.search_account_name(search)

    @AllureReporter.allure_step_logger("Edit Account")
    def edit_account(self, login_page, address, phone, website):
        return login_page.edit_account(address, phone, website)

    @pytest.mark.parametrize("username,password,account,address,phone,website",
                             JsonTestProvider().credentials('updateDetailsOnOverview'))
    def test_edit_account(self, login_page, username, password, account, address, phone, website):
        test_edit = TestEdit()
        test_edit.login_to_espo(login_page, username, password)
        test_edit.search_account(login_page, account)
        assert_equals(test_edit.edit_account(login_page, address, phone, website),
                      EspoConfigHolder.get_instance().edit_test)
