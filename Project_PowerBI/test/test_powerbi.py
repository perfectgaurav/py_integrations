import pytest
from Core.utilities.file_reader import read_file
from Project_Selenium.page_objects.social_media import SocialMediaPage
from Project_Selenium.test.base_class import BaseClass


class TestPowerBi(BaseClass):

    # Define a setup fixture that runs before each test
    @pytest.fixture(autouse=True)
    def setup(self, request):
        # Instantiate SocialMediaPage with the request object
        self.social_media_test = SocialMediaPage(request)

    input_data = read_file('Project_PowerBI\\Data\\query_input.json')
    database_type = input_data['dbType']
    data = input_data['Query']

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_social_media_impressions(self, database_connection):
        # Call methods to validate different social media impressions
        self.social_media_test.validate_instagram_comments_impressions(database_connection,
                                                                       self.data['instagram_comments_impressions'])
