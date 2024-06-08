from Client.client_requests.api.IApiRequest import IApiRequest
from Project_Requests.config.EspoConfigHolder import EspoConfigHolder
from Project_Requests.test.EspoTestBase import EspoTestBase


class GetAccountsTest(EspoTestBase):
    EspoTestBase = EspoTestBase()
    headers = EspoTestBase.get_auth_header()

    try:
        method = 'GET'
        request = IApiRequest(
            method=method,
            url=EspoConfigHolder.get_instance().acc_url,
            headers=headers
        )
        response = EspoTestBase.execute_request(request)
        print("Response is generated")
        print(response.get_payload())
        assert response.get_status_code() == 200
    finally:
        print(response.get_status_code())
