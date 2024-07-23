from Client.client_api.IApiClient import IApiClient
from Client.client_api.api.IApiResponse import IApiResponse
from Reporter.allure_reporter.allure_report import AllureReporter

from Project_API.config.EspoConfig import EspoConfig
from Project_API.api_espo_keywords.ServiceKeywords import ServiceKeywords
from Project_API.api_espo_keywords.model.Account import Account
from Client.client_api.ApiRequestBuilder import ApiRequestBuilder

AllureReport = AllureReporter()


class AccountKeywords(ServiceKeywords):

    def __init__(self, api_client_impl: IApiClient):
        super().__init__(api_client_impl)
        self.config = EspoConfig()
        self.base_url = self.config.base_url
        self.account_endpoint = self.config.endpoints

    def get_all_accounts(self) -> IApiResponse:
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(f"{self.base_url}{self.account_endpoint}")
            .get()
            .build()
        )
        AllureReport.attach_request("Get All Accounts Request", request)
        response = self.execute_request(request)
        return response.get_payload()

    def create_account(self, account: Account) -> IApiResponse:
        account_payload = {
            "name": account.get_name(),
            "emailAddress": account.get_email_address(),
            "phoneNumber": account.get_phone_number(),
            "website": account.get_website(),
        }
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(f"{self.base_url}{self.account_endpoint}")
            .post(account_payload)
            .build()
        )
        AllureReport.attach_request("Create Account Request", request)
        response = self.execute_request(request)
        AllureReport.attach_response("Post Account Response", response.get_status_code())
        return response.get_payload()

    def edit_account(self, account: Account) -> IApiResponse:
        account_payload = {
            "name": account.get_name(),
            "emailAddress": account.get_email_address(),
            "phoneNumber": account.get_phone_number(),
            "website": account.get_website(),
        }
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(f"{self.base_url}{self.account_endpoint}/{account.get_id()}")
            .put(account_payload)
            .build()
        )
        AllureReport.attach_request("Edit Account Request", request)
        response = self.execute_request(request)
        AllureReport.attach_response("Edit Account Response", response.get_status_code())
        return response

    def delete_account(self, account: Account) -> IApiResponse:
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(f"{self.base_url}{self.account_endpoint}/{account.get_id()}")
            .delete()
            .build()
        )
        AllureReport.attach_request("Delete Account Request", request)
        response = self.execute_request(request)
        AllureReport.attach_response("Delete Account Response", response.get_status_code())
        return response
