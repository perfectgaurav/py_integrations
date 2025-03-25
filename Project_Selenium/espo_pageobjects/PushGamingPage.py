from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
import time
from Client.client_selenium.canvas_utils.CanvasUtil import ImageHelper
from selenium.webdriver.common.by import By


class GamePage:
    def __init__(self, selenium_abstract_driver):
        self.page_name = "GamePage"
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.image_helper = ImageHelper()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver
        self.is_logged_in = False

    def perform_game_interactions(self, interaction_steps):
        for step in interaction_steps:
            if step["type"] == "image":
                self.image_helper.wait_for_image(step["value"])
            elif step["type"] == "locator":
                self.selenium_abstract_driver.check_and_click_locator(*step["value"])
            time.sleep(3)

    def perform_flow_until_menu_appears(self):
        locator1 = (By.XPATH, "//span[contains(text(),'Free Spins')]")
        menu_button = (By.XPATH, "//*[@class='pg-button pg-selected pg-button-menu']")

        card_image = "C:\\Workspace\\PythonImageCompare\\Cat3.png"
        continue_image = "C:\\Workspace\\PythonImageCompare\\Images\\Continue.png"

        while True:
            self.selenium_abstract_driver.logs.info("Starting new loop iteration...")
            self.image_helper.wait_for_image(card_image)
            time.sleep(2)
            self.image_helper.wait_for_image(card_image)
            time.sleep(2)
            self.image_helper.wait_for_image(continue_image)
            time.sleep(2)

            self.selenium_abstract_driver.logs.info("Waiting for locator1 to become invisible...")
            while self.web_driver.find_elements(*locator1):
                self.selenium_abstract_driver.logs.info("locator1 is still visible, waiting...")
                time.sleep(0.8)
            self.selenium_abstract_driver.logs.info("locator1 is now invisible. Proceeding to next step...")
            time.sleep(4)

            if self.web_driver.find_elements(*menu_button):
                self.selenium_abstract_driver.logs.info("Menu button is visible. Restarting the process...")
                continue
            else:
                self.selenium_abstract_driver.logs.info("Menu button is not visible. Clicking Continue and exiting.")
                self.image_helper.wait_for_image(continue_image)
                self.selenium_abstract_driver.check_and_click_locator(*menu_button)
                break

        self.selenium_abstract_driver.logs.info("Process completed successfully!")
