from Client.client_playwright_api.IPlaywrightApi import IPlaywrightApi
from Client.client_playwright_api.PlaywrightApiRequestBuilder import PlaywrightApiRequestBuilder
from pydantic_core import from_json

from Project_Playwright_Api.api_espo_keywords.ServiceKeywords import ServiceKeywords
from Project_Playwright_Api.api_espo_keywords.model.Account import Account
from Project_Playwright_Api.api_espo_keywords.model.AccountList import AccountList
from Project_Playwright_Api.config.PetStoreConfigHolder import PetStoreConfigHolder


class AccountKeywords(ServiceKeywords):
    SLASH = "/"

    def __init__(self, client: IPlaywrightApi):
        super().__init__(client)
        cfg = PetStoreConfigHolder.get_instance()
        self.LOGIN = cfg.username
        self.PASSWORD = cfg.password
        self.ACC_URL = cfg.base_url
        self.USER = cfg.user_endpoint

    # POST - Create account
    def create_account(self, account: Account) -> Account:
        builder = (
            PlaywrightApiRequestBuilder()
            .add_basic_authorisation(self.LOGIN, self.PASSWORD)
            .with_payload("application/json", account.__dict__)
        )
        request = builder.build()
        response = self.client.post(request, self.ACC_URL, builder.get_request_options())
        return from_json(response.get_payload(), Account)

    # GET - Get all user details
    def get_user_details(self) -> AccountList:
        request = PlaywrightApiRequestBuilder().add_basic_authorisation(self.LOGIN, self.PASSWORD).build()
        response = self.client.get(request, self.ACC_URL)
        return from_json(response.get_payload(), AccountList)

    # DELETE - Delete account by username
    def delete_account(self, account: Account):
        request = PlaywrightApiRequestBuilder().add_basic_authorisation(self.LOGIN, self.PASSWORD).build()
        return self.client.delete(request, f"{self.ACC_URL}{self.SLASH}{account.id}")

    # PUT - Edit account
    def edit_account(self, account: Account) -> Account:
        builder = (
            PlaywrightApiRequestBuilder()
            .add_basic_authorisation(self.LOGIN, self.PASSWORD)
            .with_payload("application/json", account.__dict__)
        )
        request = builder.build()
        response = self.client.put(request, f"{self.ACC_URL}{self.SLASH}{account.id}", builder.get_request_options())
        return from_json(response.get_payload(), Account)

    # PATCH - Edit account (partial update)
    def edit_account_patch(self, account: Account) -> Account:
        builder = (
            PlaywrightApiRequestBuilder()
            .add_basic_authorisation(self.LOGIN, self.PASSWORD)
            .with_payload("application/json", account.__dict__)
        )
        request = builder.build()
        response = self.client.patch(request, f"{self.ACC_URL}{self.SLASH}{account.id}", builder.get_request_options())
        return from_json(response.get_payload(), Account)
