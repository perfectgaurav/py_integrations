import pytest
import allure
from Core.utilities.AssertUtil import assert_equals
from Reporter.allure_reporter.allure_report import AllureReporter

from Project_Salesforce.salesforce_data.TestDataProvider import TestDataProvider
from Project_Salesforce.salesforce_pageobjects.ContactsPage import ContactsPage
from Project_Salesforce.salesforce_pageobjects.LeadsPage import LeadsPage
from Project_Salesforce.salesforce_pageobjects.LoginPage import LoginPage
from Project_Salesforce.salesforce_pageobjects.HomePage import HomePage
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


@pytest.fixture(autouse=True)
def contact_page(setup_teardown):
    contact_page = ContactsPage(setup_teardown.selenium_abstract_driver)
    return contact_page


class TestContacts:

    @allure.severity(allure.severity_level.CRITICAL)
    @AllureReport.allure_step_logger('Logging in with valid credentials')
    @allure.description("This test method is providing valid credentials for successful login.")
    @allure.title("Create Contact Test")
    @pytest.mark.parametrize(
        "username,password,encryptionKey,firstName,lastName,title,email,mobile,phone,department,fax,street,city,state,zipcode,country,contact",
        TestDataProvider().credentials('contactdetails'))
    def test_create_contact(self, login_page, home_page, contact_page, username, password, encryptionKey, firstName,
                            lastName, title, email, mobile,
                            phone, department, fax, street, city, state, zipcode, country, contact):
        login_page.login(username, password, encryptionKey)
        home_page.clickOnContactsTab()
        contact_page.enterContactNameDetails(firstName, lastName, title, )
        contact_page.enterContactDetails(email, phone, mobile, department, fax)
        contact_page.enterAddressDetails(street, city, state, zipcode, country)
        assert_equals(contact_page.getToastMessage(), f'Contact "{contact}" was created.')

    @allure.severity(allure.severity_level.CRITICAL)
    @AllureReport.allure_step_logger('Logging in with valid credentials')
    @allure.description("This test method is providing valid credentials for successful login.")
    @allure.title("Delete Contact Test")
    @pytest.mark.parametrize("username,password,encryptionKey,firstName",
                             TestDataProvider().credentials('deleteAccount'))
    def test_deleteContactTest(self, login_page, home_page, leads_page, username, password, encryptionKey, firstName):
        login_page.login(username, password, encryptionKey)
        home_page.clickOnContactsTab()
        leads_page.deleteLead(firstName)
