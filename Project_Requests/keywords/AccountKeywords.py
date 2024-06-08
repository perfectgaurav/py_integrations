from Client.client_requests.IApiClient import IApiClient
from Client.client_requests.api.IApiResponse import IApiResponse

from Project_Requests.config.EspoConfig import EspoConfig
from Project_Requests.config.EspoConfigHolder import EspoConfigHolder
from Project_Requests.keywords.ServiceKeywords import ServiceKeywords
from Client.client_requests.api.ApiUtil import ApiUtil
from Project_Requests.keywords.model.Account import Account
from Project_Requests.keywords.model.AccountList import AccountList
from Client.client_requests.ApiRequestBuilder import ApiRequestBuilder


class AccountKeywords(ServiceKeywords):

    def __init__(self, api_client_impl: IApiClient):
        super().__init__(api_client_impl)
        self.EspoConfig = EspoConfig()
        self.acc_url = EspoConfigHolder.get_instance().acc_url()

    def create_account(self, account: Account) -> Account:
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(self.acc_url)
            .post(account)
            .build()
        )
        response = self.execute_request(request)
        return ApiUtil.from_json(response.get_payload(), Account)

    def delete_account(self, account: Account) -> IApiResponse:
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(f"{self.acc_url}/{account.id}")
            .delete()
            .build()
        )
        return self.execute_request(request)

    def get_all_accounts(self) -> AccountList:
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(self.acc_url)
            .get()
            .build()
        )
        response = self.execute_request(request)
        return ApiUtil.from_json(response.get_payload(), AccountList)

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
