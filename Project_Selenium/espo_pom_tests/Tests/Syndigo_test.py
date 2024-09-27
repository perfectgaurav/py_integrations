import pytest
import allure
from Core.annotation.ReportingMetaData import reporting_meta_data
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Selenium.espo_data.JsonTestProvider import JsonTestProvider
from Project_Selenium.espo_data.TestDataProvider import TestDataProvider
from Project_Selenium.espo_pageobjects.LoginPage import LoginPage
from Project_Selenium.espo_pom_tests.Tests.base.EspoPOMTestBase import EspoPOMTestBase


@pytest.fixture(autouse=True)
def setup_teardown():
    base = EspoPOMTestBase()
    base.before_method()
    yield base
    base.after_method()


AllureReport = AllureReporter()


@pytest.fixture(autouse=True)
def login_page(setup_teardown):
    login_page = LoginPage(setup_teardown.selenium_abstract_driver)
    return login_page


class TestLogin:

    @allure.severity(allure.severity_level.CRITICAL)
    @AllureReport.allure_step_logger('Validating weight business condition')
    @allure.description("This test method is providing validation for weight business condition.")
    @allure.title("BR: SKU Weight Comparison")
    @pytest.mark.parametrize("username,password,pagetitle", TestDataProvider().credentials('verifyLogin'))
    def test_weights(self, login_page, username, password, pagetitle):
        login_page.login_to_syndigo(username, password)
        login_page.expand_business_conditions()
        login_page.select_weight_failures()
        login_page.select_sku_failures()
        login_page.select_weight_attribute()
        error_message=login_page.select_error_message()
        assert_equals(error_message, "M3 Net Wt is > 5% different than BPCS Wt for SKUs with both values")


    @allure.severity(allure.severity_level.CRITICAL)
    @AllureReport.allure_step_logger('Logging in with valid credentials')
    @allure.description("This test method is providing validation for dimensions")
    @allure.title("BR: Dimension")
    @pytest.mark.parametrize("username,password,pagetitle", TestDataProvider().credentials('verifyLogin'))
    def test_dimensions(self, login_page, username, password, pagetitle):
        login_page.login_to_syndigo(username, password)
        login_page.open_search_thing_domain()
        login_page.select_sku()
        login_page.filter_sku()
        login_page.select_sku_failures()
        login_page.select_dimensions_dropdown()
        login_page.select_dimensions_attribute()
        login_page.edit_details()
        login_page.enter_height_value()
        login_page.measurement_dropdown()
        login_page.save_icon()
        login_page.read_valueIN()
        login_page.read_valueMM()