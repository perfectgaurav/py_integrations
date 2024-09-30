import json
import time

from Client.client_win.HelperMethods import HelperMethods


class PageObject:
    def __init__(self, app, main_window, locator_file):
        self.page_name = "Orders"
        self.helper = HelperMethods(app, main_window)
        self.locators = self.load_locators("C:\\Users\\sanyamgupta\\OneDrive - Nagarro\\AQT PROJECT\\Windows Automation\\Integration\\A2A.DRIVEN_PythonIntegrations\\Project_Win\\win_objectrepository\\Resources\\Orders.json")

    def load_locators(self, locator_file):
        """Load locators from a JSON file."""
        with open(locator_file, 'r') as f:
            return json.load(f)

    def get_locator(self, element_name):
        """Retrieve locator for the given element name."""
        locator = self.locators.get(element_name)
        if not locator:
            raise ValueError(f"Locator for element '{element_name}' not found")
        return locator

    def maximize_window(self):
        """Maximizes the window."""
        locator = self.get_locator('MAXIMIZE_BTN')
        print("This is value", locator)
        self.helper.click_input(locator)

    def create_new_order(self):
        """Clicks the 'New Order' button."""
        locator = self.get_locator('NEW_ORDER_BTN')
        self.helper.click_input(locator)

    def set_quantity(self, quantity):
        """Sets the quantity in the quantity field."""
        locator = self.get_locator('QUANTITY_FIELD')
        self.helper.set_edit_text(locator, str(quantity))

    def set_customer_name(self, name):
        """Enters the customer's name."""
        locator = self.get_locator('CUSTOMER_NAME_FIELD')
        self.helper.type_keys(locator, name)

    def select_mastercard(self):
        """Selects the 'MasterCard' radio button."""
        locator = self.get_locator('MASTERCARD_RADIO_BTN')
        self.helper.click_input(locator)

    def close_order(self):
        """Closes the current order window."""
        locator = self.get_locator('CLOSE_BTN')
        self.helper.click(locator)
        time.sleep(1)

    def delete_order(self):
        """Deletes the current order."""
        locator = self.get_locator('DELETE_ORDER_BTN')
        self.helper.click_input(locator)
        time.sleep(1)
        confirm_locator = self.get_locator('CONFIRM_DELETE_YES_BTN')
        self.helper.click_input(confirm_locator)

    def save_btn(self):
        """Clicks 'No' when asked to save changes."""
        locator = self.get_locator('CLOSE_BTN')
        self.helper.click_input(locator)
        locator = self.get_locator('SAVE_NO_BTN')
        self.helper.click_input(locator)

    def create_order(self):
        self.maximize_window()
        self.create_new_order()
        self.set_quantity(10)
        self.set_customer_name("Gaurav")
        self.select_mastercard()
        self.close_order()
        self.delete_order()
        self.save_btn()
