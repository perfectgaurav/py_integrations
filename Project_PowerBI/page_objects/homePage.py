from Client.client_selenium.get_locator import GetLocator
from Client.client_selenium.selenium import SeleniumClient
from Core.utilities.validate import BaseValidator
from Project_Selenium.test.base_class import BaseClass


class HomePage(SeleniumClient, BaseValidator):
    client = BaseClass().client
    locator = GetLocator(BaseClass().locator_xml)

    # data to be picked from test data file
    def clickAddDashlet(self):
        locator_type_openDashLet, locator_openDashLet = self.locator.get_locator_info("OpenDashlet")
        self.client.click(locator_type_openDashLet, locator_openDashLet)

        locator_type_addDashLet, locator_addDashLet = self.locator.get_locator_info("AddDashlet")
        self.client.click(locator_type_addDashLet, locator_addDashLet)

    def click_add_calender(self):
        locator_type, locator = self.locator.get_locator_info("AddCalender")
        self.client.click(locator_type, locator)

    def add_calender(self):
        self.clickAddDashlet()
        self.click_add_calender()
