import pytest
import allure
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Win.win_tests.Tests.base.WinAppTestBase import WinAppTestBase
from Project_Win.win_data.TestDataProvider import TestDataProvider


@pytest.fixture(autouse=True)
def setup_teardown():
    base = WinAppTestBase()
    base.before_method()
    yield base
    base.after_method()


AllureReport = AllureReporter()


@pytest.fixture(autouse=True)
def orders_page(setup_teardown):
    return setup_teardown.orders_page


@pytest.fixture(autouse=True)
def delete_page(setup_teardown):
    return setup_teardown.delete_page


class TestOrder:

    @allure.severity(allure.severity_level.CRITICAL)
    @AllureReport.allure_step_logger('Creating a new order')
    @allure.description("This test method creates a new order.")
    @allure.title("Create Order Test")
    @pytest.mark.parametrize("name, quantity,new_name", TestDataProvider().credentials('CreateOrder'))
    def test_create_order(self, orders_page, delete_page, name, quantity,new_name):
        orders_page.create_order(name, quantity)
        orders_page.edit_order(new_name)
        delete_page.delete_orders()
