import time

from Core.utilities.Waiter import Waiter

from Project_Salesforce.salesforce_pageobjects.utilities.CommonUtilities import CommonUtilities


class SalesforceUtilities:
    PAGE_NAME = "HomePage"
    INPUT_FIELD = "inputField"
    PICK_FROM_LIST_CLICK = "pickFromListClick"
    CLICK_BUTTON = "clickButton"
    CLICK_LINK = "clickLink"
    CLICK_BUTTON_POP_UP = "clickButtonOnPopUp"
    PICK_FROM_COMBO_BOX_CLICK = "pickFromComboBoxClick"
    JS_CLICK_CMD = "arguments[0].click();"

    def __init__(self, selenium_abstract_driver):
        self.selenium_abstract_driver = selenium_abstract_driver
        self.util = CommonUtilities(selenium_abstract_driver)

    def enter_text_into_field(self, PAGE_NAME, element_name, company):
        self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).scroll_to_element()
        Waiter.wait_for(
            self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).is_displayed())
        self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).set_text(company)

    def pick_from_list(self, PAGE_NAME, element_name, value):

        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(PAGE_NAME,
                                                                      element_name).is_displayed())
        self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).click()
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, element_name).is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, element_name).set_text(value)
        # Waiter.wait_for(
        #     self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name,
        #                                                   value).is_displayed())
        # self.selenium_abstract_driver.element_by_name(PAGE_NAME, "pickFromListSelect", element_name, value).click()

    def pick_from_combo_box(self, field_name, value):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, self.PICK_FROM_COMBO_BOX_CLICK,
                                                      field_name).scroll_to_element()
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, self.PICK_FROM_COMBO_BOX_CLICK,
                                                                      field_name).is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, self.PICK_FROM_COMBO_BOX_CLICK,
                                                      field_name).click()
        Waiter.wait_for(
            self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "pickFromComboBoxSelect", field_name,
                                                          value).is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "pickFromComboBoxSelect", field_name,
                                                      value).click()

    def click_button_on_pop_up(self, PAGE_NAME, element_name):
        self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).scroll_to_element()

        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).is_displayed())

        Waiter.wait_for(
            self.selenium_abstract_driver.get_web_locator(PAGE_NAME, element_name))

        self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).click()

    # def click_button(self, field_name):
    #     self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, self.CLICK_BUTTON, field_name).scroll_to_element()
    #     Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, self.CLICK_BUTTON, field_name).is_displayed())
    #     Waiter.wait_for(ExpectedConditions.element_to_be_clickable(
    #         self.selenium_abstract_driver.get_web_locator(self.PAGE_NAME, self.CLICK_BUTTON, field_name).get_by()
    #     ))
    #     self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, self.CLICK_BUTTON, field_name, field_name).evaluate_script(self.JS_CLICK_CMD)

    def click_link(self, PAGE_NAME, element_name, click_through_js=False):
        self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).scroll_to_element()
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).is_displayed())

        if click_through_js:
            self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).evaluate_script(
                "arguments[0].click();")
        else:
            self.selenium_abstract_driver.element_by_name(PAGE_NAME, element_name).click()

    # def navigate_to_module(self, module_name):
    #     self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "moduleTab", module_name).evaluate_script(self.JS_CLICK_CMD)
    #
    # def delete_item(self, module_name, item_name):
    #     self.navigate_to_module(module_name)
    #     Waiter.wait_for(lambda: self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "dropContactMenu", item_name).is_displayed())
    #     self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "dropContactMenu", item_name).click()
    #     self.click_link("Delete", True)
    #     self.click_button_on_pop_up("Delete")
    #
    def get_toast_message(self):
        Waiter.wait_for(
            lambda: self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "toastMessage").isDisplayed())
        time.sleep(4)
        message = self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "toastMessage").get_text()
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "closeToastMessage").click()
        return message
