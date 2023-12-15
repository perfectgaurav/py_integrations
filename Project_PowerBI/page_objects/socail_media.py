from Client.client_relational_database.validators.base_validator import BaseValidator
from Client.client_selenium.get_locator import GetLocator
from Core.Util.validate import assert_equals
from Project_PowerBI.test.base_class import BaseClass


def convert_string_numbers_to_int(numbers_string):
    numbers_without_commas = numbers_string.replace(',', '')
    return int(numbers_without_commas)


class SocialMediaPage(BaseValidator):
    client = BaseClass().client
    locator = GetLocator(BaseClass().locator_xml)

    def instagram_comments_impressions(self):
        locator_type, locator = self.locator.get_locator_info("instagram_comments")
        return self.client.get_text(locator_type, locator)

    def instagram_story_opens_impressions(self):
        locator_type, locator = self.locator.get_locator_info("instagram_story_opens")
        return self.client.get_text(locator_type, locator)

    def facebook_post_engagements_impressions(self):
        locator_type, locator = self.locator.get_locator_info("facebook_post_engagements")
        return self.client.get_text(locator_type, locator)

    def instagram_likes_impressions(self):
        locator_type, locator = self.locator.get_locator_info("instagram_likes")
        return self.client.get_text(locator_type, locator)

    def twitter_total_engagements_impressions(self):
        locator_type, locator = self.locator.get_locator_info("twitter_total_engagements")
        return self.client.get_text(locator_type, locator)

    def facebook_videos_views_impressions(self):
        locator_type, locator = self.locator.get_locator_info("facebook_videos_views")
        return self.client.get_text(locator_type, locator)

    def facebook_total_impressions(self):
        locator_type, locator = self.locator.get_locator_info("fbTotalImpressions")
        return self.client.get_attribute_value(locator_type, locator, 'aria-label')

    def twitter_total_impressions(self):
        locator_type, locator = self.locator.get_locator_info("twtrTotalImpressions")
        return self.client.get_attribute_value(locator_type, locator, 'aria-label')

    def instagram_total_impressions(self):
        locator_type, locator = self.locator.get_locator_info("instaTotalImpressions")
        return self.client.get_attribute_value(locator_type, locator, 'aria-label')

    def validate_instagram_total_impressions(self, database_obj, query):
        impressions_view_expected = database_obj.get_record(query)
        impressions_view_actual = convert_string_numbers_to_int(self.instagram_total_impressions())
        result = assert_equals(impressions_view_actual, impressions_view_expected[0],
                               f"Reports Validation Failed")
        self.log_result(result=result,
                        expected=impressions_view_expected[0],
                        actual=impressions_view_actual,
                        error_log=f"Instagram Total Impressions Validation unsuccessful")

    def validate_twitter_total_impressions(self, database_obj, query):
        impressions_view_expected = database_obj.get_record(query)
        impressions_view_actual = convert_string_numbers_to_int(self.twitter_total_impressions())
        result = assert_equals(impressions_view_actual, impressions_view_expected[0],
                               f"Reports Validation Failed")
        self.log_result(result=result,
                        expected=impressions_view_expected[0],
                        actual=impressions_view_actual,
                        error_log=f"Twitter Total Impressions Validation unsuccessful")

    def validate_facebook_total_impressions(self, database_obj, query):
        impressions_view_expected = database_obj.get_record(query)
        impressions_view_actual = convert_string_numbers_to_int(self.facebook_total_impressions())
        result = assert_equals(impressions_view_actual, impressions_view_expected[0],
                               f"Reports Validation Failed")
        self.log_result(result=result,
                        expected=impressions_view_expected[0],
                        actual=impressions_view_actual,
                        error_log=f"Facebook Total ImpressionsValidation unsuccessful")

    def validate_instagram_comments_impressions(self, database_obj, query):
        impressions_view_expected = database_obj.get_record(query)
        impressions_view_actual = convert_string_numbers_to_int(self.instagram_comments_impressions())
        result = assert_equals(impressions_view_actual, impressions_view_expected[0],
                               f"Reports Validation Failed")
        self.log_result(result=result,
                        expected=impressions_view_expected[0],
                        actual=impressions_view_actual,
                        error_log=f"Instagram Comments Impressions Validation unsuccessful")

    def validate_instagram_story_opens_impressions(self, database_obj, query):
        impressions_view_expected = database_obj.get_record(query)
        impressions_view_actual = convert_string_numbers_to_int(self.instagram_story_opens_impressions())
        result = assert_equals(impressions_view_actual, impressions_view_expected[0],
                               f"Reports Validation Failed")
        self.log_result(result=result,
                        expected=impressions_view_expected[0],
                        actual=impressions_view_actual,
                        error_log=f"Instagram Story Opens Impressions Validation unsuccessful")

    def validate_facebook_post_engagements_impressions(self, database_obj, query):
        impressions_view_expected = database_obj.get_record(query)
        impressions_view_actual = convert_string_numbers_to_int(self.facebook_post_engagements_impressions())
        result = assert_equals(impressions_view_actual, impressions_view_expected[0],
                               f"Reports Validation Failed")
        self.log_result(result=result,
                        expected=impressions_view_expected[0],
                        actual=impressions_view_actual,
                        error_log=f"Facebook Post Engagements Impressions Validation unsuccessful")

    def validate_instagram_likes_impressions(self, database_obj, query):
        impressions_view_expected = database_obj.get_record(query)
        impressions_view_actual = convert_string_numbers_to_int(self.instagram_likes_impressions())
        result = assert_equals(impressions_view_actual, impressions_view_expected[0],
                               f"Reports Validation Failed")
        self.log_result(result=result,
                        expected=impressions_view_expected[0],
                        actual=impressions_view_actual,
                        error_log=f"Instagram Likes Impressions Validation unsuccessful")

    def validate_twitter_total_engagements_impressions(self, database_obj, query):
        impressions_view_expected = database_obj.get_record(query)
        impressions_view_actual = convert_string_numbers_to_int(self.twitter_total_engagements_impressions())
        result = assert_equals(impressions_view_actual, impressions_view_expected[0],
                               f"Reports Validation Failed")
        self.log_result(result=result,
                        expected=impressions_view_expected[0],
                        actual=impressions_view_actual,
                        error_log=f"Twitter Total Engagements Impressions Validation unsuccessful")

    def validate_facebook_videos_views_impressions(self, database_obj, query):
        impressions_view_expected = database_obj.get_record(query)
        impressions_view_actual = convert_string_numbers_to_int(self.facebook_videos_views_impressions())
        result = assert_equals(impressions_view_actual, impressions_view_expected[0],
                               f"Reports Validation Failed")
        self.log_result(result=result,
                        expected=impressions_view_expected[0],
                        actual=impressions_view_actual,
                        error_log=f"Facebook Videos Views Impressions Validation unsuccessful")
