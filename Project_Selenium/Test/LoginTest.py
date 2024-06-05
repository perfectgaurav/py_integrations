import pytest
from injector import inject
from Core.utilities.validate import assert_equals
from Project_Selenium.Data.TestDataProvider import DataConfigHolder
from Project_Selenium.Page_objects.LoginPage import LoginPage
from Project_Selenium.Test.EspoPOMTestBase import EspoPOMTestBase
from Client.client_selenium.SeleniumDriverFactory import SeleniumDriverFactory
class LoginTest():
    EspoPOMTestBase=EspoPOMTestBase()
    EspoPOMTestBase.before_method()

    # def __init__(self, ):
    #
    #     super().__init__()
    #     self.login = None
    #
    #
    #
    # @pytest.mark.parametrize("username, password, pagetitle")
    # def test_verify_login(self,username,password,pagetitle):
    #     self.before_method()
    #     self.login.login_to_espo("admin", "nagarro@123")
    #     assert_equals(self.login.get_page_title(), pagetitle)

    # @pytest.mark.parametrize("username, password, pagetitle")
    # def test_invalid_credentials(self, username, password, pagetitle):
    #     pytest.skip("Skipping invalidCredentials test")

    # @pytest.fixture(autouse=True)
    # def user_logout_if_needed(self):
    #     yield
    #     if not self.login.is_login_button_displayed():
    #         self.login.app_logout()

    @pytest.fixture(autouse=True)
    def user_login(self):
        self.login = LoginPage(self.selenium_abstract_driver_provider.get())
