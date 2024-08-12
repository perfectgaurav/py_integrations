import pytest
import allure
from Core.annotation.ReportingMetaData import reporting_meta_data
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter

from project_btm.espo_data.JsonTestProvider import JsonTestProvider
from project_btm.espo_pom_tests.Config.EspoConfigHolder import EspoConfigHolder
from project_btm.espo_pom_tests.Tests.base.espo_test_case_base import EspoPOMTestBase


@pytest.fixture(autouse=True)
def setup_teardown():
    base = EspoPOMTestBase()
    base.before_method()
    yield base
    base.after_method()


AllureReport = AllureReporter()


class TestEdit:
    @reporting_meta_data(issue_id="KAN-T4")
    @AllureReport.allure_step_logger('Modifying the details of the provided account')
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description(
        "This test method is modifying the account details with the user provided parameters.")
    @allure.title("Edit Account Test")
    @pytest.mark.parametrize("username,password,account,address,phone,website",
                             JsonTestProvider().credentials('updateDetailsOnOverview'))
    def test_edit_account(self, setup_teardown, username, password, account, address, phone, website):
        app = setup_teardown.app
        assert_equals(
            app.web_ui().login_ui().login_to_espo(username, password).search_account_name(account).edit_account(address,
                                                                                                                phone,
                                                                                                                website),
            EspoConfigHolder.get_instance().edit_test)
