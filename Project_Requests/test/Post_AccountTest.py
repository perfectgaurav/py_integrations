from Client.client_requests.api.IApiRequest import IApiRequest
from Project_Requests.test.EspoTestBase import EspoTestBase
from Client.client_requests.api.IApiResponse import IApiResponse

class CreateAccountTest(EspoTestBase):
    EspoTestBase = EspoTestBase()
    headers = EspoTestBase.get_auth_header()

    try:
        account_data = {
            "name": "Gaurav",
            "emailAddress": "example@example.com",
            "phoneNumber": "1234567890",
            "website": "http://example.com"
        }

        # Make the POST request using IApiRequest
        request = IApiRequest(
            method='POST',
            url=EspoTestBase.config.acc_url,
            headers=headers
        )

        # Assuming execute_request returns an IApiResponse object
        response = EspoTestBase.execute_request(request, payload=account_data)

        # Print response payload
        print("Response:", response.get_payload())

        # Assert that the status code is 200
        assert response.get_status_code() == 200

    finally:
        # Print response status code
        print("Response Status Code:", response.get_status_code())
