import time
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.utilities.Waiter import Waiter


class LoginPage:
    PAGE_NAME = "LoginPage"

    def __init__(self, selenium_abstract_driver):
        self.page_name = "LoginPage"  # Define page_name here
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver
        self.is_logged_in = False

    def set_username(self, username):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "UserNameTextBox").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "UserNameTextBox").set_text(username)

    def set_password(self, password):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").set_text(password)

    def click_login(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "LoginButton").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "LoginButton")

    def login_to_espo(self, username, password):
        self.set_username(username)
        self.set_password(password)
        self.click_login()

    def click_account(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "AccountOption").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "AccountOption")

    def test_result(self, text):
        element = self.selenium_abstract_driver.element_by_name("LoginPage", text)
        return element.get_text()

    def enter_search_data(self, search_text):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "AccountsSearchField").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "AccountsSearchField").set_text(search_text)

    def click_search_button(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SearchButton").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "SearchButton")

    def click_open_searched_data(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SearchedAccountsData").is_displayed())
        time.sleep(1)
        self.selenium_abstract_driver.click_element("LoginPage", "SearchedAccountsData")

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
        value = self.test_result("Mona")
        return value

    def click_on_edit(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "EditButton").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "EditButton")

    def overview_billing_address_filled(self, billing_address):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewBillingAddressField").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewBillingAddressField").set_text(
            billing_address)

    def overview_phone_filled(self, phone):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewPhoneField").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewPhoneField").set_text(phone)

    def overview_website_filled(self, website):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewWebsiteField").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewWebsiteField").set_text(website)

    def click_save(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SaveButton").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "SaveButton")

    def is_login_button_displayed(self):
        is_login_displayed = False
        try:
            if self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SaveButton").is_displayed():
                is_login_displayed = True
        except Exception as e:
            pass
        return is_login_displayed

    def page_title(self):
        return self.selenium_abstract_driver.get_title()
