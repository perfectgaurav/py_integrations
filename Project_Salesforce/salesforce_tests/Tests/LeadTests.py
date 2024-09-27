import pytest
import allure
from Core.utilities.AssertUtil import assert_equals
from Reporter.allure_reporter.allure_report import AllureReporter

from Project_Salesforce.salesforce_data.TestDataProvider import TestDataProvider
from Project_Salesforce.salesforce_pageobjects.LeadsPage import LeadsPage
from Project_Salesforce.salesforce_pageobjects.LoginPage import LoginPage
from Project_Salesforce.salesforce_pageobjects.HomePage import HomePage
from Project_Salesforce.salesforce_pageobjects.data.DataConstants import DataConstants
from Project_Salesforce.salesforce_tests.Tests.base.SalesforceTestBase import SalesforceTestBase


@pytest.fixture(autouse=True)
def setup_teardown():
    base = SalesforceTestBase()
    base.before_method()
    yield base
    base.after_method()


AllureReport = AllureReporter()


@pytest.fixture(autouse=True)
def login_page(setup_teardown):
    login_page = LoginPage(setup_teardown.selenium_abstract_driver)
    return login_page


@pytest.fixture(autouse=True)
def home_page(setup_teardown):
    home_page = HomePage(setup_teardown.selenium_abstract_driver)
    return home_page


@pytest.fixture(autouse=True)
def leads_page(setup_teardown):
    leads_page = LeadsPage(setup_teardown.selenium_abstract_driver)
    return leads_page


class TestLead:

    @allure.severity(allure.severity_level.CRITICAL)
    @AllureReport.allure_step_logger('Logging in with valid credentials')
    @allure.description("This test method is providing valid credentials for successful login.")
    @allure.title("Create Lead Test")
    @pytest.mark.parametrize(
        "username,password,encryptionKey,salutation,firstName,lastName,company,title,email,mobile,searchUser",
        TestDataProvider().credentials('verifyLogin'))
    def test_create_lead(self, login_page, home_page, leads_page, username, password, encryptionKey, salutation,
                         firstName, lastName, company, title, email, mobile, searchUser):
        login_page.login(username, password, encryptionKey)
        home_page.clickOnLeadsTab()
        self.contact = f"{salutation} {firstName} {lastName}"
        self.name = f"{firstName} {lastName}"
        leads_page.enterLeadNameDetails(firstName, lastName)
        leads_page.enterLeadDetails(company, title, email, mobile)
        assert_equals(leads_page.getToastMessage(), f'Lead "{self.contact}" was created.')
        leads_page.changeOwner(searchUser)
        assert_equals(leads_page.getLeadStatus(), DataConstants.WORKING_LEAD_STATUS)
        leads_page.logCall()
        leads_page.clickConvert()
        assert_equals(leads_page.getAccountMatch(), DataConstants.ACCOUNT_MATCH_ZERO)
        leads_page.clickConvertBtn()
        leads_page.clickContact()

    @allure.severity(allure.severity_level.CRITICAL)
    @AllureReport.allure_step_logger('Logging in with valid credentials')
    @allure.description("This test method is providing valid credentials for successful login.")
    @allure.title("Delete Lead Test")
    @pytest.mark.parametrize("username,password,encryptionKey,firstName",
                             TestDataProvider().credentials('deleteAccount'))
    def test_deleteContactTest(self, login_page, home_page, leads_page, username, password, encryptionKey,firstName):
        login_page.login(username, password, encryptionKey)
        home_page.clickOnContactsTab()
        leads_page.deleteLead(firstName)
