from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.utilities.Waiter import Waiter


class HomePage:
    PAGE_NAME = "HomePage"

    def __init__(self, selenium_abstract_driver):
        self.page_name = "HomePage"
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver


    def open(self, url: str) -> None:
        self.selenium_abstract_driver.go(url)

    def inputUsername(self, username: str) -> None:
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "username").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "username").set_text(username)

    def inputPassword(self, password: str) -> None:
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "password").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "password").set_text(password)

    def click(self) -> None:
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "login").is_displayed())
        self.selenium_abstract_driver.click_element("HomePage", "login")

    def login(self, username, password):
        self.inputUsername(username)
        self.inputPassword(password)
        self.click()
