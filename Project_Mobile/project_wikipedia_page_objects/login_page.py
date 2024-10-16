import time


class LoginPage:
    PAGE_NAME = "LoginPage"  # Identifier for the login page

    def __init__(self, appium_abstract_driver):
        # Initialize with the abstract Appium driver instance
        self.appium_abstract_driver = appium_abstract_driver
        self.is_logged_in = False  # Track login status (default is False)

    def click_skip(self):
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "SkipButton")
        self.appium_abstract_driver.click(self.PAGE_NAME, "SkipButton")

    def click_option(self):
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "Options")
        self.appium_abstract_driver.click(self.PAGE_NAME, "Options")

    def click_login(self):
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "LoginTab")
        self.appium_abstract_driver.click(self.PAGE_NAME, "LoginTab")

    def click_login_action(self):
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "CreateAccountLoginTab")
        self.appium_abstract_driver.click(self.PAGE_NAME, "CreateAccountLoginTab")

    def input_user_value(self, text):
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "UserNameField")
        # Input the search text into the search box
        self.appium_abstract_driver.send_keys(self.PAGE_NAME, "UserNameField", text)
    def input_password_value(self, text):
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "PasswordField")
        # Input the search text into the search box
        self.appium_abstract_driver.send_keys(self.PAGE_NAME, "PasswordField", text)

    def click_submit_action(self):
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "SubmitButton")
        self.appium_abstract_driver.click(self.PAGE_NAME, "SubmitButton")


    def verfiy_login_btn(self):
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "LogoutButton")
        self.appium_abstract_driver.click(self.PAGE_NAME, "LogoutButton")
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "LogoutButton")
        self.appium_abstract_driver.click(self.PAGE_NAME, "LogoutButton")
        return True


    def login(self,user,password):
        self.click_skip()
        self.click_option()
        self.click_login()
        self.click_login_action()
        self.input_user_value(user)
        self.input_password_value(password)
        self.click_submit_action()
        self.click_option()
        return self.verfiy_login_btn()
