import time
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.utilities.Waiter import Waiter
from selenium.webdriver.common.by import By


class LoginPage:
    PAGE_NAME = "LoginPage"

    def __init__(self, selenium_abstract_driver):
        self.page_name = "LoginPage"  # Define page_name here
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver
        self.is_logged_in = False

    def set_username(self, username):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "UserNameTextBox").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "UserNameTextBox").set_text(username)
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "NextButton")

        time.sleep(2)

    def set_password(self, password):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").set_text(password)
        time.sleep(2)

    def click_login(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "LoginButton").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "LoginButton")
        time.sleep(2)

    def click_yes(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "LoginButton").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "LoginButton")


    def selectWeight(self):
        time.sleep(20)
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # Finding and traversing through the shadow DOM elements
        shadow_host1 = my_webdriver.find_element(By.CSS_SELECTOR, '#app')
        shadow_root1 = shadow_host1.shadow_root

        time.sleep(1)
        shadow_host2 = shadow_root1.find_element(By.CSS_SELECTOR, '#contentViewManager')
        shadow_root2 = shadow_host2.shadow_root

        time.sleep(1)
        shadow_host3 = shadow_root2.find_element(By.CSS_SELECTOR, 'rock-content-view[id^="currentApp_"]')
        shadow_root3 = shadow_host3.shadow_root

        time.sleep(1)
        shadow_host4 = shadow_root3.find_element(By.CSS_SELECTOR, 'app-dashboard[id^="app-dashboard-component-"]')
        shadow_root4 = shadow_host4.shadow_root

        time.sleep(1)
        shadow_host5 = shadow_root4.find_element(By.CSS_SELECTOR, "rock-dashboard-widgets[contextdata='{}']")
        shadow_root5 = shadow_host5.shadow_root

        time.sleep(1)
        shadow_host6 = shadow_root5.find_element(By.CSS_SELECTOR, 'rock-widget-panel')
        shadow_root6 = shadow_host6.shadow_root

        time.sleep(1)
        shadow_host7 = shadow_root6.find_element(By.CSS_SELECTOR, '#rock-business-conditions-summary')
        shadow_root7 = shadow_host7.shadow_root

        time.sleep(1)
        shadow_host8 = shadow_root7.find_element(By.CSS_SELECTOR,
                                                 'rock-business-conditions-summary[id^="rock-business-conditions-summary-component-"]')
        shadow_root8 = shadow_host8.shadow_root

        time.sleep(1)
        shadow_host9 = shadow_root8.find_element(By.CSS_SELECTOR,
                                                 'rock-business-conditions-summary-item-list[id^="rock-business-conditions-summary-item-list-component-"]')
        shadow_root9 = shadow_host9.shadow_root

        time.sleep(1)
        shadow_host10 = shadow_root9.find_element(By.CSS_SELECTOR, 'rock-business-conditions-summary-item:nth-child(9)')
        shadow_root10 = shadow_host10.shadow_root

        # Now interact with the final element
        final_element = shadow_root10.find_element(By.CSS_SELECTOR, '.list-item.half-width')

        final_element.click();

    def SelectSKU(self):
        #to be made
        # This Element is inside 9 nested shadow DOM.

        my_webdriver = self.selenium_abstract_driver.get_driver()

        css_selectors = [
            "#app",
            "#contentViewManager",
            "#currentApp_rsBhpqsx1rZC15gOYK",
            "#app-entity-discovery-component-rs3ItOkq4B6FZAaDBs",
            "#entitySearchDiscoveryGrid",
            "#entitySearchGrid",
            "#entityGrid",
            "pebble-grid[pagesize='50']",
            "#grid"
        ]

        shadow_root = my_webdriver.find_element(By.CSS_SELECTOR, css_selectors[0])

        for selector in css_selectors[1:]:
            shadow_root = self.get_shadow_root(shadow_root.find_element(By.CSS_SELECTOR, selector))
            time.sleep(1)  # Sleep to wait for any loading, adjust as necessary

        target_element = shadow_root.find_element(By.CSS_SELECTOR, "div:nth-child(4) > div:nth-child(1) > div:nth-child(2) > div:nth-child(2) > div:nth-child(3) > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > div:nth-child(2)")
        target_element.click()



    # Function to get shadow root
    def get_shadow_root(self,element):
        my_webdriver = self.selenium_abstract_driver.get_driver()
        return my_webdriver.execute_script('return arguments[0].shadowRoot', element)





    def login_to_espo(self, username, password):
        self.set_username(username)
        self.set_password(password)
        self.click_login()
        self.click_yes()


    def click_account(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "AccountOption").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "AccountOption")

    def test_result(self, text):
        element = self.selenium_abstract_driver.element_by_name("LoginPage", text)
        return element.get_text()

    def enter_search_data(self, search_text):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "AccountsSearchField").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "AccountsSearchField").set_text(search_text)

    def click_search_button(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SearchButton").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "SearchButton")

    def click_open_searched_data(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SearchedAccountsData").is_displayed())
        time.sleep(1)
        self.selenium_abstract_driver.click_element("LoginPage", "SearchedAccountsData")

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
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "EditButton").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "EditButton")

    def overview_billing_address_filled(self, billing_address):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewBillingAddressField").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewBillingAddressField").set_text(
            billing_address)

    def overview_phone_filled(self, phone):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewPhoneField").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewPhoneField").set_text(phone)

    def overview_website_filled(self, website):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewWebsiteField").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "OverviewWebsiteField").set_text(website)

    def click_save(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SaveButton").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "SaveButton")

    def is_login_button_displayed(self):
        is_login_displayed = False
        try:
            if self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SaveButton").is_displayed():
                is_login_displayed = True
        except Exception as e:
            pass
        return is_login_displayed

    def page_title(self):
        return self.selenium_abstract_driver.get_title()
