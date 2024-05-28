from Client.client_selenium.get_locator import GetLocator
from Client.client_selenium.selenium import SeleniumClient
from Core.utilities.validate import BaseValidator, assert_equals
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

    def click_account(self):
        locator_type, locator = self.locator.get_locator_info("AccountOption")
        self.client.click(by=locator_type, value=locator)

    def enter_search_data(self, search_text):
        locator_type, locator = self.locator.get_locator_info("AccountsSearchField")
        self.client.input_text(by=locator_type, value=locator, text=search_text)

    def click_search_button(self):
        locator_type, locator = self.locator.get_locator_info("SearchButton")
        self.client.click(by=locator_type, value=locator)

    def click_open_searched_data(self):
        locator_type, locator = self.locator.get_locator_info("SearchedAccountsData")
        self.client.click(by=locator_type, value=locator)

    def fetch_account_name(self):
        locator_type, locator = self.locator.get_locator_info("OverviewNameDisplay")
        fetch_data = self.client.get_text(by=locator_type, value=locator)
        return fetch_data

    def search_account_name(self, search_text):
        self.click_account()
        self.enter_search_data(search_text)
        self.click_search_button()
        self.click_open_searched_data()



    def login_espocrm(self, username, password):
        self.set_username(username)
        self.set_password(password)
        self.click_login()
