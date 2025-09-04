
from Client.client_playwright.PlaywrightAbstractDriver import PlaywrightAbstractDriver


class LoginPage:
    PAGE_NAME = "LoginPage"

    def __init__(self, playwright_abstract_driver: PlaywrightAbstractDriver):
        self.page_name = self.PAGE_NAME
        self.playwright_abstract_driver = playwright_abstract_driver
        self.page = playwright_abstract_driver.page
        self.is_logged_in = False


    def set_username(self, username):
        self.playwright_abstract_driver.element_by_name(self.PAGE_NAME, "UserNameTextBox").set_text(username)

    def set_password(self, password):
        self.playwright_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").set_text(password)

    def click_login(self):
        self.playwright_abstract_driver.click_element("LoginPage", "LoginButton")

    def login_to_espo(self, username, password):
        self.set_username(username)
        self.set_password(password)
        self.click_login()

    def is_login_button_displayed(self):
        is_login_displayed = False
        try:
            if self.playwright_abstract_driver.element_by_name(self.PAGE_NAME, "SaveButton"):
                is_login_displayed = True
        except Exception as e:
            pass
        return is_login_displayed

    def page_title(self):
        return self.playwright_abstract_driver.get_title()

