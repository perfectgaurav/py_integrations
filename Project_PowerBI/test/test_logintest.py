import pytest
from Core.utilities.file_reader import pandas_excel_data, read_file
from Core.utilities.validate import assert_equals

from Project_PowerBI.page_objects.loginPage import LoginPage
from Project_PowerBI.test.base_class import BaseClass


class TestSelenium(BaseClass):


    # Define a setup fixture that runs before each test
    @pytest.fixture(autouse=True)
    def setup(self, request):
        # Instantiate SocialMediaPage with the request object
        self.login_page_test = LoginPage(request, "chrome")

    data = read_file('Project_PowerBI\\data\\data.json')
    input_data = pandas_excel_data('Project_PowerBI\\data\\test_data.xlsx')

    def test_search_data(self):

        self.login_page_test.login_espocrm(username=self.input_data['username'],
                                           password=self.input_data['password'])

        self.login_page_test.search_account_name(self.input_data['search_data'])
        assert_equals(actual=self.login_page_test.fetch_account_name(), expected=self.data['search_data'], error_msg="Test case failed.")
        # self.log_result(result, error_log="Mona Mary does not found.")

