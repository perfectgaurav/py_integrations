from Core.utilities.logger_helper import setup_logging
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.utilities.Waiter import Waiter

from Project_Salesforce.salesforce_pageobjects.utilities.CommonUtilities import CommonUtilities
from Project_Salesforce.salesforce_pageobjects.utilities.SalesforceUtilities import SalesforceUtilities


class ContactsPage:
    PAGE_NAME = "ContactsPage"

    def __init__(self, selenium_abstract_driver):
        self.page_name = "AccountsPage"  # Define page_name here
        self.logs = setup_logging()
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver
        self.is_logged_in = False

    def clickOnContactsTab(self):
        CommonUtilities.perform_click(self, self.PAGE_NAME, "contactsTab", True)

    def clickCreateNewContactBtn(self):
        Waiter.wait_for(
            self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "createNewContact").is_displayed())
        CommonUtilities.perform_click(self, self.PAGE_NAME, "createNewContact", True)

    def setFirstName(self, firstName):
        Waiter.wait_for(
            self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "firstName").is_displayed())
        CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "firstName", firstName)

    def setLastName(self, lastName):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lastName").scroll_to_element()
        Waiter.wait_for(
            self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lastName").is_displayed())
        CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "lastName", lastName)

    def setTitle(self, title):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "title").scroll_to_element()
        if title:
            CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "title", title)

    def enterContactNameDetails(self, firstName, lastName, title):
        self.clickCreateNewContactBtn()
        self.setFirstName(firstName)
        self.setLastName(lastName)
        self.setTitle(title)

    def setEmail(self, email):
        if email:
            CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "email", email)

    def setPhone(self, phone):
        if phone:
            CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "phone", phone)

    def setMobile(self, mobile):
        if mobile:
            CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "mobile", mobile)

    def setDepartment(self, department):
        if department:
            CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "department", department)

    def setFax(self, fax):
        if fax:
            CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "fax", fax)

    def enterContactDetails(self, email, phone, mobile, department, fax):
        self.setEmail(email)
        self.setPhone(phone)
        self.setMobile(mobile)
        self.setDepartment(department)
        self.setFax(fax)

    def setStreet(self, street):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "mailingStreet").scroll_to_element()
        if street:
            CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "mailingStreet", street)

    def setCity(self, city):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "mailingCity").scroll_to_element()
        if city:
            CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "mailingCity", city)

    def setState(self, state):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "mailingState").scroll_to_element()
        if state:
            CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "mailingState", state)

    def setZipCode(self, zipCode):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "mailingZipCode").scroll_to_element()
        if zipCode:
            CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "mailingZipCode", zipCode)

    def setCountry(self, country):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "mailingCountry").scroll_to_element()
        if country:
            CommonUtilities.enter_text_into_field(self, self.PAGE_NAME, "mailingCountry", country)

    def clickOnSaveBtn(self):
        Waiter.wait_for(
            self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "saveBtn").is_displayed())

        CommonUtilities.perform_click(self, self.PAGE_NAME, "saveBtn", True)

    def enterAddressDetails(self, street, city, state, zipCode, country):
        self.setStreet(street)
        self.setCity(city)
        self.setState(state)
        self.setZipCode(zipCode)
        self.setCountry(country)
        self.clickOnSaveBtn()

    def getToastMessage(self):
        return SalesforceUtilities.get_toast_message(self, self.PAGE_NAME)
