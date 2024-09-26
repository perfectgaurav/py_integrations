from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Core.utilities.Waiter import Waiter


class CommonUtilities:
    def __init__(self, selenium_abstract_driver):
        self.selenium_abstract_driver = selenium_abstract_driver

    def enter_text_into_field(self, PAGE_NAME, value):
        self.selenium_abstract_driver.element_by_name(PAGE_NAME, "UserNameTextBox").set_text(value)

    def perform_click(self, page_name, element_name, click_through_js=False):
        if click_through_js:
            self.selenium_abstract_driver.element_by_name(page_name, element_name).evaluate_script(
                "arguments[0].click();")
        else:
            self.selenium_abstract_driver.element(page_name, element_name).click()

    # def select_value_from_dropdown(self, page_name, element_name, drop_down_page_name, element_drop_down,
    #                                dropdown_value):
    #     self.client.element(page_name, element_name).click()
    #     WebDriverWait(self.client.get_webdriver(), 10).until(
    #         EC.element_to_be_clickable(
    #             self.client.get_web_locator(drop_down_page_name, element_drop_down, dropdown_value).get_by()
    #         )
    #     )
    #     self.client.element(drop_down_page_name, element_drop_down, dropdown_value).click()

    # def select_value_from_combobox(self, page_name, element_name, dropdown_value):
    #     self.client.element(page_name, element_name).send_keys(dropdown_value)
    #     actions = ActionChains(self.client.get_webdriver())
    #     actions.send_keys(Keys.DOWN).send_keys(Keys.DOWN).send_keys(Keys.ENTER).perform()
    #
    # def select_value_from_combo_dropdown(self, page_name, element_name, drop_down_page_name, dropdown_element,
    #                                      dropdown_value):
    #     self.client.element(page_name, element_name).send_keys(dropdown_value)
    #     self.wait_for_element_to_be_displayed(drop_down_page_name, dropdown_element, dropdown_value)
    #     WebDriverWait(self.client.get_webdriver(), 10).until(
    #         EC.element_to_be_clickable(
    #             self.client.get_web_locator(drop_down_page_name, dropdown_element, dropdown_value).get_by()
    #         )
    #     )
    #     self.client.element(drop_down_page_name, dropdown_element, dropdown_value).click()
    #
    # def wait_for_element_to_be_displayed(self, page_name, element_name, *element_value):
    #     if not element_value:
    #         WebDriverWait(self.client.get_webdriver(), 10).until(
    #             lambda driver: self.client.element(page_name, element_name).is_displayed()
    #         )
    #     else:
    #         WebDriverWait(self.client.get_webdriver(), 10).until(
    #             lambda driver: self.client.element(page_name, element_name, *element_value).is_displayed()
    #         )

    def get_element_text(self, page_name, element_name):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(page_name, element_name))
        return self.selenium_abstract_driver.element_by_name(page_name, element_name).get_text()
