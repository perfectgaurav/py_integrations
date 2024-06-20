from Client.client_requests.IApiClient import IApiClient
from Client.client_requests.api.ApiUtil import ApiUtil
from Client.client_requests.api.IApiResponse import IApiResponse
from Project_Requests.config.EspoConfig import EspoConfig
from Project_Requests.request_espo_keywords.ServiceKeywords import ServiceKeywords
from Project_Requests.request_espo_keywords.model.Account import Account
from Client.client_requests.ApiRequestBuilder import ApiRequestBuilder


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
        response = self.execute_request(request)
        created_account = ApiUtil.from_json(response.get_payload())
        account_id = created_account.get("id")
        account.set_id(account_id)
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
        response = self.execute_request(request)
        return response

    def delete_account(self, account: Account) -> IApiResponse:
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(f"{self.base_url}{self.account_endpoint}/{account.get_id()}")
            .delete()
            .build()
        )
        response = self.execute_request(request)
        return response
