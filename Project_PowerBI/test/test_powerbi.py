import pytest
from Core.utilities.file_reader import read_file
from Project_PowerBI.page_objects.social_media import SocialMediaPage
from Project_PowerBI.test.base_class import BaseClass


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

    #     self.social_media_test.validate_instagram_story_opens_impressions(database_connection, self.data[
    #         'instagram_story_opens_impressions'])
    #
    #     self.social_media_test.validate_facebook_post_engagements_impressions(database_connection, self.data[
    #         'facebook_post_engagements_impressions'])
    #
    #     self.social_media_test.validate_instagram_likes_impressions(database_connection,
    #                                                                 self.data['instagram_likes_impressions'])
    #
    #     self.social_media_test.validate_twitter_total_engagements_impressions(database_connection, self.data[
    #         'twitter_total_engagements_impressions'])
    #
    #     self.social_media_test.validate_facebook_videos_views_impressions(database_connection, self.data[
    #         'facebook_videos_views_impressions'])
    #
    # @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    # def test_social_media_total_impressions(self, database_connection):
    #     # Call methods to validate different social media impressions
    #     self.social_media_test.validate_instagram_total_impressions(database_connection,
    #                                                                 self.data['instagram_total_impressions'])
    #
    #     self.social_media_test.validate_facebook_total_impressions(database_connection,
    #                                                                self.data['facebook_total_impressions'])
    #
    #     self.social_media_test.validate_twitter_total_impressions(database_connection,
    #                                                               self.data['twitter_total_impressions'])
