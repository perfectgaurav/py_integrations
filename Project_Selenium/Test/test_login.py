import pytest
from Project_Selenium.Page_objects.LoginPage import LoginPage
from Project_Selenium.Test.EspoPOMTestBase import EspoPOMTestBase


@pytest.fixture()
def setup_teardown():
    base = EspoPOMTestBase()
    base.before_method()
    yield base
    base.after_method()


@pytest.fixture()
def login_page(setup_teardown):
    login_page = LoginPage(setup_teardown.selenium_abstract_driver)
    return login_page


class TestLogin:
    def test_login(self, login_page):
        login_page.login_to_espo('nagarro', 'nagarro@123')
        assert login_page.is_logged_in, "Login failed"

    def test_invalid_login(self, login_page):
        login_page.login_to_espo('wronguser', 'wrongpass')
        assert not login_page.is_logged_in, "Invalid login succeeded unexpectedly"
