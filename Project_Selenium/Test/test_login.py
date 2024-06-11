import pytest
from Core.utilities.validate import assert_equals

from Project_Selenium.Page_objects.LoginPage import LoginPage
from Project_Selenium.Test.EspoPOMTestBase import EspoPOMTestBase


class LoginTest(EspoPOMTestBase):
    def __init__(self):
        super().__init__()

    EspoPOMTestBase = EspoPOMTestBase()
    selenium_abstract_driver = EspoPOMTestBase.before_method()
    login = LoginPage(selenium_abstract_driver)
    login.login_to_espo("nagarro", "nagarro@123")
    EspoPOMTestBase.after_method()

    # def login_test(self):
    #     self.before_method()
    #     login = LoginPage(self.web_driver)
    #     login.login_to_espo('username', 'password')
    #     assert login.is_logged_in, "Login failed"

    # self.selenium_abstract_driver_provider=SeleniumAbstractDriverProvider(self)

    # @pytest.mark.parametrize("username, password, pagetitle")
    # def test_verify_login(self, username, password, pagetitle):
    #     self.before_method()
    # login.login_to_espo("admin", "nagarro@123")
    # assert_equals(login.get_page_title(), pagetitle)

    # @pytest.fixture(autouse=True)
    # def user_login(self):
    #     self.login = LoginPage(self.selenium_abstract_driver_provider.get())


