import time
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.utilities.Waiter import Waiter

# LoginPage class to interact with the LoginPage elements of the application using a Selenium driver
class LoginPage:
    PAGE_NAME = "LoginPage"

    # Initialize the class with a Selenium abstract driver
    def __init__(self, selenium_abstract_driver):
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver
        self.is_logged_in = False

    # Method to set the username in the login form
    def set_username(self, username):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "UserNameTextBox").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "UserNameTextBox").set_text(username)

    # Method to set the password in the login form
    def set_password(self, password):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").set_text(password)

    # Method to click the login button
    def click_login(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "LoginButton").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "LoginButton")

    # Method to log in to the application with the provided username and password
    def login_to_espo(self, username, password):
        self.set_username(username)
        self.set_password(password)
        self.click_login()
        return self

    # Method to click the account option
    def click_account(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "AccountOption").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "AccountOption")

    # Method to retrieve text from a specified element
    def test_result(self, text):
        element = self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, text)
        return element.get_text()

    # Method to enter search data into the account search field
    def enter_search_data(self, search_text):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "AccountsSearchField").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "AccountsSearchField").set_text(search_text)

    # Method to click the search button
    def click_search_button(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SearchButton").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "SearchButton")

    # Method to click the first result in the search results
    def click_open_searched_data(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SearchedAccountsData").is_displayed())
        time.sleep(1)
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "SearchedAccountsData")

    # Method to search for an account by name
    def search_account_name(self, search_text):
        self.click_account()
        self.enter_search_data(search_text)
        self.click_search_button()
        self.click_open_searched_data()
        return self

    # Method to edit account details
    def edit_account(self, billing_address, phone, website):
        self.click_on_edit()
        self.overview_billing_address_filled(billing_address)
        self.overview_phone_filled(phone)
        self.overview_website_filled(website)
        self.click_save()
        value = self.test_result("Mona")
        return value

    # Method to click the edit button
    def click_on_edit(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "EditButton").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "EditButton")

    # Method to fill in the billing address in the overview section
    def overview_billing_address_filled(self, billing_address):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewBillingAddressField").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewBillingAddressField").set_text(billing_address)

    # Method to fill in the phone number in the overview section
    def overview_phone_filled(self, phone):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewPhoneField").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewPhoneField").set_text(phone)

    # Method to fill in the website in the overview section
    def overview_website_filled(self, website):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewWebsiteField").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewWebsiteField").set_text(website)

    # Method to click the save button
    def click_save(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SaveButton").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "SaveButton")

    # Method to check if the login button is displayed
    def is_login_button_displayed(self):
        is_login_displayed = False
        try:
            if self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SaveButton").is_displayed():
                is_login_displayed = True
        except Exception as e:
            pass
        return is_login_displayed

    # Method to get the page title
    def page_title(self):
        return self.selenium_abstract_driver.get_title()
