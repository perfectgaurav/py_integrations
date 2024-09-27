import time

from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.utilities.Waiter import Waiter

from Project_Salesforce.salesforce_pageobjects.utilities.CommonUtilities import CommonUtilities
from Project_Salesforce.salesforce_pageobjects.utilities.SalesforceUtilities import SalesforceUtilities


class LeadsPage:
    PAGE_NAME = "LeadsPage"

    def __init__(self, selenium_abstract_driver):
        self.page_name = "LeadsPage"  # Define page_name here
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver

    def clickCreateNewLeadBtn(self):
        SalesforceUtilities.click_link(self, self.PAGE_NAME, "createNewLead", True)

    def setSalutation(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "salutation").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "salutation")
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "salutation-type").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "salutation-type")

    def setFirstName(self, first_name):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "firstName").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "firstName").set_text(first_name)
        time.sleep(1)

    def setLastName(self, lastName):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lastName").scroll_to_element()
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lastName").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lastName").set_text(lastName)

    def enterLeadNameDetails(self, firstName, lastName):
        self.clickCreateNewLeadBtn()
        self.setSalutation()
        self.setFirstName(firstName)
        self.setLastName(lastName)

    def setRating(self):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "rating").scroll_to_element()
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "rating").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "rating")
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "rating-type").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "rating-type")

    def set_company_name(self, company):
        SalesforceUtilities.enter_text_into_field(self, self.PAGE_NAME, "company", company)

    def set_title(self, title):
        SalesforceUtilities.enter_text_into_field(self, self.PAGE_NAME, "title", title)

    def set_lead_source(self):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lead").scroll_to_element()
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lead").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "lead")
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lead-type").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "lead-type")

    def setIndustry(self):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "industry").scroll_to_element()
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "industry").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "industry")
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "industry-type").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "industry-type")

    def setEmail(self, email):
        SalesforceUtilities.enter_text_into_field(self, self.PAGE_NAME, "email", email)

    def setMobile(self, mobile):
        SalesforceUtilities.enter_text_into_field(self, self.PAGE_NAME, "mobile", mobile)

    def clickOnSaveBtn(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "saveBtn").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "saveBtn")

    def enterLeadDetails(self, company, title, email, mobile):
        self.setRating()
        self.set_company_name(company)
        self.set_title(title)
        self.set_lead_source()
        self.setIndustry()
        self.setEmail(email)
        self.setMobile(mobile)
        self.clickOnSaveBtn()

    def getLeadStatus(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "getLeadStatus"))
        element = self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "getLeadStatus").get_text()
        return element

    def clickChangeOwner(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "changeowner").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "changeowner")

    def setUser(self, searchUser):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "selectOwner").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "selectOwner")
        Waiter.wait_for(
            self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "searchUser").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "searchUser").set_text(searchUser)
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "confirmUser")

    def clickChangeOwnerButton(self):
        Waiter.wait_for(
            self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "changeownerbutton").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "changeownerbutton")

    def getToastMessage(self):
        return SalesforceUtilities.get_toast_message(self, self.PAGE_NAME)

    def changeOwner(self, searchUser):
        self.clickChangeOwner()
        self.setUser(searchUser)
        self.clickChangeOwnerButton()
        self.getToastMessage()

    def clickLogCall(self):
        SalesforceUtilities.click_link(self, self.PAGE_NAME, "logCall", True)

    def clickSave(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "save").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "save").scroll_to_element()
        CommonUtilities.perform_click(self, self.PAGE_NAME, "save", True)

    def logCall(self):
        self.clickLogCall()
        self.clickSave()

    def clickConvert(self):
        SalesforceUtilities.click_link(self, self.PAGE_NAME, "convert", True)

    def clickConvertBtn(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "convertbutton").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "convertbutton")
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "goToLeadsBtn").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "goToLeadsBtn")

    def clickContact(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "contactName").is_displayed())
        CommonUtilities.perform_click(self, self.PAGE_NAME, "contactName", True)

    def getCall(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "call").is_displayed())
        element = self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "call").scroll_to_element()
        print("ELEMENT", element)
        return element

    def getAccountMatch(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "accountMatch").is_displayed())
        element = self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "accountMatch").get_text()
        print("ELEMENT2", element)
        return element

    def getAccount(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "getAccount").is_displayed())
        return CommonUtilities.get_element_text(self, self.PAGE_NAME, "getAccount")

    def getContact(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "contactFetch").is_displayed())
        element = CommonUtilities.get_element_text(self, self.PAGE_NAME, "contactFetch")
        print("ELEMENT3", element)
        return element

    def fetchContact(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "contactFetch").is_displayed())
        return CommonUtilities.get_element_text(self, self.PAGE_NAME, "contactFetch")

    def searchDeleteUser(self, value):
        # Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "deleteField").is_displayed())
        # self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "deleteField").set_text(value)
        # self.selenium_abstract_driver.click_element(self.PAGE_NAME, "deleteField")
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "selectUser").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "selectUser")

    def confirmDeleteUser(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "deleteDropDown").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "deleteDropDown")
        Waiter.wait_for(
            self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "deleteDropDownButton").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "deleteDropDownButton")
        time.sleep(2)
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "confirmDelete").is_displayed())
        CommonUtilities.perform_click(self, self.PAGE_NAME, "confirmDelete", True)

    def deleteLead(self, value):
        self.searchDeleteUser(value)
        self.confirmDeleteUser()
