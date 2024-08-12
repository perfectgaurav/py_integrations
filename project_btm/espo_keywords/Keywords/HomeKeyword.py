from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory

# HomePage class to interact with the HomePage elements of the application using a Selenium driver
class HomePage:
    PAGE_NAME = "HomePage"

    # Initialize the class with a Selenium abstract driver
    def __init__(self, selenium_abstract_driver):
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver

    # Method to click on the "Add Dashlet" button on the HomePage
    def click_add_dash(self):
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "OpenDashlet")
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "AddDashlet")

    # Method to click on the "Add Calendar" button on the HomePage
    def click_add_calender(self):
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "AddCalender")

    # Method to add a calendar by clicking the necessary buttons
    def add_calender(self):
        self.click_add_dash()
        self.click_add_calender()
