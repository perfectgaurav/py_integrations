from Client.client_selenium.SeleniumAbstractDriver import SeleniumAbstractDriver
from Client.client_selenium.SeleniumAbstractDriverFactory import SeleniumAbstractDriverFactory
from Client.client_selenium.SeleniumAbstractDriverProvider import SeleniumAbstractDriverProvider
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Client.client_selenium.SeleniumDriverProvider import SeleniumDriverProvider
from Core.driver.api.DriverOptions import DriverOptions
from Core.reporting.api.TestReportLogger import TestReportLogger
from injector import ThreadLocalScope
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
import inject
import threading
from Project_Selenium.Config.EspoConfigHolder import EspoConfigHolder
from Runner.TestCaseBase import TestCaseBase


class EspoPOMTestBase(TestCaseBase):
    def __init__(self):
        # self.thread_local_scope = inject.instance(ThreadLocalScope)
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.selenium_abstract_driver=SeleniumAbstractDriver


        # Create an instance of ReportManager
        # self.report_manager = ReportManager()  # Initialize this as needed for your context

        # Pass the report_manager to TestReportLogger
        # self.test_report_logger = TestReportLogger(self.report_manager)

        self.APP_URL = "http://10.127.129.52/espocrm/"

    def before_method(self):
        # self.thread_local_scope.get(self, ThreadLocalScope)
        # Set up DriverOptions
        options = DriverOptions()
        options.set_browser("CHROME")  # Change this to the desired browser
        options.set_capabilities({"browserName": "chrome"})  # Set appropriate capabilities

        # Create WebDriver using SeleniumDriverFactory
        web_driver = self.selenium_driver_factory.create_concrete(options).get_web_driver()
        self.selenium_abstract_driver(web_driver).go("http://amazon.in")



    # def before_method(self):
    #     self.thread_local_scope.get(self,ThreadLocalScope)
    #     self.selenium_abstract_driver(self.web_driver).go("http://10.127.129.52/espocrm/")

    # def after_method(self):
    #     try:
    #         self.selenium_abstract_driver_provider().clean_up()
    #     finally:
    #         self.thread_local_scope.exit()

# class EspoPomTestBaseModule:
#     def __init__(self):
#         self.config = EspoConfigHolder.get_instance()
#         self.BROWSER = "CHROME"
#         self.APP_NAME = "ESPOCRM"
#         self.GRID_URL = "http://localhost:4444/wd/hub"
#
#     def configure(self, binder):
#         binder.bind(SeleniumAbstractDriverFactory, SeleniumDriverProvider)
#         binder.bind(SeleniumAbstractDriver, provider=SeleniumDriverProvider)
#
#     def driver_options_provider(self):
#         return self.initialize_driver_options()
#
#     def initialize_driver_options(self):
#         options = DriverOptions()
#         options.application_name = self.APP_NAME
#         options.browser = self.BROWSER
#         options.driver_name = "selenium_webdriver"
#         capabilities = DesiredCapabilities.CHROME
#         options.capabilities = capabilities
#         return options
#
#
# def configure(binder):
#     binder.bind(ThreadLocalScope,to=ThreadLocalScope)
#     binder.bind(TestReportLogger, to=TestReportLogger)
#     binder.bind(SeleniumDriverProvider,to_provider= SeleniumDriverProvider)
#
#
# inject.configure(configure)
# test_base = EspoPOMTestBase()
# Recorder work to be done later
# atexit.register(test_base.stop_recorder)
