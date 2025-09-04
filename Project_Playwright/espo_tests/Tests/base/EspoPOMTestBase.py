from Client.client_playwright.PlaywrightDriverFactory import PlaywrightDriverFactory
from Core.driver.api.DriverOptions import DriverOptions
from Core.utilities.AutomationFrameworkException import AutomationFrameworkException
from Core.utilities.logger_helper import setup_logging
# from Core.video_recording import ScreenRecorder
from Core.webdriver.Browser import Browser
from Runner.TestCaseBase import TestCaseBase
from Project_Playwright.espo_tests.Config.EspoConfigHolder import EspoConfigHolder


class EspoPOMTestBase(TestCaseBase):
    def __init__(self):
        self.logs = setup_logging()
        self.web_driver = None
        self.playwright_driver_factory = PlaywrightDriverFactory()
        self.playwright_abstract_driver = None
        self.APP_URL = EspoConfigHolder.get_instance().application_url
        # Create Object for Recording
        # self.recorder = ScreenRecorder(EspoConfigHolder.get_instance().video_output_file)

    def before_method(self):
        self.logs.info("Initializing Playwright WebDriver")
        esp_config = EspoConfigHolder.get_instance()
        browser_type = esp_config.initiate_browser

        # Start Recording
        # self.recorder.start_recording()

        # Initialize DriverOptions
        options = self.initialize_driver_options(browser_type)

        # Create Playwright WebDriver instance
        self.web_driver = self.create_web_driver(options)
        if not self.web_driver:
            self.logs.error("Failed to create Playwright WebDriver instance.")
            raise RuntimeError("Failed to create Playwright WebDriver instance.")

        self.logs.info("Playwright WebDriver initialized successfully")

        # Initialize PlaywrightAbstractDriver
        self.initialize_playwright_abstract_driver()

        # Navigate to the application URL
        self.playwright_abstract_driver.go(self.APP_URL)
        return self.playwright_abstract_driver

    def after_method(self):
        self.logs.info("Quitting PlaywrightAbstractDriver and WebDriver")

        if self.playwright_abstract_driver:
            try:
                self.playwright_driver_factory.quit()

                self.logs.info("Playwright WebDriver quit successfully")
            except Exception as e:
                self.logs.error(f"Error while quitting Playwright WebDriver: {e}")
            finally:
                self.web_driver = None
                self.playwright_abstract_driver = None

        # End Recording
        # self.recorder.stop_recording()

    def initialize_driver_options(self, browser_type):
        options = DriverOptions()
        browser_str = browser_type.upper()
        try:
            options.set_browser(Browser[browser_str])
        except KeyError:
            raise AutomationFrameworkException(f"Unsupported browser type: {browser_type}")
        options.set_driver_name("PLAYWRIGHT_DRIVER")
        self.set_browser_capabilities(options)
        return options

    def set_browser_capabilities(self, options):
        # Playwright uses minimal capabilities; mostly headless or args
        supported_browsers = ["CHROME", "FIREFOX"]
        if str(options.get_browser()).upper() not in supported_browsers:
            raise AutomationFrameworkException(f"Unsupported browser type: {options.get_browser()}")

    def create_web_driver(self, options):
        # Factory creates PlaywrightAbstractDriver (PlaywrightWebDriver) wrapping the page
        driver = self.playwright_driver_factory.create_concrete(options)
        return driver

    def initialize_playwright_abstract_driver(self):
        self.logs.info("Initializing PlaywrightAbstractDriver")
        # The factory already returns PlaywrightAbstractDriver (PlaywrightWebDriver)
        self.playwright_abstract_driver = self.web_driver
        self.logs.info("PlaywrightAbstractDriver initialized successfully")
