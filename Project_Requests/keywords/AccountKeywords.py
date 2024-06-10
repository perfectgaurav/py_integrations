from Client.client_requests.IApiClient import IApiClient
from Client.client_requests.api.ApiUtil import ApiUtil
from Client.client_requests.api.IApiResponse import IApiResponse
from Project_Requests.config.EspoConfig import EspoConfig
from Project_Requests.config.EspoConfigHolder import EspoConfigHolder
from Project_Requests.keywords.ServiceKeywords import ServiceKeywords
from Project_Requests.keywords.model.Account import Account
from Project_Requests.keywords.model.AccountList import AccountList
from Client.client_requests.ApiRequestBuilder import ApiRequestBuilder


class AccountKeywords(ServiceKeywords):

    def __init__(self, api_client_impl: IApiClient):
        super().__init__(api_client_impl)
        self.EspoConfig = EspoConfig()
        self.acc_url = EspoConfigHolder.get_instance().acc_url

    def get_all_accounts(self) -> IApiResponse:
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(self.acc_url)
            .get()
            .build()
        )
        response = self.execute_request(request)
        return response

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
            .url(self.acc_url)
            .post(account_payload)
            .build()
        )
        response = self.execute_request(request)
        created_account = ApiUtil.from_json(response.get_payload())
        account_id = created_account.get("id")
        account.set_id(account_id)
        return response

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
            .url(f"{self.acc_url}/{account.get_id()}")
            .put(account_payload)
            .build()
        )
        response = self.execute_request(request)
        return response

    def delete_account(self, account: Account)->IApiResponse:
        request = (
            ApiRequestBuilder()
            .with_headers_provided_by(self)
            .url(f"{self.acc_url}/{account.get_id()}")
            .delete()
            .build()
        )
        response = self.execute_request(request)
        print("Response Code:", response.get_status_code())
        return response
