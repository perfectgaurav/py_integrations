import time

import pyotp
from Client.client_mfa.AerogearOtp import AerogearOtp
from Core.utilities.logger_helper import setup_logging
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
from Core.utilities.Waiter import Waiter

from Project_Salesforce.salesforce_pageobjects.utilities.CommonUtilities import CommonUtilities
from Project_Salesforce.salesforce_pageobjects.utilities.SalesforceUtilities import SalesforceUtilities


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

        time.sleep(2)

    def set_password(self, password):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "PasswordTextBox").set_text(password)

    def click_login(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "LoginButton").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "LoginButton")

    def click_verify(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "verifyBtn").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "verifyBtn")

    def getAuthenticationCode(self, encryptionKey):
        totp = pyotp.TOTP(encryptionKey)
        twoFactorCode = totp.now()
        return twoFactorCode

    def setVerificationCde(self, code):
        Waiter.wait_for(
            self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "verificationCode").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "verificationCode").set_text(code)
        time.sleep(2)

    def login(self, username, password, ENCRYPTION_KEY):
        self.set_username(username)
        self.set_password(password)
        self.click_login()
        self.setVerificationCde(self.getAuthenticationCode(ENCRYPTION_KEY))
        self.click_verify()

    def clickCreateNewLeadBtn(self):
        SalesforceUtilities.click_link(self, self.PAGE_NAME, "createNewLead", True)

    def setSalutation(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "salutation").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "salutation")
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "salutation-type").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "salutation-type")
        # SalesforceUtilities.pick_from_list(self, self.PAGE_NAME, "salutation", salutation)

    def setFirstName(self, first_name):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "firstName").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "firstName").set_text(first_name)
        time.sleep(1)

    def setLastName(self, lastName):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lastName").scroll_to_element()
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lastName").is_displayed())
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lastName").set_text(lastName)

    def enterLeadNameDetails(self, firstName, lastName):
        self.clickCreateNewLeadBtn()
        self.setSalutation()
        self.setFirstName(firstName)
        self.setLastName(lastName)

    def setRating(self):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "rating").scroll_to_element()
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "rating").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "rating")
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "rating-type").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "rating-type")

    def set_company_name(self, company):
        SalesforceUtilities.enter_text_into_field(self, self.PAGE_NAME, "company", company)

    def set_title(self, title):
        SalesforceUtilities.enter_text_into_field(self, self.PAGE_NAME, "title", title)

    def set_lead_source(self):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lead").scroll_to_element()
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lead").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "lead")
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "lead-type").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "lead-type")

    def set_industry(self):
        self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "industry").scroll_to_element()
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "industry").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "industry")
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "industry-type").is_displayed())
        self.selenium_abstract_driver.click_element(self.PAGE_NAME, "industry-type")

    def set_email(self, email):
        SalesforceUtilities.enter_text_into_field(self, self.PAGE_NAME, "email", email)

    def set_mobile(self, mobile):
        SalesforceUtilities.enter_text_into_field(self, self.PAGE_NAME, "mobile", mobile)

    def click_on_save_btn(self):
        Waiter.wait_for(self.selenium_abstract_driver.element_by_name(self.PAGE_NAME, "saveBtn").is_displayed())
        self.selenium_abstract_driver.click_element("LoginPage", "saveBtn")

    def enterLeadDetails(self, company, title, email, mobile):
        self.setRating()
        self.set_company_name(company)
        self.set_title(title)
        self.set_lead_source()
        self.set_industry()
        self.set_email(email)
        self.set_mobile(mobile)
        self.click_on_save_btn()
