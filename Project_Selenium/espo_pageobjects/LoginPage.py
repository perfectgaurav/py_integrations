import time

from Core.utilities.logger_helper import setup_logging
from selenium.common import NoSuchElementException
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from Reporter.allure_reporter.allure_report import AllureReporter
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.utilities.Waiter import Waiter
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

AllureReport = AllureReporter()
class LoginPage:
    PAGE_NAME = "LoginPage"

    def __init__(self, selenium_abstract_driver):
        self.page_name = "LoginPage"  # Define page_name here
        self.logs = setup_logging()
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


    def select_weight(self):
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

        final_element.click()

    def traverse_shadow_dom(self,driver, selectors):
        """Function to traverse through shadow DOM elements and return the final shadow root."""
        shadow_root = driver
        for selector in selectors:
            self.logs.info("Navigating to shadow dom for selector: "+selector)
            shadow_host = shadow_root.find_element(By.CSS_SELECTOR, selector)
            shadow_root = shadow_host.shadow_root
            #time.sleep(0.5)  # Optional: Keep for ensuring elements are loaded properly.
        return shadow_root

    @AllureReport.allure_step_logger('Expand the business conditions')
    def expand_business_conditions(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            "#app",
            "#contentViewManager",
            "rock-content-view[id^='currentApp_']",
            "app-dashboard[id^='app-dashboard-component-']",
            "rock-dashboard-widgets",
            "rock-widget-panel",
            "#rock-business-conditions-summary",
            "pebble-card-v2"
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        time.sleep(2)
        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, '#maximize')
        my_webdriver.execute_script("arguments[0].click();", final_element)

    @AllureReport.allure_step_logger('Open Search Thing Domain')
    def open_search_thing_domain(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            '#app',
            'app-common',
            'rock-navmenu[id="navMenu"]'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        pre_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)



        # Now interact with the final element
        final_element = pre_shadow_root.find_element(By.CSS_SELECTOR, '#pageMenuIcon_3')
        final_element.click()

        actions = ActionChains(my_webdriver)
        # Move to the element to hover
        actions.move_to_element(final_element).perform()
        # Wait for a few seconds to see the effect (optional)
        time.sleep(2)

        self.click_open_search_thing_domain()

    def click_open_search_thing_domain(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            '#app',
            'app-common',
            'rock-navmenu[id="navMenu"]',
            'pebble-actions-dropdown'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = shadow_root.find_element(By.CSS_SELECTOR, '#actionItem[title="Search Thing Domain "]')
        final_element.click()
        time.sleep(2)

    @AllureReport.allure_step_logger('Select SKU')
    def select_sku(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            '#app',
            '#contentViewManager',
            'rock-content-view[id^="currentApp_"]',
            'app-entity-discovery[id^="app-entity-discovery-component-"]',
            '#entitySearchDiscoveryGrid'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = shadow_root.find_element(By.CSS_SELECTOR, '#pebble-tag')
        final_element.click()
        time.sleep(2)

    @AllureReport.allure_step_logger('Select the Filters from SKU')
    def filter_sku(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            '#app',
            '#contentViewManager',
            'rock-content-view[id^="currentApp_"]',
            'app-entity-discovery[id^="app-entity-discovery-component-"]',
            '#entitySearchDiscoveryGrid',
            '#entityTypeModelLov',
            '#typeMpdelLov',
            'pebble-grid[customclassname="ag-lov-theme"]',
            '#grid',
            'div:nth-child(4) > div:nth-child(1) > div:nth-child(2) > div:nth-child(2) > div:nth-child(3) > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > div:nth-child(1) > pebble-lov-item:nth-child(1)'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = shadow_root.find_element(By.CSS_SELECTOR, '.only-badge')
        # Perform a click using JavaScript
        my_webdriver.execute_script("arguments[0].click();", final_element)

        time.sleep(2)

    @AllureReport.allure_step_logger('Select Weight Failuire')
    def select_weight_failures(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            '#app',
            '#contentViewManager',
            'rock-content-view[id^="currentApp_"]',
            'app-dashboard[id^="app-dashboard-component-"]',
            'rock-dashboard-widgets[contextdata="{}"]',
            'rock-widget-panel',
            '#rock-business-conditions-summary',
            'rock-business-conditions-summary[id^="rock-business-conditions-summary-component-"]',
            'rock-business-conditions-summary-item-list[id^="rock-business-conditions-summary-item-list-component-"]'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now find the items dynamically
        try:
            items = final_shadow_root.find_elements(By.CSS_SELECTOR, "rock-business-conditions-summary-item")
            element_found = False

            # Iterate through each rock-business-conditions-summary-item
            for item in reversed(items):
                item_shadow = item.shadow_root  # Get the shadow root for each item

                # Try to find your target element inside this item's shadow root
                try:
                    target_element = item_shadow.find_element(By.CSS_SELECTOR, 'div[title="SKU - Weight Comparison"]')
                    if target_element:
                        element_found = True
                        target_element.click()  # Perform action on the target element
                        break  # Exit loop if found
                except NoSuchElementException:
                    # Element not found in this item, continue to next
                    continue

            if not element_found:
                print("Element not found in any of the items.")
        except NoSuchElementException:
            print("No items found.")


    @AllureReport.allure_step_logger('Select the SKU Failure')
    def select_sku_failures(self):
        # Get the WebDriver instance
        time.sleep(6)
        my_webdriver = self.selenium_abstract_driver.get_driver()
        time.sleep(6)
        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            '#app',
            '#contentViewManager',
            'rock-content-view[id^="currentApp_"]',
            'app-entity-discovery[id^="app-entity-discovery-component-"]',
            '#entitySearchDiscoveryGrid',
            '#entitySearchGrid',
            '#entityGrid',
            'pebble-grid[pagesize=\'50\']',
            '#grid'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, 'div:nth-child(4) > div:nth-child(1) > div:nth-child(2) > div:nth-child(2) > div:nth-child(3) > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2)')
        #                                                                 div:nth-child(4) > div:nth-child(1) > div:nth-child(2) > div:nth-child(2) > div:nth-child(3) > div:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2)

        # Step 4: Perform actions on the shadow DOM element (example: click)
        final_element.click()

    @AllureReport.allure_step_logger('Select the dimensions dropdown')
    def select_dimensions_dropdown(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            "#app",
            "#contentViewManager",
            "rock-content-view[id^='currentApp_']",
            'app-entity-manage[id^="app-entity-manage-component-"]',
            "rock-entity-detail-tabs#rockDetailTabs",
            "rock-tabs#rockTabs",
            "pebble-tab#tab-attributes"
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, '.dropdown-trigger.pebble-icon-size-10')
        final_element.click()

    @AllureReport.allure_step_logger('Select the attribute named dimension')
    def select_dimensions_attribute(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            "#app",
            "#contentViewManager",
            "rock-content-view[id^='currentApp_']",
            'app-entity-manage[id^="app-entity-manage-component-"]',
            "rock-entity-detail-tabs#rockDetailTabs",
            "rock-tabs#rockTabs"
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, '#attributes-Dimensions')
        final_element.click()

    @AllureReport.allure_step_logger('Edit the details for the SKU')
    def edit_details(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            "#app",
            "#contentViewManager",
            "rock-content-view[id^='currentApp_']",
            'app-entity-manage[id^="app-entity-manage-component-"]',
            "rock-entity-detail-tabs#rockDetailTabs",
            "rock-tabs#rockTabs",
            'rock-attribute-split-screen[id^="rock-attribute-split-screen-component-"]',
            "rock-attribute-manage",
            "rock-attribute-list",
            'rock-attribute[mode="view"]'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, '#rsEdit')

        actions = ActionChains(my_webdriver)
        # Move to the element to hover
        actions.move_to_element(final_element).perform()
        # Wait for a few seconds to see the effect (optional)
        time.sleep(2)

        final_element.click()

    @AllureReport.allure_step_logger('Enter the height value')
    def enter_height_value(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            "#app",
            "#contentViewManager",
            "rock-content-view[id^='currentApp_']",
            'app-entity-manage[id^="app-entity-manage-component-"]',
            "rock-entity-detail-tabs#rockDetailTabs",
            "rock-tabs#rockTabs",
            'rock-attribute-split-screen[id^="rock-attribute-split-screen-component-"]',
            "rock-attribute-manage",
            "rock-attribute-list",
            'rock-attribute',
            '#uomInput',
            '#txtInputTag',
            '#uom'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, '#pebble__textbox')
        final_element.send_keys(200)

    @AllureReport.allure_step_logger('Select the measurement dropdown')
    def measurement_dropdown(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            "#app",
            "#contentViewManager",
            "rock-content-view[id^='currentApp_']",
            'app-entity-manage[id^="app-entity-manage-component-"]',
            "rock-entity-detail-tabs#rockDetailTabs",
            "rock-tabs#rockTabs",
            'rock-attribute-split-screen[id^="rock-attribute-split-screen-component-"]',
            "rock-attribute-manage",
            "rock-attribute-list",
            'rock-attribute',
            '#uomInput',
            '#txtInputTag',
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, '.dropdown-icon.pebble-icon-size-12')
        final_element.click()

        value=final_shadow_root.find_element(By.CSS_SELECTOR, 'div[title="inch"]')
        value.click()

    @AllureReport.allure_step_logger('Click on save icon')
    def save_icon(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            "#app",
            "#contentViewManager",
            "rock-content-view[id^='currentApp_']",
            'app-entity-manage[id^="app-entity-manage-component-"]',
            "rock-entity-detail-tabs#rockDetailTabs",
            "rock-tabs#rockTabs",
            'rock-attribute-split-screen[id^="rock-attribute-split-screen-component-"]',
            "rock-attribute-manage",
            '#next'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, '#buttonTextBox')
        final_element.click()

    @AllureReport.allure_step_logger('Read Value in IN')
    def read_valueIN(self):
        time.sleep(10)
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()
        self.click_refresh()
        time.sleep(5)
        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            "#app",
            "#contentViewManager",
            "rock-content-view[id^='currentApp_']",
            'app-entity-manage[id^="app-entity-manage-component-"]',
            "rock-entity-detail-tabs#rockDetailTabs",
            "rock-tabs#rockTabs",
            'rock-attribute-split-screen[id^="rock-attribute-split-screen-component-"]',
            "rock-attribute-manage",
            "rock-attribute-list",
            'div.attribute-box[name="HeightIN"] > rock-attribute'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, '.attribute-view-value')
        print(final_element.get_attribute("title"))

    @AllureReport.allure_step_logger('Read Value in MM')
    def read_valueMM(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()
        time.sleep(10)
        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            "#app",
            "#contentViewManager",
            "rock-content-view[id^='currentApp_']",
            'app-entity-manage[id^="app-entity-manage-component-"]',
            "rock-entity-detail-tabs#rockDetailTabs",
            "rock-tabs#rockTabs",
            'rock-attribute-split-screen[id^="rock-attribute-split-screen-component-"]',
            "rock-attribute-manage",
            "rock-attribute-list",
            'div.attribute-box[name="HeightMM"] > rock-attribute'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, '.attribute-view-value')
        print(final_element.get_attribute("title"))

    def click_refresh(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            "#app",
            "#contentViewManager",
            "rock-content-view[id^='currentApp_']",
            'app-entity-manage[id^="app-entity-manage-component-"]',
            "#entityManageHeader",
            '#entityActions',
            '#toolbar',
            '#refresh'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, '.button-icon')
        final_element.click()

    @AllureReport.allure_step_logger('Select the attribute weight')
    def select_weight_attribute(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            '#app',
            '#contentViewManager',
            'rock-content-view[id^="currentApp_"]',
            'app-entity-manage[id^="app-entity-manage-component-"]',
            '#rockDetailTabs',
            '#rockTabs',
            'rock-entity-summary[id^="rock-entity-summary-component-"]',
            'rock-widget-panel',
            '#rock-entity-tofix',
            'rock-entity-tofix[id^="rock-entity-tofix-component-"]'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, 'div:nth-child(3) > pebble-accordion:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > div:nth-child(1)')
        final_element.click()

    @AllureReport.allure_step_logger('Select the weight message from the screen')
    def select_error_message(self):
        # Get the WebDriver instance
        my_webdriver = self.selenium_abstract_driver.get_driver()

        # List of CSS selectors to traverse through shadow DOM
        selectors = [
            '#app',
            '#contentViewManager',
            'rock-content-view[id^="currentApp_"]',
            'app-entity-manage[id^="app-entity-manage-component-"]',
            'rock-entity-detail-tabs[id="rockDetailTabs"]',
            'rock-tabs[id="rockTabs"]',
            'rock-wizard-manage[id^="rock-wizard-manage-component-"]',
            'rock-business-condition-step-provider[id^="rock-business-condition-step-provider-component-"]'
        ]

        # Traverse through the shadow DOM elements and get the final shadow root
        final_shadow_root = self.traverse_shadow_dom(my_webdriver, selectors)

        # Now interact with the final element
        final_element = final_shadow_root.find_element(By.CSS_SELECTOR, '.default-message')
        return final_element.text

    @AllureReport.allure_step_logger('Logging into the syndigo Application')
    def login_to_syndigo(self, username, password):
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


