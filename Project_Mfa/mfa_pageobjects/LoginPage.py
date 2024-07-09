import time
from Client.client_mfa.AerogearOtp import AerogearOtp
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory


class LoginPage:
    PAGE_NAME = "LoginPage"

    def __init__(self, selenium_abstract_driver):
        self.page_name = "LoginPage"  # Define page_name here
        self.selenium_driver_factory = SeleniumDriverFactory()
        self.web_driver = selenium_abstract_driver.web_driver
        self.selenium_abstract_driver = selenium_abstract_driver
        self.is_logged_in = False

    def set_username(self, username):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "username_field").is_displayed()
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "username_field").set_text(username)
        time.sleep(1)

    def set_password(self, password):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "password_field").is_displayed()
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "password_field").set_text(password)

        # time.sleep(1)

    def set_otp(self):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "otp_field").is_displayed()
        time.sleep(5)
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "otp_field").set_text(AerogearOtp.getOtp())

    def click_login(self):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "login").is_displayed()
        self.selenium_abstract_driver.click_element("LoginPage", "login")

    def is_verify_button_displayed(self):
        is_login_displayed = False
        try:
            if self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "verify").is_displayed():
                is_login_displayed = True
        except Exception as e:
            pass
        return is_login_displayed

    def login_to_espo(self, username, password):
        self.set_username(username)
        self.set_password(password)
        self.click_login()
        self.set_otp()
        self.is_logged_in = True
