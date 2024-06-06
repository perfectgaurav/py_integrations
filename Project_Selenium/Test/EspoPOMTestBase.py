import time
from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.driver.api.DriverOptions import DriverOptions
from Runner.TestCaseBase import TestCaseBase
from selenium.common import WebDriverException
from Project_Selenium.Page_objects.LoginPage import LoginPage


class EspoPOMTestBase(TestCaseBase):
    def __init__(self):
        self.web_driver = None
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.selenium_abstract_driver = SeleniumAbstractDriver
        self.LoginPage = LoginPage
        self.APP_URL = "http://10.127.129.52/espocrm/"

    def before_method(self):
        try:
            # Set up DriverOptions
            options = DriverOptions()
            options.set_browser("CHROME")
            options.set_capabilities({"browserName": "chrome"})
            web_driver = self.selenium_driver_factory.create_concrete(options).get_web_driver()
            self.selenium_abstract_driver(web_driver).go("https://ngro.espocloud.com/")
            time.sleep(5)
        except WebDriverException as e:
            print(f"WebDriverException: {e}")
            if self.web_driver:
                self.web_driver.quit()
            raise e

    def login_to_espo(self, username, password):
        # if self.is_login_button_displayed():
        self.LoginPage.set_username(self,username)
        self.LoginPage.set_password(self,password)
        self.LoginPage.click_login(self)
        print("User has been logged in to the application")
