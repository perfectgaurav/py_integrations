import pytest
from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.driver.api.DriverOptions import DriverOptions
from Core.utilities.logger_helper import setup_logging

from Project_Selenium.espo_pom_tests.Config.EspoConfigHolder import EspoConfigHolder


class EspoPOMTestBase:
    logger = None

    def __init__(self):
        self.web_driver = None
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.selenium_abstract_driver = None
        self.APP_URL = EspoConfigHolder.get_instance().application_url
        if EspoPOMTestBase.logger is None:
            EspoPOMTestBase.logger = setup_logging()  # Initialize logger if not already done

    def before_method(self):
        self.logger.info("Initializing WebDriver")

        # Fetch the browser type from configuration
        browser_type = EspoConfigHolder.get_instance().initiate_browser  # Fixed this line

        options = DriverOptions()
        options.set_browser(browser_type)

        # Set capabilities and options based on the browser type
        if browser_type.upper() == "CHROME":
            chrome_options = self.selenium_driver_factory.create_chrome_options()
            options.set_capabilities(chrome_options.to_capabilities())
        elif browser_type.upper() == "FIREFOX":
            firefox_options = self.selenium_driver_factory.create_firefox_options()
            options.set_capabilities(firefox_options.to_capabilities())
        elif browser_type.upper() == "EDGE":
            edge_options = self.selenium_driver_factory.create_edge_options()
            options.set_capabilities(edge_options.to_capabilities())
        elif browser_type.upper() == "INTERNET_EXPLORER":
            ie_options = self.selenium_driver_factory.create_ie_options()
            options.set_capabilities(ie_options.to_capabilities())
        else:
            raise ValueError(f"Unsupported browser type: {browser_type}")

        # Create web driver using SeleniumDriverFactory
        self.web_driver = self.selenium_driver_factory.create_concrete(options).get_web_driver()
        if not self.web_driver:
            self.logger.error("Failed to create WebDriver instance.")
            raise RuntimeError("Failed to create WebDriver instance.")
        self.logger.info("WebDriver initialized successfully")

        # Initialize SeleniumAbstractDriver
        self.logger.info("Initializing SeleniumAbstractDriver")
        self.selenium_abstract_driver = SeleniumAbstractDriver(self.web_driver)
        self.logger.info("SeleniumAbstractDriver initialized successfully")

        # Navigate to the application URL
        self.selenium_abstract_driver.go(self.APP_URL)
        return self.selenium_abstract_driver

    def after_method(self):
        self.logger.info("Quitting SeleniumAbstractDriver and WebDriver")
        if self.selenium_abstract_driver:
            self.selenium_abstract_driver.quit()
            self.selenium_abstract_driver = None
            self.logger.info("SeleniumAbstractDriver quit successfully")
        if self.web_driver:
            self.web_driver.quit()
            self.web_driver = None
            self.logger.info("WebDriver quit successfully")
