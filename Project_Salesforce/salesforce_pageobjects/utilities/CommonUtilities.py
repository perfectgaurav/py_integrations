import time

from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Core.utilities.Waiter import Waiter


class CommonUtilities:
    def __init__(self, selenium_abstract_driver):
        self.selenium_abstract_driver = selenium_abstract_driver

    def enter_text_into_field(self, PAGE_NAME, elementName, value):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(PAGE_NAME, elementName))
        self.selenium_abstract_driver.element_by_name(PAGE_NAME, elementName).set_text(value)

    def perform_click(self, page_name, element_name, click_through_js=False):
        if click_through_js:
            self.selenium_abstract_driver.element_by_name(page_name, element_name).evaluate_script(
                "arguments[0].click();")
        else:
            self.selenium_abstract_driver.element(page_name, element_name).click()
        time.sleep(2)

    def get_element_text(self, page_name, element_name):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(page_name, element_name))
        return self.selenium_abstract_driver.element_by_name(page_name, element_name).get_text()
