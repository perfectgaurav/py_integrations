# from Client.client_win.HelperMethods import HelperMethods
# from Client.client_win.WebLocatorsLoader import WebLocatorLoader
#
#
# class deletePage:
#
#     def __init__(self, app, main_window):
#         self.page_name = "Orders"
#         self.helper = HelperMethods(app, main_window)
#         self.web_locator = WebLocatorLoader()
#
#     def maximize_window(self):
#         locator = self.web_locator.load_locators_for_page(self.page_name, "MAXIMIZE_BTN")
#         self.helper.click_input(locator)
#
#     def delete_order(self):
#         locator = self.web_locator.load_locators_for_page(self.page_name, "DELETE_ORDER_BTN")
#         self.helper.click_input(locator)
#         # time.sleep(1)
#         confirm_locator = self.web_locator.load_locators_for_page(self.page_name, "CONFIRM_DELETE_YES_BTN")
#         self.helper.click_input(confirm_locator)
#
#     def save_btn(self):
#         locator1 = self.web_locator.load_locators_for_page(self.page_name, "CLOSE_BTN")
#         self.helper.click_input(locator1)
#         locator2 = self.web_locator.load_locators_for_page(self.page_name, "SAVE_NO_BTN")
#         self.helper.click_input(locator2)
#
#     def create_order(self):
#         self.maximize_window()
#         self.delete_order()
#         self.save_btn()
