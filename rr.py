import time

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

    def r(self):
        self.log_result(True, info_log="Initializing WebDriver")
        # self.log.info("Initializing WebDriver")

        # Fetch the browser type from configuration
        browser = EspoConfigHolder.get_instance().browser  # Fixed this line
        headless=False
        options = DriverOptions()
        options.headless=False
        options.args=["--no-sandbox", "--disable-gpu"]
        options.set_browser(browser)
        # Set capabilities and options based on the browser type
        driver_factory = self.playwright_driver_factory.create_concrete(options=options)
        driver_factory.goto("https://example.com")  # Navigate to a website
        print(f"Page title: {driver_factory.title()}")
        time.sleep(400)
EspoPOMTestBase().r()