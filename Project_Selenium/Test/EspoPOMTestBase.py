import time

from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.driver.api.DriverOptions import DriverOptions
from Runner.TestCaseBase import TestCaseBase


class EspoPOMTestBase(TestCaseBase):
    def __init__(self):
        super().__init__()  # Ensure proper initialization of the base class
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.selenium_abstract_driver = None
        self.web_driver = None
        self.APP_URL = "https://ngro.espocloud.com/"

    def before_method(self):
        # Set up DriverOptions
        options = DriverOptions()
        options.set_browser("CHROME")
        options.set_capabilities({"browserName": "chrome"})

        # Create web driver using SeleniumDriverFactory
        self.web_driver = self.selenium_driver_factory.create_concrete(options).get_web_driver()
        if not self.web_driver:
            raise RuntimeError("Failed to create WebDriver instance.")

        # Initialize SeleniumAbstractDriver
        self.selenium_abstract_driver = SeleniumAbstractDriver(self.web_driver)

        # Navigate to the application URL
        self.selenium_abstract_driver.go(self.APP_URL)
        time.sleep(2)  # Optional: Add a delay if needed

    def after_method(self):
        if self.selenium_abstract_driver:
            self.selenium_abstract_driver.quit()
            self.selenium_abstract_driver = None
        if self.web_driver:
            self.web_driver.quit()
            self.web_driver = None