from typing import Dict
from Client.client_requests.IProvideRequestHeader import IProvideRequestHeader
from Project_Requests.config.EspoConfigHolder import EspoConfigHolder
from Client.client_requests.ApiRequestBuilder import ApiRequestBuilder
from Client.client_requests.IApiClient import IApiClient
from Client.client_requests.api.IApiRequest import IApiRequest
from Client.client_requests.api.IApiResponse import IApiResponse


class ServiceKeywords(IProvideRequestHeader):
    def __init__(self, api_client: IApiClient):
        self.login = EspoConfigHolder.get_instance().username
        self.password = EspoConfigHolder.get_instance().password
        self.api_client = api_client

    def execute_request(self, request: IApiRequest) -> IApiResponse:
        return self.api_client.execute(request)

    def provide_request_header(self) -> Dict[str, str]:
        headers = {
            "Authorization": ApiRequestBuilder.basic_auth(self.login, self.password),
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        return headers
