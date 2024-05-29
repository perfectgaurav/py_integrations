import pytest
import allure
import time
from Core.utilities.file_reader import pandas_excel_data, read_file
from Core.utilities.validate import assert_equals
from Project_PowerBI.page_objects.loginPage import LoginPage
from Project_PowerBI.test.base_class import BaseClass


# Decorator to log step duration in Allure report
def allure_step_logger(step_name):
    def wrapper(func):
        def wrapped_func(*args, **kwargs):
            with allure.step(step_name):
                start_time = time.time()
                result = func(*args, **kwargs)
                end_time = time.time()
                duration = end_time - start_time
                allure.attach(
                    name=f"{step_name} Duration",
                    body=f"{duration:.2f} seconds",
                    attachment_type=allure.attachment_type.TEXT
                )
                return result

        return wrapped_func

    return wrapper


class TestSelenium(BaseClass):

    # Define a setup fixture that runs before each test
    @pytest.fixture(autouse=True)
    def setup(self, request):
        # Instantiate SocialMediaPage with the request object
        self.login_page_test = LoginPage(request, "chrome")

    data = read_file('Project_PowerBI\\data\\data.json')
    input_data = pandas_excel_data('Project_PowerBI\\data\\test_data.xlsx')

    @allure_step_logger("Test: Search and Edit Data")
    def test_search_edit_data(self):
        @allure_step_logger("Step 1: Login to Espocrm")
        def step1():
            self.login_page_test.login_espocrm(username=self.input_data['username'],
                                               password=self.input_data['password'])

        @allure_step_logger("Step 2: Search Account Name")
        def step2():
            self.login_page_test.search_account_name(self.input_data['search_data'])
            assert_equals(actual=self.login_page_test.fetch_account_name(),
                          expected=self.data['search_data'], error_msg="Test case failed.")

        @allure_step_logger("Step 3: Click on Edit")
        def step3():
            self.login_page_test.click_on_edit()

        @allure_step_logger("Step 4: Fill Billing Address")
        def step4():
            self.login_page_test.overview_billing_address_filled(billing_address=self.data['billing_address'])

        @allure_step_logger("Step 5: Fill Phone Number")
        def step5():
            self.login_page_test.overview_phone_filled(phone=self.data['phone'])

        @allure_step_logger("Step 6: Fill Website")
        def step6():
            self.login_page_test.overview_website_filled(website=self.data['website'])

        @allure_step_logger("Step 7: Click Save")
        def step7():
            self.login_page_test.click_save()

        @allure_step_logger("Step 8: Verify Billing Address")
        def step8():
            assert_equals(actual=self.login_page_test.get_overviewed_displayed_billing_address(),
                          expected=self.data['billing_address'], error_msg="Test case failed.")

        @allure_step_logger("Step 9: Close Client")
        def step9():
            self.client.close()

        # Execute steps
        step1()
        step2()
        step3()
        step4()
        step5()
        step6()
        step7()
        step8()
        step9()

    # def test_edit_data(self):
    #     self.login_page_test.login_espocrm(username=self.input_data['username'],
    #                                        password=self.input_data['password'])
    #     self.login_page_test.search_account_name(self.input_data['search_data'])
    #     self.login_page_test.click_on_edit()
    #     self.login_page_test.overview_billing_address_filled(billing_address=self.data['billing_address'])
    #     self.login_page_test.overview_phone_filled(phone=self.data['phone'])
    #     self.login_page_test.overview_website_filled(website=self.data['website'])
    #     self.login_page_test.click_save()
    #
    #     assert_equals(actual=self.login_page_test.get_overviewed_displayed_billing_address(), expected=self.data['billing_address'], error_msg="Test case failed.")
