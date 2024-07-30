from Client.client_appium.AbstractAppiumDriver import AbstractAppiumDriver
from Client.client_appium.AppiumDriverFactory import AppiumDriverFactory
from Core.driver.api.DriverOptions import DriverOptions
from Core.utilities.validate import BaseValidator
from selenium.webdriver.common.by import By
from Project_Mobile.project_wikipedia_test.config.wiki_config_holder import WikiConfigHolder


class WikiTestBase(BaseValidator):
    def __init__(self):
        super().__init__()  # Initialize the parent class BaseValidator
        self.appium_web_driver = None  # Placeholder for the Appium WebDriver instance
        self.appium_driver_factory = AppiumDriverFactory()  # Factory for creating Appium driver instances
        self.appium_abstract_driver = None  # Placeholder for the abstract Appium driver
        self.options = DriverOptions()  # Options object for configuring the Appium driver

    def before_method(self):
        # Method to be called before each test method
        self.log_result(True, info_log="Initializing Appium WebDriver")

        # Retrieve configuration settings from the WikiConfigHolder singleton instance
        config = WikiConfigHolder.get_instance()

        self.options.application_type = config.application_type

        # Set Appium driver options based on the configuration for Appium
        # self.options.platform_version = config.platform_version
        # self.options.device_name = config.device_name
        # self.options.apk_path = config.app
        # self.options.automation_name = config.automation_name
        # self.options.platform_name = config.platform_name
        # self.options.app_activity = config.app_activity
        # self.options.app_package = config.app_package
        # self.options.no_reset_app = config.no_reset

        # Set BrowserStack options for IOS
        self.options.browser_stack_user = config.user_name
        self.options.browser_stack_key = config.access_key
        self.options.browser_stack_project_name = config.project_name
        self.options.browser_stack_build_version = config.build_name
        self.options.browser_stack_session_name = config.session_name
        self.options.browser_stack_device = config.device_name
        self.options.browser_stack_os_version = config.os_version
        self.options.browser = config.browser_name

        # Create the Appium WebDriver instance using the configured options
        self.appium_web_driver = self.appium_driver_factory.create_concrete(self.options)

        # Navigate to the Wikipedia application URL
        self.appium_web_driver.get(config.application_url)

        # Initialize the abstract Appium driver with the WebDriver instance
        self.appium_abstract_driver = AbstractAppiumDriver(self.appium_web_driver)

    def after_method(self):
        # Method to be called after each test method
        self.log_result(True, info_log="Quitting AppiumWebDriver")

        # Clean up the resources used by the abstract Appium driver
        self.appium_abstract_driver.clean_up()
