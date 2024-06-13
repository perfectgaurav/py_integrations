import time
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory


class LoginPage:
    PAGE_NAME = "LoginPage"

    def __init__(self, selenium_abstract_driver):
        self.page_name = "LoginPage"  # Define page_name here
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver

    def set_username(self, username):
        self.selenium_abstract_driver.enter_keys(self.PAGE_NAME, "UserNameTextBox", username)
        time.sleep(1)

    def set_password(self, password):
        self.selenium_abstract_driver.enter_keys(self.PAGE_NAME, "PasswordTextBox", password)
        time.sleep(1)

    def click_login(self):
        self.selenium_abstract_driver.click_element("LoginPage", "LoginButton")
        time.sleep(1)

    def login_to_espo(self, username, password):
        self.set_username(username)
        self.set_password(password)
        self.click_login()
        return self.check_calender("valid_calender")

    def click_account(self):
        self.selenium_abstract_driver.click_element("LoginPage", "AccountOption")
        time.sleep(1)

    def get_title(self):
        time.sleep(1)
        return self.selenium_abstract_driver.get_title()

    def check_calender(self, text):
        return self.selenium_abstract_driver.get_text("LoginPage", text)

    def click_menu(self):
        time.sleep(1)
        self.selenium_abstract_driver.click_element("LoginPage", "Menu")

    def set_text(self, text):
        return self.selenium_abstract_driver.get_text("LoginPage", text)

    def enter_search_data(self, search_text):
        self.selenium_abstract_driver.enter_keys(self.PAGE_NAME, "AccountsSearchField", search_text)
        time.sleep(1)

    def click_search_button(self):
        self.selenium_abstract_driver.click_element("LoginPage", "SearchButton")
        time.sleep(1)

    def click_open_searched_data(self):
        self.selenium_abstract_driver.click_element("LoginPage", "SearchedAccountsData")
        time.sleep(1)

    def search_account_name(self, search_text):
        self.click_account()
        self.enter_search_data(search_text)
        self.click_search_button()
        self.click_open_searched_data()

    def edit_account(self, billing_address, phone, website):
        self.click_on_edit()
        self.overview_billing_address_filled(billing_address)
        self.overview_phone_filled(phone)
        self.overview_website_filled(website)
        self.click_save()
        value = self.set_text("Mona")
        return value

    def click_on_edit(self):
        self.selenium_abstract_driver.click_element("LoginPage", "EditButton")
        time.sleep(1)

    def overview_billing_address_filled(self, billing_address):
        self.selenium_abstract_driver.clear_field(self.PAGE_NAME, "OverviewBillingAddressField")
        self.selenium_abstract_driver.enter_keys(self.PAGE_NAME, "OverviewBillingAddressField", billing_address)
        time.sleep(1)

    def overview_phone_filled(self, phone):
        self.selenium_abstract_driver.clear_field(self.PAGE_NAME, "OverviewPhoneField")
        self.selenium_abstract_driver.enter_keys(self.PAGE_NAME, "OverviewPhoneField", phone)
        time.sleep(1)

    def overview_website_filled(self, website):
        self.selenium_abstract_driver.clear_field(self.PAGE_NAME, "OverviewWebsiteField")
        self.selenium_abstract_driver.enter_keys(self.PAGE_NAME, "OverviewWebsiteField", website)
        time.sleep(1)

    def click_save(self):
        self.selenium_abstract_driver.click_element("LoginPage", "SaveButton")
        time.sleep(1)