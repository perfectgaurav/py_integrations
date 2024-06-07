import time
from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.driver.api.DriverOptions import DriverOptions
from Runner.TestCaseBase import TestCaseBase

class EspoPOMTestBase(TestCaseBase):
    def __init__(self):
        self.web_driver = None
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.selenium_abstract_driver = SeleniumAbstractDriver
        self.APP_URL = "https://ngro.espocloud.com/"

    def before_method(self):
        # Set up DriverOptions
        options = DriverOptions()
        options.set_browser("CHROME")
        options.set_capabilities({"browserName": "chrome"})
        web_driver = self.selenium_driver_factory.create_concrete(options).get_web_driver()
        self.selenium_abstract_driver(web_driver).go(self.APP_URL)
        time.sleep(5)

