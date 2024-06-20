from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory


class HomePage:
    PAGE_NAME = "HomePage"

    def __init__(self, selenium_abstract_driver):
        self.page_name = "HomePage"  # Define page_name here
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver

    def click_add_dash(self):
        self.selenium_abstract_driver.click_element("HomePage", "OpenDashlet")
        self.selenium_abstract_driver.click_element("HomePage", "AddDashlet")

    def click_add_calender(self):
        self.selenium_abstract_driver.click_element("HomePage", "AddCalender")

    def add_calender(self):
        self.click_add_dash()
        self.click_add_calender()
