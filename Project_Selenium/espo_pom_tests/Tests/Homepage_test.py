import pytest
from Core.utilities.validate import assert_equals

from Project_Selenium.espo_pageobjects.HomePage import HomePage
from Project_Selenium.espo_pageobjects.LoginPage import LoginPage
from Project_Selenium.espo_pom_tests.EspoPOMTestBase import EspoPOMTestBase
from Reporter.allure_reporter.allure_report import AllureReporter


class HomepageTest(EspoPOMTestBase):

    def __init__(self):
        super().__init__()
        self.home_page = HomePage(self.before_method())
        self.login_page = LoginPage(self.before_method())

    @AllureReporter.allure_step_logger("Login to Espo")
    def login_to_espo(self, username, password):
        self.login_page.login_to_espo(username, password)

    def calender(self):
        self.home_page.add_calender()

    def teardown(self):
        self.after_method()


@pytest.fixture
def home_page_test(request):
    homepage_test_instance = HomepageTest(request)
    yield homepage_test_instance
    homepage_test_instance.teardown()


def test_calender(home_page_test):
    home_page_test.login_to_espo("admin", "95128846")
    home_page_test.calender()
