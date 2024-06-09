from Client.client_requests.IApiClient import IApiClient
from Client.client_requests.api.IApiRequest import IApiRequest
from Client.client_requests.api.IApiResponse import IApiResponse

from Project_Requests.config.EspoConfig import EspoConfig
from Project_Requests.config.EspoConfigHolder import EspoConfigHolder
from Project_Requests.keywords.ServiceKeywords import ServiceKeywords
from Client.client_requests.api.ApiUtil import ApiUtil
from Project_Requests.keywords.model.Account import Account
from Project_Requests.keywords.model.AccountList import AccountList
from Client.client_requests.ApiRequestBuilder import ApiRequestBuilder


class AccountKeywords(ServiceKeywords, ApiRequestBuilder):

    def __init__(self, api_client_impl: IApiClient):
        super().__init__(api_client_impl)
        self.EspoConfig = EspoConfig()
        self.acc_url = EspoConfigHolder.get_instance().acc_url

    def create_account(self, account: Account) -> Account:
        account = {
            "name": account.get_name(),
            "emailAddress": account.get_email_address(),
            "phoneNumber": account.get_phone_number(),
            "website": account.get_website()
        }
        print("Payload being sent:", account)
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(self.acc_url)
            .post(account)
            .build()
        )
        response = self.execute_request(request)
        print("Response Code:", response.get_status_code())
        print('ERROR:', ApiUtil.from_json(response.get_payload()))
        return response.get_status_code()

    def delete_account(self, account_id: str) -> IApiResponse:
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(f"{self.acc_url}/{account_id}")
            .delete()
            .build()
        )
        response = self.execute_request(request)
        print("Response Code:", response.get_status_code())
        return response

    def get_all_accounts(self) -> AccountList:
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(self.acc_url)
            .get()
            .build()
        )

        response = self.execute_request(request)
        print("Response Code:", response.get_status_code())
        print(ApiUtil.from_json(response.get_payload()))
        return response.get_status_code()

    def edit_account(self, account: Account) -> Account:
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(f"{self.acc_url}/{account.id}")
            .put(account)
            .build()
        )
        response = self.execute_request(request)
        return ApiUtil.from_json(response.get_payload(), Account)
