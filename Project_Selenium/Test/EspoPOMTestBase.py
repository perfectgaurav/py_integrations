from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.driver.api.DriverOptions import DriverOptions
from Runner.TestCaseBase import TestCaseBase
from Project_Selenium.Config.EspoConfigHolder import EspoConfigHolder
from Core.utilities.validate import BaseValidator


class EspoPOMTestBase(TestCaseBase, BaseValidator):
    def __init__(self, request):
        super().__init__(request)  # Ensure proper initialization of the base class
        # self.log = logging.getLogger(self.__class__.__name__)
        self.web_driver = None
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.selenium_abstract_driver = None
        self.APP_URL = EspoConfigHolder.get_instance().application_url

    def before_method(self):
        self.log_result(True, info_log="Initializing WebDriver")
        # self.log.info("Initializing WebDriver")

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
