from Client.client_requests.ApiClientImpl import ApiClientImpl
from Project_Requests.keywords.AccountKeywords import AccountKeywords
from Project_Requests.test.EspoTestBase import EspoTestBase


class DeleteAccountTest(EspoTestBase):
    account_id = "account_id_to_delete"
    api_client = ApiClientImpl()
    account_keywords = AccountKeywords(api_client)
    response = account_keywords.delete_account(account_id)
    assert response.get_status_code() == 200
    print("Response Code:", response.get_status_code())
