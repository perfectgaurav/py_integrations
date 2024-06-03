from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumAbstractDriverFactory import SeleniumAbstractDriverFactory
from Client.client_selenium.SeleniumDriverProvider import SeleniumDriverProvider
from Core.driver.api.DriverOptions import DriverOptions
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
from selenium.webdriver.remote.remote_connection import RemoteConnection
import inject
import atexit

from Project_Selenium.Config.EspoConfigHolder import EspoConfigHolder


class ThreadLocalScope:
    def enter(self):
        pass

    def exit(self):
        pass


class EspoPOMTestBase:
    def __init__(self):
        self.thread_local_scope = inject.instance(ThreadLocalScope)
        self.selenium_abstract_driver_provider = inject.instance(SeleniumDriverProvider)
        self.test_report_logger = inject.instance(TestReportLogger)
        self.INITIALIZE_GRID = EspoConfigHolder.get_instance().initialize_selenium_grid()
        self.APP_URL = EspoConfigHolder.get_instance().applicationURL()

    def start_recorder(self):
        VideoRecordingUtil.start_recorder(self.INITIALIZE_GRID)

    def before_method(self):
        self.thread_local_scope.enter()
        self.selenium_abstract_driver_provider.get().go(self.APP_URL)

    def after_method(self):
        try:
            self.selenium_abstract_driver_provider.get().clean_up()
        finally:
            self.thread_local_scope.exit()

    def stop_recorder(self):
        VideoRecordingUtil.stop_recorder(self.INITIALIZE_GRID)

class EspoPomTestBaseModule:
    def __init__(self):
        self.BROWSER = EspoConfigHolder.get_instance().initiateBrowser()
        self.APP_NAME = EspoConfigHolder.get_instance().applicationName()
        self.GRID_URL = EspoConfigHolder.get_instance().gridUrl()

    def configure(self, binder):
        binder.bind(SeleniumAbstractDriverFactory, to=SeleniumDriverProvider).in_singleton_scope()
        binder.bind(SeleniumAbstractDriver, to_provider=SeleniumDriverProvider).in_thread_local_scope()

    # def get_report_manager_implementation_class(self):
    #     return ExtentReportManagerImpl

    def driver_options_provider(self):
        return self.initialize_driver_options()

    def initialize_driver_options(self):
        options = DriverOptions()
        options.application_name = self.APP_NAME
        options.browser = self.BROWSER
        options.driver_name = "selenium_webdriver"
        capabilities = DesiredCapabilities.CHROME
        options.capabilities = capabilities
        if EspoConfigHolder.get_instance().initialize_selenium_grid():
            options.grid_url = self.GRID_URL
        return options

def configure(binder):
    binder.bind(ThreadLocalScope, to=ThreadLocalScope)
    binder.bind(TestReportLogger, to=TestReportLogger)
    binder.bind(SeleniumDriverProvider, to_provider=SeleniumDriverProvider)

inject.configure(configure)

test_base = EspoPOMTestBase()
atexit.register(test_base.stop_recorder)
