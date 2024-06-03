from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumAbstractDriverFactory import SeleniumAbstractDriverFactory
from Client.client_selenium.SeleniumDriverProvider import SeleniumDriverProvider
from Core.driver.api.DriverOptions import DriverOptions
from Core.reporting.api.TestReportLogger import TestReportLogger
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
import inject
import atexit
import threading
from Project_Selenium.Config.EspoConfigHolder import EspoConfigHolder


class ThreadLocalScope:
    def __init__(self):
        self.local = threading.local()

    def enter(self):
        print("Entering thread local scope")

    def exit(self):
        print("Exiting thread local scope")


class EspoPOMTestBase:
    def __init__(self):
        self.thread_local_scope = inject.instance(ThreadLocalScope)
        self.selenium_abstract_driver_provider = inject.instance(SeleniumDriverProvider)
        self.test_report_logger = inject.instance(TestReportLogger)
        self.config = EspoConfigHolder.get_instance()
        self.INITIALIZE_GRID = self.config.initialize_selenium_grid
        self.APP_URL = self.config.application_url

    # Method has to be created later
    # def start_recorder(self):
    #     VideoRecordingUtil.start_recorder(self.INITIALIZE_GRID)

    def before_method(self):
        self.thread_local_scope.enter()
        self.selenium_abstract_driver_provider.get().go(self.APP_URL)

    def after_method(self):
        try:
            self.selenium_abstract_driver_provider.get().clean_up()
        finally:
            self.thread_local_scope.exit()

    # Method has to be created later
    # def stop_recorder(self):
    #     VideoRecordingUtil.stop_recorder(self.INITIALIZE_GRID)


class EspoPomTestBaseModule:
    def __init__(self):
        self.config = EspoConfigHolder.get_instance()
        self.BROWSER = self.config.initiate_browser
        self.APP_NAME = self.config.application_name
        self.GRID_URL = self.config.grid_url

    def configure(self, binder):
        binder.bind(SeleniumAbstractDriverFactory, to=SeleniumDriverProvider).in_singleton_scope()
        binder.bind(SeleniumAbstractDriver, to_provider=SeleniumDriverProvider).in_thread_local_scope()

    def driver_options_provider(self):
        return self.initialize_driver_options()

    def initialize_driver_options(self):
        options = DriverOptions()
        options.application_name = self.APP_NAME
        options.browser = self.BROWSER
        options.driver_name = "selenium_webdriver"
        capabilities = DesiredCapabilities.CHROME
        options.capabilities = capabilities
        if self.config.initialize_selenium_grid:
            options.grid_url = self.GRID_URL
        return options


def configure(binder):
    binder.bind(ThreadLocalScope, to=ThreadLocalScope)
    binder.bind(TestReportLogger, to=TestReportLogger)
    binder.bind(SeleniumDriverProvider, to_provider=SeleniumDriverProvider)


inject.configure(configure)

test_base = EspoPOMTestBase()

# Recorder work to be done later
# atexit.register(test_base.stop_recorder)
