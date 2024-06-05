import pytest
from Client.client_selenium.SeleniumAbstractDriverProvider import SeleniumAbstractDriverProvider
from Project_Selenium.Page_objects.LoginPage import LoginPage
from Project_Selenium.Test.EspoPOMTestBase import EspoPOMTestBase


class LoginTest(EspoPOMTestBase):
    EspoPOMTestBase = EspoPOMTestBase()
    EspoPOMTestBase.before_method()

    def __init__(self):
        super().__init__()
        self.login = LoginPage(self)
        self.selenium_abstract_driver_provider=SeleniumAbstractDriverProvider(self)

    @pytest.mark.parametrize("username, password, pagetitle")
    def test_verify_login(self, username, password, pagetitle):
        self.before_method()
        self.login.login_to_espo("admin", "nagarro@123")
        # assert_equals(self.login.get_page_title(), pagetitle)



    @pytest.fixture(autouse=True)
    def user_login(self):
        self.login = LoginPage(self.selenium_abstract_driver_provider.get())
