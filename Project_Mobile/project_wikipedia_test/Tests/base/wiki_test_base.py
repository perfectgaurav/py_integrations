import inspect

from Client.client_appium.AbstractAppiumDriver import AbstractAppiumDriver
from Client.client_appium.AppiumDriverFactory import AppiumDriverFactory
from Core.driver.api.DriverOptions import DriverOptions
from Core.utilities.file_reader import get_absolute
from Project_Mobile.project_wikipedia_test.config.wiki_config_holder import WikiConfigHolder


class WikiTestBase:
    def __init__(self):
        super().__init__()  # Initialize the parent class BaseValidator
        self.appium_web_driver = None  # Placeholder for the Appium WebDriver instance
        self.appium_driver_factory = AppiumDriverFactory()  # Factory for creating Appium driver instances
        self.appium_abstract_driver = None  # Placeholder for the abstract Appium driver
        self.options = DriverOptions()  # Options object for configuring the Appium driver

    # Method to be called before each test method
    def before_method(self):
        caller_frame = inspect.stack()[1]
        # Extract the file path from the frame
        caller_file_path = caller_frame[1]
        project_path = caller_file_path
        # Retrieve configuration settings from the WikiConfigHolder singleton instance
        config = WikiConfigHolder.get_instance()

        self.options.application_type = config.application_type

        # Set Appium driver options based on the configuration for Appium
        self.options.platform_version = config.platform_version
        self.options.device_name = config.device_name
        self.options.apk_path = get_absolute(config.app, project_path)
        self.options.automation_name = config.automation_name
        self.options.platform_name = config.platform_name
        self.options.app_activity = config.app_activity
        self.options.app_package = config.app_package
        self.options.no_reset_app = config.no_reset

        # Create the Appium WebDriver instance using the configured options
        self.appium_web_driver = self.appium_driver_factory.create_concrete(self.options)

        # Initialize the abstract Appium driver with the WebDriver instance
        self.appium_abstract_driver = AbstractAppiumDriver(self.appium_web_driver)

    def after_method(self):
        # Method to be called after each test method

        # Clean up the resources used by the abstract Appium driver
        self.appium_abstract_driver.clean_up()
