import logging
import time
from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.driver.api.DriverOptions import DriverOptions
from Runner.TestCaseBase import TestCaseBase

from Project_Selenium.Config.EspoConfigHolder import EspoConfigHolder


class EspoPOMTestBase(TestCaseBase):
    def __init__(self):
        super().__init__()  # Ensure proper initialization of the base class
        self.web_driver = None
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.selenium_abstract_driver = None
        self.APP_URL = EspoConfigHolder.get_instance().application_url

    def before_method(self):
        options = DriverOptions()
        options.set_browser(EspoConfigHolder.get_instance().initiate_browser)
        options.set_capabilities({"browserName": "chrome"})

        # Create web driver using SeleniumDriverFactory
        self.web_driver = self.selenium_driver_factory.create_concrete(options).get_web_driver()
        if not self.web_driver:
            raise RuntimeError("Failed to create WebDriver instance.")

        # Initialize SeleniumAbstractDriver
        self.selenium_abstract_driver = SeleniumAbstractDriver(self.web_driver)

        # Navigate to the application URL
        self.selenium_abstract_driver.go(self.APP_URL)
        return self.selenium_abstract_driver

    def after_method(self):
        if self.selenium_abstract_driver:
            self.selenium_abstract_driver.quit()
            self.selenium_abstract_driver = None
        if self.web_driver:
            self.web_driver.quit()
            self.web_driver = None
