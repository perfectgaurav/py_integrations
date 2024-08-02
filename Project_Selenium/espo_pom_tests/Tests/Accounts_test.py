import pytest
import allure
from Core.annotation.ReportingMetaData import reporting_meta_data
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Selenium.espo_pom_tests.Config.EspoConfigHolder import EspoConfigHolder
from Project_Selenium.espo_data.JsonTestProvider import JsonTestProvider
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


class TestEdit:
    @AllureReport.allure_step_logger("Logging in with valid credentials")
    def login_to_espo(self, login_page, username, password):
        return login_page.login_to_espo(username, password)

    @AllureReport.allure_step_logger("Searching for the account")
    def search_account(self, login_page, search):
        login_page.search_account_name(search)

    @AllureReport.allure_step_logger("Updating the details in the account")
    def edit_account(self, login_page, address, phone, website):
        return login_page.edit_account(address, phone, website)

    @reporting_meta_data(issue_id="KAN-T4")
    @AllureReport.allure_step_logger('Modifying the details of the provided account')
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description(
        "This test method is modifying the account details with the user provided parameters.")
    @allure.title("Edit Account Test")
    @pytest.mark.parametrize("username,password,account,address,phone,website",
                             JsonTestProvider().credentials('updateDetailsOnOverview'))
    def test_edit_account(self, login_page, username, password, account, address, phone, website):
        test_edit = TestEdit()
        test_edit.login_to_espo(login_page, username, password)
        test_edit.search_account(login_page, account)
        assert_equals(test_edit.edit_account(login_page, address, phone, website),
                      EspoConfigHolder.get_instance().edit_test)
