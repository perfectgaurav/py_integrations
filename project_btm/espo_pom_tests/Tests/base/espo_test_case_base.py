from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.driver.api.DriverOptions import DriverOptions
from Core.utilities.AutomationFrameworkException import AutomationFrameworkException
from Core.video_recording import ScreenRecorder
from Core.webdriver.Browser import Browser
from Runner.TestCaseBase import TestCaseBase
from Core.utilities.validate import BaseValidator

from project_btm.espo_keywords.DefaultApp.default_app import DefaultApp
from project_btm.espo_pom_tests.Config.EspoConfigHolder import EspoConfigHolder


# Base class for Page Object Model (POM) tests in the Espo project
class EspoPOMTestBase(TestCaseBase, BaseValidator):
    def __init__(self):
        self.web_driver = None
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.selenium_abstract_driver = None
        self.APP_URL = EspoConfigHolder.get_instance().application_url
        # Create Object for Recording
        self.recorder = ScreenRecorder(EspoConfigHolder.get_instance().video_output_file)

    # Method to set up before each test method
    def before_method(self):
        self.log_result(True, info_log="Initializing WebDriver")
        # Fetch configuration values
        esp_config = EspoConfigHolder.get_instance()
        browser_type = esp_config.initiate_browser
        # Start Recording
        self.recorder.start_recording()
        # Initialize DriverOptions
        options = self.initialize_driver_options(browser_type)

        # Create WebDriver instance
        self.web_driver = self.create_web_driver(options)
        if not self.web_driver:
            self.logger.error(False, error_log="Failed to create WebDriver instance.")
            raise RuntimeError("Failed to create WebDriver instance.")

        self.log_result(True, info_log="WebDriver initialized successfully")

        # Initialize SeleniumAbstractDriver
        self.initialize_selenium_abstract_driver()

        # Navigate to the application URL
        self.selenium_abstract_driver.go(self.APP_URL)
        self.app = DefaultApp(self.selenium_abstract_driver)
        return self.app

    # Method to clean up after each test method
    def after_method(self):
        self.log_result(True, info_log="Quitting SeleniumAbstractDriver and WebDriver")
        if self.selenium_abstract_driver:
            self.selenium_abstract_driver.quit()
            self.selenium_abstract_driver = None
            self.log_result(True, info_log="SeleniumAbstractDriver quit successfully")
        if self.web_driver:
            self.web_driver.quit()
            self.web_driver = None
            self.log_result(True, info_log="WebDriver quit successfully")
        # End Recording
        self.recorder.stop_recording()

    # Method to initialize driver options based on browser type
    def initialize_driver_options(self, browser_type):
        options = DriverOptions()
        try:
            options.set_browser(Browser[browser_type.upper()])
        except KeyError:
            raise AutomationFrameworkException(f"Unsupported browser type: {browser_type}")
        options.set_driver_name("SELENIUM_WEBDRIVER")
        self.set_browser_capabilities(options)
        return options

    # Method to set browser capabilities
    def set_browser_capabilities(self, options):
        browser_options = {
            Browser.CHROME: self.selenium_driver_factory.create_chrome_options,
            Browser.FIREFOX: self.selenium_driver_factory.create_firefox_options,
            Browser.EDGE: self.selenium_driver_factory.create_edge_options,
            Browser.INTERNET_EXPLORER: self.selenium_driver_factory.create_ie_options,
        }

        browser_str = options.get_browser()  # Get the enum name as string

        selected_options = browser_options.get(Browser[browser_str.upper()])
        if selected_options:
            options.set_capabilities(selected_options().to_capabilities())
        else:
            raise AutomationFrameworkException(f"Unsupported browser type: {browser_str}")

    # Method to create a WebDriver instance
    def create_web_driver(self, options):
        return self.selenium_driver_factory.create_concrete(options).get_web_driver()

    # Method to initialize SeleniumAbstractDriver
    def initialize_selenium_abstract_driver(self):
        self.log_result(True, info_log="Initializing SeleniumAbstractDriver")
        self.selenium_abstract_driver = SeleniumAbstractDriver(self.web_driver)
        self.log_result(True, info_log="SeleniumAbstractDriver initialized successfully")
