import time

from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.utilities.Waiter import Waiter

from Project_Salesforce.salesforce_pageobjects.utilities.CommonUtilities import CommonUtilities
from Project_Salesforce.salesforce_pageobjects.utilities.SalesforceUtilities import SalesforceUtilities


class HomePage:
    PAGE_NAME = "HomePage"

    def __init__(self, selenium_abstract_driver):
        self.page_name = "HomePage"  # Define page_name here
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver

    def clickOnLeadsTab(self):
        CommonUtilities.perform_click(self, self.PAGE_NAME, "leadsTab", True)

    def clickOnContactsTab(self):
        CommonUtilities.perform_click(self, self.PAGE_NAME, "contactsTab", True)
