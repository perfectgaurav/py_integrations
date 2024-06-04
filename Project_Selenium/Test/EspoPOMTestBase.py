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
        # self.INITIALIZE_GRID = self.config.initialize_selenium_grid()
        self.APP_URL = "http://10.127.129.52/espocrm/"

    def before_method(self):
        self.thread_local_scope.enter()
        self.selenium_abstract_driver_provider().go(self.APP_URL)

    def after_method(self):
        try:
            self.selenium_abstract_driver_provider().clean_up()
        finally:
            self.thread_local_scope.exit()


class EspoPomTestBaseModule:
    def __init__(self):
        self.config = EspoConfigHolder.get_instance()
        self.BROWSER = "CHROME"
        self.APP_NAME = "ESPOCRM"
        self.GRID_URL = "http://localhost:4444/wd/hub"

    def configure(self, binder):
        binder.bind(SeleniumAbstractDriverFactory, SeleniumDriverProvider)
        binder.bind(SeleniumAbstractDriver, provider=SeleniumDriverProvider)

    def driver_options_provider(self):
        return self.initialize_driver_options()

    def initialize_driver_options(self):
        options = DriverOptions()
        options.application_name = self.APP_NAME
        options.browser = self.BROWSER
        options.driver_name = "selenium_webdriver"
        capabilities = DesiredCapabilities.CHROME
        options.capabilities = capabilities
        # if self.config.initialize_selenium_grid():
        #     options.grid_url = self.GRID_URL
        return options


def configure(binder):
    binder.bind(ThreadLocalScope, ThreadLocalScope)
    binder.bind(TestReportLogger, TestReportLogger)
    binder.bind(SeleniumDriverProvider, SeleniumDriverProvider)


inject.configure(configure)
test_base = EspoPOMTestBase()
# Recorder work to be done later
# atexit.register(test_base.stop_recorder)
