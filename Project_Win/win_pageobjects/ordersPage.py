from Client.client_win.HelperMethods import HelperMethods
from Client.client_win.WebLocatorsLoader import WebLocatorLoader


class PageObject:
    def __init__(self, app, main_window):
        self.page_name = "Orders"
        self.helper = HelperMethods(app, main_window)
        self.web_locator = WebLocatorLoader()

    def maximize_window(self):
        locator = self.web_locator.load_locators_for_page(self.page_name, "MAXIMIZE_BTN")
        self.helper.click_input(locator)

    def create_new_order(self):
        locator = self.web_locator.load_locators_for_page(self.page_name, "NEW_ORDER_BTN")
        self.helper.click_input(locator)

    def set_quantity(self, quantity):
        locator = self.web_locator.load_locators_for_page(self.page_name, "QUANTITY_FIELD")
        self.helper.set_edit_text(locator, str(quantity))

    def set_customer_name(self, name):
        locator = self.web_locator.load_locators_for_page(self.page_name, "CUSTOMER_NAME_FIELD")
        self.helper.type_keys(locator, name)

    def select_mastercard(self):
        locator = self.web_locator.load_locators_for_page(self.page_name, "MASTERCARD_RADIO_BTN")
        self.helper.click_input(locator)

    def close_order(self):
        locator = self.web_locator.load_locators_for_page(self.page_name, "CLOSE_BTN")
        self.helper.click(locator)
        # time.sleep(1)

    def delete_order(self):
        locator = self.web_locator.load_locators_for_page(self.page_name, "DELETE_ORDER_BTN")
        self.helper.click_input(locator)
        # time.sleep(1)
        confirm_locator = self.web_locator.load_locators_for_page(self.page_name, "CONFIRM_DELETE_YES_BTN")
        self.helper.click_input(confirm_locator)

    def save_btn(self):
        locator1 = self.web_locator.load_locators_for_page(self.page_name, "CLOSE_BTN")
        self.helper.click_input(locator1)
        locator2 = self.web_locator.load_locators_for_page(self.page_name, "SAVE_NO_BTN")
        self.helper.click_input(locator2)

    def create_order(self):
        self.maximize_window()
        self.create_new_order()
        self.set_quantity(10)
        self.set_customer_name("Gaurav")
        self.select_mastercard()
        self.close_order()
        self.delete_order()
        self.save_btn()
