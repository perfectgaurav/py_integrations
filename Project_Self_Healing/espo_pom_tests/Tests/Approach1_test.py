import pytest
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Self_Healing.espo_pom_tests.Tests.base.SelfHealingTestBase import SelfHealingTestBase
from Project_Self_Healing.page_objects.home_page import HomePage


@pytest.fixture(autouse=True)
def setup_teardown():
    base = SelfHealingTestBase()
    base.before_method()
    yield base
    base.after_method()


AllureReport = AllureReporter()


@pytest.fixture(autouse=True)
def home_page(setup_teardown):
    home_page = HomePage(setup_teardown.selenium_abstract_driver)
    return home_page


class TestApproach1:


    def test_approach1(self, home_page):
        home_page.open("http://10.127.129.52/SelfHealingPlayground/login_wrong_locators.php")
        home_page.login("automationpractice", "automationpractice")



