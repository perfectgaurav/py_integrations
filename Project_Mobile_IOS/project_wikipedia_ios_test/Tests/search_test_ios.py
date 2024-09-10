import pytest
import allure
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter
from Project_Mobile_IOS.project_wikipedia_ios_data.test_data_provider import TestDataProvider
from Project_Mobile_IOS.project_wikipedia_ios_page_objects.search_page_ios import SearchPageIOS
from Project_Mobile_IOS.project_wikipedia_ios_test.Tests.base.wiki_test_base import WikiTestBase


@pytest.fixture(autouse=True)
def setup_teardown():
    base = WikiTestBase()
    base.before_method()
    yield base
    base.after_method()


AllureReport = AllureReporter()


@pytest.fixture(autouse=True)
def search_page_ios(setup_teardown):
    search_page_ios = SearchPageIOS(setup_teardown.appium_abstract_driver)
    return search_page_ios


class TestSearch:
    @allure.severity(allure.severity_level.CRITICAL)
    @AllureReport.allure_step_logger('Search in Input Value on IOS')
    @allure.description(
        "This test method is search data on wikipedia web application on ios safari using Browser Stack.")
    @allure.title("Valid Search Test in IOS")
    @pytest.mark.parametrize("input_search", TestDataProvider().credentials('verifySearch'))
    def test_search_ios(self, search_page_ios, input_search):
        result = search_page_ios.search_text(input_search)
        assert_equals(result, str(input_search[0]))

    @allure.severity(allure.severity_level.CRITICAL)
    @AllureReport.allure_step_logger('Search on Wiktionary in Input Value on IOS')
    @allure.description(
        "This test method is search Wiktionary data on wikipedia web application on ios safari using Browser Stack.")
    @allure.title("Valid Search Wiktionary Test in IOS")
    @pytest.mark.parametrize("input_search", TestDataProvider().credentials('verifySearch'))
    def test__wiktionary_search_ios(self, search_page_ios, input_search):
        result = search_page_ios.search_wiktionary_text(input_search)
        assert_equals(result, str(input_search[0]))
