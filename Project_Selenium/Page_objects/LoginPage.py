from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.driver.api.DriverOptions import DriverOptions


class LoginPage:
    PAGE_NAME = "LoginPage"
    LOGIN_BUTTON = "LoginButton"


    def __init__(self, web_driver):
        self.page_name = "LoginPage"  # Define page_name here
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = web_driver
        self.selenium_abstract_driver = SeleniumAbstractDriver(self.web_driver)

        self.is_logged_in = False

    def set_username(self, username):
        # self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "UserNameTextBox").send_keys(username)
        self.selenium_abstract_driver.element_by_name_enterTest(self.page_name, "UserNameTextBox", username)

    def set_password(self, password):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").send_keys(password)

    def click_login(self):
        self.selenium_abstract_driver.click_element("LoginPage", "LoginButton")

    def login_to_espo(self, username, password):
        self.set_username(username)
        self.set_password(password)
        self.click_login()
        self.is_logged_in = True
        print("User has been logged in to the application")

    def get_page_title(self):
        return self.selenium_abstract_driver.window().get_title()

    def app_logout(self):
        # Add your logout implementation here
        pass
