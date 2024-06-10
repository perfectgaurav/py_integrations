from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory


class LoginPage:
    PAGE_NAME = "LoginPage"

    def __init__(self, selenium_abstract_driver):
        self.page_name = "LoginPage"  # Define page_name here
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver
        self.is_logged_in = False

    def set_username(self, username):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "UserNameTextBox").send_keys(username)

    def set_password(self, password):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").send_keys(password)

    def click_login(self):
        self.selenium_abstract_driver.click_element("LoginPage", "LoginButton")

    def login_to_espo(self, username, password):
        self.click_login()
        self.set_username(username)
        self.set_password(password)
        self.click_login()
        self.is_logged_in = True
        print("User has been logged in to the application")

    def get_page_title(self):
        return self.selenium_abstract_driver.window().get_title()
