from Client.client_requests.ApiClientImpl import ApiClientImpl

from Project_Requests.config.EspoConfig import EspoConfig


class EspoTestBase:
    def __init__(self):
        self.api_client = ApiClientImpl()
        self.config = EspoConfig()

    def execute_request(self, request, payload=None):
        return self.api_client.execute(request)

    def get_auth_header(self):
        import base64
        credentials = f"{self.config.username}:{self.config.password}"
        encoded_credentials = base64.b64encode(credentials.encode('utf-8')).decode('utf-8')
        return {"Authorization": f"Basic {encoded_credentials}"}
