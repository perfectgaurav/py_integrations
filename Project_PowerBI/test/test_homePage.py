import pytest
from Project_Selenium.page_objects.homePage import HomePage
from Project_Selenium.test.base_class import BaseClass


class TestSelenium(BaseClass):

    # Define a setup fixture that runs before each test
    @pytest.fixture(autouse=True)
    def setup(self, request):
        # Instantiate SocialMediaPage with the request object
        self.home_page_test = HomePage(request)

    def test_selenium_data(self):
        self.client.open()
        self.home_page_test.add_calender()
        self.client.close()
