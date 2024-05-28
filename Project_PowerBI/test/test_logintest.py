import pytest
from Core.utilities.file_reader import read_file, pandas_excel_data
from Project_PowerBI.page_objects.social_media import SocialMediaPage
from Project_PowerBI.page_objects.loginPage import LoginPage
from Project_PowerBI.test.base_class import BaseClass


class TestSelenium(BaseClass):

    # Define a setup fixture that runs before each test
    @pytest.fixture(autouse=True)
    def setup(self, request):
        # Instantiate SocialMediaPage with the request object
        self.login_page_test = LoginPage(request)

    input_data = pandas_excel_data('Project_PowerBI\\data\\test_data.xlsx')

    def test_selenium_data(self):
        for i in range(len(self.input_data)):
            self.client.open()
            self.login_page_test.login_espocrm(username=self.input_data['username'][i],
                                               password=self.input_data['password'][i])
        self.client.close()
