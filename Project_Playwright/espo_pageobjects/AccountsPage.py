
from Client.client_playwright.PlaywrightAbstractDriver import PlaywrightAbstractDriver


class AccountsPage:
    PAGE_NAME = "AccountsPage"

    def __init__(self, playwright_abstract_driver: PlaywrightAbstractDriver):
        self.page_name = self.PAGE_NAME
        self.playwright_abstract_driver = playwright_abstract_driver
        self.page = playwright_abstract_driver.page
        self.is_logged_in = False


    def click_account(self):
        self.playwright_abstract_driver.click_element("AccountsPage", "AccountOption")

    def test_result(self, text):
        element = self.playwright_abstract_driver.element_by_name("AccountsPage", text)
        return element.get_text()

    def enter_search_data(self, search_text):
        self.playwright_abstract_driver.element_by_name(self.PAGE_NAME, "AccountsSearchField").set_text(search_text)

    def click_search_button(self):
        self.playwright_abstract_driver.click_element("AccountsPage", "SearchButton")

    def click_open_searched_data(self):
        self.playwright_abstract_driver.click_element("AccountsPage", "SearchedAccountsData")

    def search_account_name(self, search_text):
        self.click_account()
        self.enter_search_data(search_text)
        self.click_search_button()
        self.click_open_searched_data()

    def edit_account(self, billing_address, phone, website):
        self.click_on_edit()
        self.overview_billing_address_filled(billing_address)
        self.overview_phone_filled(phone)
        self.overview_website_filled(website)
        self.click_save()
        value = self.test_result("Mona")
        return value

    def click_on_edit(self):
        self.playwright_abstract_driver.click_element("AccountsPage", "EditButton")

    def overview_billing_address_filled(self, billing_address):
        self.playwright_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewBillingAddressField").set_text(
            billing_address)

    def overview_phone_filled(self, phone):
        self.playwright_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewPhoneField").set_text(phone)

    def overview_website_filled(self, website):
        self.playwright_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewWebsiteField").set_text(website)

    def click_save(self):
        self.playwright_abstract_driver.click_element("AccountsPage", "SaveButton")
