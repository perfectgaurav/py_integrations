import pytest
import allure
from Core.annotation.ReportingMetaData import reporting_meta_data
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter

from project_btm.espo_data.JsonTestProvider import JsonTestProvider
from project_btm.espo_data.TestDataProvider import TestDataProvider
from project_btm.espo_pom_tests.Tests.base.espo_test_case_base import EspoPOMTestBase


@pytest.fixture(autouse=True)
def setup_teardown():
    base = EspoPOMTestBase()
    base.before_method()
    yield base
    base.after_method()


AllureReport = AllureReporter()


class TestLogin:

    @reporting_meta_data(issue_id="KAN-T1")  # to update xray step in existing issue or to pass issue id for zephyr #
    @allure.severity(allure.severity_level.CRITICAL)
    @AllureReport.allure_step_logger('Logging in with valid credentials')
    @allure.description("This test method is providing valid credentials for successful login.")
    @allure.title("Valid Login Test")
    @pytest.mark.parametrize("username,password,pagetitle", TestDataProvider().credentials('verifyLogin'))
    def test_login(self, setup_teardown, username, password, pagetitle):
        app = setup_teardown.app
        assert_equals(app.web_ui().login_ui().login_to_espo(username=username, password=password).page_title(),
                      pagetitle)

    @reporting_meta_data(issue_id="KAN-T2")  # tto update xray step in existing issue or to pass issue id for zephyr #
    @allure.severity(allure.severity_level.NORMAL)
    @AllureReport.allure_step_logger('Logging in with invalid credentials')
    @allure.description("This test method is providing invalid credentials for unsuccessful login.")
    @allure.title("Invalid Login Test")
    @pytest.mark.parametrize("username,password", JsonTestProvider().credentials('invalidCredentials'))
    def test_invalid_login(self, setup_teardown, username, password):
        app = setup_teardown.app
        assert_equals(app.web_ui().login_ui().login_to_espo(username, password).is_login_button_displayed, False)
