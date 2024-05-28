from Client.client_selenium.get_locator import GetLocator
from Client.client_selenium.selenium import SeleniumClient
from Core.utilities.validate import BaseValidator
from Project_PowerBI.test.base_class import BaseClass


class LoginPage(SeleniumClient, BaseValidator):
    client = BaseClass().client
    locator = GetLocator(BaseClass().locator_xml)

    # data to be picked from test data file
    def set_username(self, username):
        locator_type, locator = self.locator.get_locator_info("UserNameTextBox")
        self.client.input_text(by=locator_type, value=locator, text=username)

    def set_password(self, password):
        locator_type, locator = self.locator.get_locator_info("PasswordTextBox")
        self.client.input_text(by=locator_type, value=locator, text=password)

    def click_login(self):
        locator_type, locator = self.locator.get_locator_info("LoginButton")
        self.client.click(by=locator_type, value=locator)

    def login_espocrm(self, username, password):
        self.set_username(username)
        self.set_password(password)
        self.click_login()
