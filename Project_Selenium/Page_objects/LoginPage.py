import time
from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from selenium.webdriver.common.by import By

from Project_Selenium.Config.LocatorLoader import LocatorLoader


class LoginPage():
    PAGE_NAME = "LoginPage"
    LOGIN_BUTTON = "LoginButton"

    def __init__(self):
        # self.selenium_client = selenium_client
        self.SeleniumAbstractDriver = SeleniumAbstractDriver
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver=SeleniumAbstractDriver.get_web_driver(self)
        self.is_logged_in = False

    # def element_by_name(self, page_name, element_name):
    #     return self.web_driver.find_element(By.ID,"field-userName")

    def set_username(self, username):
        # self._wait_for_element_displayed("UserNameTextBox")
        self.SeleniumAbstractDriver.element_by_name(self, self.PAGE_NAME, "UserNameTextBox").set_text(username)

    def set_password(self, password):
        # self._wait_for_element_displayed("PasswordTextBox")
        self.SeleniumAbstractDriver.element_by_name(self, self.PAGE_NAME, "PasswordTextBox").set_text(password)

    def click_login(self):
        # self._wait_for_element_displayed(self.LOGIN_BUTTON)
        self.SeleniumAbstractDriver.element(self.PAGE_NAME, self.LOGIN_BUTTON).click()

    def login_to_espo(self, username, password):
        # if self.is_login_button_displayed():
        self.set_username(username)
        self.set_password(password)
        self.click_login()
        print("User has been logged in to the application")

    def get_page_title(self):
        return self.window().get_title()

    def app_logout(self):
        self._wait_for_element_displayed("NavigationMenu")
        self.SeleniumAbstractDriver.element(self.PAGE_NAME, "NavigationMenu").click()
        self._wait_for_element_displayed("LogoutLink")
        self.SeleniumAbstractDriver.element(self.PAGE_NAME, "LogoutLink").click()

    def is_login_button_displayed(self):
        try:
            self._wait_for_element_displayed(self.LOGIN_BUTTON)
            return True
        except Exception as e:
            return False

    def _wait_for_element_displayed(self, element_name):
        max_wait_time = 10  # Maximum wait time in seconds
        start_time = time.time()
        while time.time() - start_time < max_wait_time:
            if self.SeleniumAbstractDriver.element(self.PAGE_NAME, element_name).is_displayed():
                return
            time.sleep(0.5)
        raise TimeoutError(f"Element {element_name} not displayed within {max_wait_time} seconds.")
