import pytest
import allure
from Core.utilities.AssertUtil import *
from Reporter.allure_reporter.allure_report import AllureReporter
from selenium.webdriver.common.by import By

from Project_Selenium.espo_data.JsonTestProvider import JsonTestProvider
from Project_Selenium.espo_data.TestDataProvider import TestDataProvider
from Project_Selenium.espo_pageobjects.PushGamingPage import GamePage
from Project_Selenium.espo_pom_tests.Tests.base.EspoPOMTestBase import EspoPOMTestBase

@pytest.fixture(autouse=True)
def setup_teardown():
    base = EspoPOMTestBase()
    base.before_method()
    yield base
    base.after_method()

AllureReport = AllureReporter()

@pytest.fixture(autouse=True)
def game_page(setup_teardown):
    return GamePage(setup_teardown.selenium_abstract_driver)

class TestGamePage:
    import pytest

    @pytest.fixture
    def interaction_steps(self):
        return [
            {"type": "image", "value": "C:\\Workspace\\PythonImageCompare\\Images\\No.png"},
            {"type": "image", "value": "C:\\Workspace\\PythonImageCompare\\Images\\Step1.png"},
            {"type": "image", "value": "C:\\Workspace\\PythonImageCompare\\Images\\Step2.png"},
            {"type": "locator", "value": (By.XPATH, '(//*[@class="pg-confirmation-button pg-buy-option-button"])[1]')},
            {"type": "image", "value": "C:\\Workspace\\PythonImageCompare\\Images\\Step4.png"},
            {"type": "image", "value": "C:\\Workspace\\PythonImageCompare\\Cat3.png"},
            {"type": "image", "value": "C:\\Workspace\\PythonImageCompare\\Cat3.png"},
            {"type": "image", "value": "C:\\Workspace\\PythonImageCompare\\Images\\Continue.png"}
        ]

    # @allure.severity(allure.severity_level.CRITICAL)
    # @AllureReport.allure_step_logger('Performing game interactions')
    # @allure.description("This test method executes game interactions based on provided steps.")
    # @allure.title("Game Interaction Test")
    # @pytest.mark.parametrize("interaction_steps", JsonTestProvider().game_interactions('validInteractions'))
    def test_game_interactions(self, game_page, interaction_steps):
        game_page.perform_game_interactions(interaction_steps)
        # assert_true(game_page.is_logged_in)

    @allure.severity(allure.severity_level.NORMAL)
    @AllureReport.allure_step_logger('Executing game flow until menu appears')
    @allure.description("This test method runs the game flow until the menu is displayed.")
    @allure.title("Game Flow Test")
    def test_game_flow_until_menu(self, game_page):
        game_page.perform_flow_until_menu_appears()
        # assert_true(game_page.selenium_abstract_driver.check_locator_visibility(("XPATH", "//*[@class='pg-button pg-selected pg-button-menu']")))
