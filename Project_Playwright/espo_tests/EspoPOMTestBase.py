from Client.client_playwright.PlaywrightDriverFactory import PlaywrightDriverFactory
from Core.driver.api.DriverOptions import DriverOptions
from Core.utilities.logger_helper import setup_logging
from Runner.TestCaseBase import TestCaseBase
from Core.utilities.validate import BaseValidator

from Project_Playwright.espo_tests.Config.EspoConfigHolder import EspoConfigHolder


class EspoPOMTestBase(TestCaseBase, BaseValidator):
    def __init__(self):
        super().__init__()
        self.web_driver = None
        self.playwright_driver_factory = PlaywrightDriverFactory()
        self.selenium_abstract_driver = None
        self.APP_URL = EspoConfigHolder.get_instance().application_url
        self.logs = setup_logging()

    def before_method(self):
        self.log_result(True, info_log="Initializing WebDriver")
        # self.log.info("Initializing WebDriver")

        # Fetch the browser type from configuration
        browser = EspoConfigHolder.get_instance().browser  # Fixed this line

        options = DriverOptions()
        options.set_browser(browser)
        # Set capabilities and options based on the browser type
        driver_factory = self.playwright_driver_factory.create_concrete(options=options, test_report_logger=self.logs)
        page = browser.pages[0]  # Get the first page
        page.goto("https://example.com")  # Navigate to a website
        print(f"Page title: {page.title()}")
        # Create web driver using SeleniumDriverFactory
        self.web_driver = self.playwright_driver_factory.create_concrete(options).get_web_driver()
        if not self.web_driver:
            self.log_result(False, error_log="Failed to create WebDriver instance.")
            # self.log.error("Failed to create WebDriver instance.")
            raise RuntimeError("Failed to create WebDriver instance.")
        self.log_result(True, info_log="WebDriver initialized successfully")
        # self.log.info("WebDriver initialized successfully")

        # Initialize SeleniumAbstractDriver
        self.log_result(True, info_log="Initializing SeleniumAbstractDriver")
        # self.log.info("Initializing SeleniumAbstractDriver")
        self.selenium_abstract_driver = SeleniumAbstractDriver(self.web_driver)
        self.log_result(True, info_log="SeleniumAbstractDriver initialized successfully")
        # self.log.info("SeleniumAbstractDriver initialized successfully")

        # Navigate to the application URL
        self.selenium_abstract_driver.go(self.APP_URL)
        return self.selenium_abstract_driver

    def after_method(self):
        self.log_result(True, info_log="Quitting SeleniumAbstractDriver and WebDriver")
        # self.log.info("Quitting SeleniumAbstractDriver and WebDriver")
        if self.selenium_abstract_driver:
            self.selenium_abstract_driver.quit()
            self.selenium_abstract_driver = None
            self.log_result(True, info_log="SeleniumAbstractDriver quit successfully")
            # self.log.info("SeleniumAbstractDriver quit successfully")
        if self.web_driver:
            self.web_driver.quit()
            self.web_driver = None
            self.log_result(True, info_log="WebDriver quit successfully")
            # self.log.info("WebDriver quit successfully")
