import time

from Client.client_win.HelperMethods import HelperMethods
from Client.client_win.WebLocatorsLoader import WebLocatorLoader


class OrdersPage:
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

    def select_visa(self):
        locator = self.web_locator.load_locators_for_page(self.page_name, "Visa_RADIO_BTN")
        self.helper.click_input(locator)

    def close_order(self):
        locator = self.web_locator.load_locators_for_page(self.page_name, "CLOSE_BTN")
        self.helper.click(locator)

    def create_order(self, name, quantity):
        self.maximize_window()
        self.create_new_order()
        self.set_quantity(quantity)
        self.set_customer_name(name)
        self.select_mastercard()
        self.close_order()
        time.sleep(1)

    def edit_order(self, name):
        self.edit_created_order()
        self.set_new_customer_name(name)
        self.select_visa()
        self.close_order()

    def set_new_customer_name(self, name):
        locator = self.web_locator.load_locators_for_page(self.page_name, "CUSTOMER_NAME_FIELD")
        self.helper.set_type_keys(locator, name)

    def edit_created_order(self):
        locator = self.web_locator.load_locators_for_page(self.page_name, "EDIT_ORDER_BTN")
        print("THIS IS LOCATOR", locator)
        self.helper.click_input(locator)
