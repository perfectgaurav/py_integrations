import time

from Client.client_mfa_auth.MfaCodeReader import MFACodeReader
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Client.client_mfa_auth.model.MessageModel import MessageModel

from Project_Mfa_Duo.mfa_duo_tests.config.configholder import configholder


class LoginPage:
    PAGE_NAME = "LoginPage"

    def __init__(self, selenium_abstract_driver):
        self.page_name = "LoginPage"  # Define page_name here if needed
        self.selenium_abstract_driver = selenium_abstract_driver
        self.selenium_driver_factory = SeleniumDriverFactory()  # Adjust as per your factory usage
        self.web_driver = selenium_abstract_driver.web_driver
        self.is_logged_in = False

    def setUserName(self, username):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "UserNameTextBox").is_displayed()
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "UserNameTextBox").set_text(username)
        time.sleep(1)

    def clickContinue(self):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "ContinueButton").is_displayed()
        self.selenium_abstract_driver.click_element("LoginPage", "ContinueButton")
        time.sleep(2)

    def setPassword(self, password):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").is_displayed()
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").set_text(password)

    def clickLogin(self):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "LoginButton").is_displayed()
        self.selenium_abstract_driver.click_element("LoginPage", "LoginButton")
        time.sleep(2)

    def clickTextMe(self):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "TextMeButton").is_displayed()
        self.selenium_abstract_driver.click_element("LoginPage", "TextMeButton")
        time.sleep(2)

    def setPasscode(self, username, encryptionKey, numbers):
        passcode = self.getCodeBySender(username, encryptionKey, numbers)
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasscodeTextBox").is_displayed()
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasscodeTextBox").set_text(passcode)

    def clickSubmit(self):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "SubmitButton").is_displayed()
        self.selenium_abstract_driver.click_element("LoginPage", "SubmitButton")
        time.sleep(2)

    def getCode(self, username, encryption_key):
        otp_messages = MFACodeReader().getOTPMessages(username, encryption_key)
        for m in otp_messages:
            if "Duo login code" in m.get_message():
                return m.get_message()[16:]
        return ""

    def getCodeBySender(self, username, encryptionKey, numbers):
        otp_messages = MFACodeReader().getOTPMessages(username, encryptionKey)
        for m in otp_messages:
            if m.get_sender() in numbers:
                return m.get_message()[16:]
        return ""
