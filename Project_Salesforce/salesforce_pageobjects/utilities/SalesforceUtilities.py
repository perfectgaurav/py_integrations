import time

from Core.utilities.Waiter import Waiter
from Project_Salesforce.salesforce_pageobjects.utilities.CommonUtilities import CommonUtilities


class SalesforceUtilities:

    def __init__(self, selenium_abstract_driver):
        self.selenium_abstract_driver = selenium_abstract_driver
        self.util = CommonUtilities(selenium_abstract_driver)

    def enter_text_into_field(self, PAGE_NAME, element_name, company):
        self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).scroll_to_element()
        Waiter.wait_for(
            self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).is_displayed())
        self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).set_text(company)

    def click_button_on_pop_up(self, PAGE_NAME, element_name):
        self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).scroll_to_element()

        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).is_displayed())

        Waiter.wait_for(
            self.selenium_abstract_driver.get_web_locator(PAGE_NAME, element_name))

        self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).click()

    def click_link(self, PAGE_NAME, element_name, click_through_js=False):
        self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).scroll_to_element()
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).is_displayed())

        if click_through_js:
            self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).evaluate_script(
                "arguments[0].click();")
        else:
            self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).click()

    def get_toast_message(self, PAGE_NAME):
        Waiter.wait_for(
            lambda: self.selenium_abstract_driver.element_by_name(PAGE_NAME, "toastMessage").isDisplayed())
        message = self.selenium_abstract_driver.element_by_name(PAGE_NAME, "toastMessage").get_text()
        time.sleep(4)
        self.selenium_abstract_driver.element_by_name(PAGE_NAME, "closeToastMessage").click()
        return message
