from typing import Dict
from Client.client_requests.IProvideRequestHeader import IProvideRequestHeader
from Project_Requests.config.EspoConfigHolder import EspoConfigHolder
from Client.client_requests.ApiRequestBuilder import ApiRequestBuilder
from Client.client_requests.IApiClient import IApiClient
from Client.client_requests.api.IApiRequest import IApiRequest
from Client.client_requests.api.IApiResponse import IApiResponse


class ServiceKeywords(IProvideRequestHeader):
    def __init__(self, api_client: IApiClient):

        self.login = EspoConfigHolder.get_instance().username()
        self.password = EspoConfigHolder.get_instance().password()
        self.acc_url = EspoConfigHolder.get_instance().acc_url()
        self.api_client = api_client

    def execute_request(self, request: IApiRequest) -> IApiResponse:
        return self.api_client.execute(request)

    def provide_request_header(self) -> Dict[str, str]:
        """These are the basic headers used for all interactions with the API."""
        headers = {"Authorization": ApiRequestBuilder.basic_auth(self.login, self.password)}
        return headers
