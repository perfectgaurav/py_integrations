from Client.client_api.ApiClientImpl import ApiClientImpl


class EspoTestBase:
    def __init__(self):
        self.api_client = ApiClientImpl()
