from Client.client_playwright_api.IPlaywrightApi import IPlaywrightApi
from Client.client_playwright_api.PlaywrightApiRequestBuilder import PlaywrightApiRequestBuilder
from Reporter.allure_reporter.allure_report import AllureReporter

from Project_Playwright_Api.api_espo_keywords.ServiceKeywords import ServiceKeywords
from Project_Playwright_Api.api_espo_keywords.model.Account import Account
from Project_Playwright_Api.api_espo_keywords.model.AccountList import AccountList
from Project_Playwright_Api.config.PetStoreConfigHolder import PetStoreConfigHolder

AllureReport = AllureReporter()


class AccountKeywords(ServiceKeywords):
    SLASH = "/"

    def __init__(self, client: IPlaywrightApi):
        super().__init__(client)
        cfg = PetStoreConfigHolder.get_instance()
        self.LOGIN = cfg.username
        self.PASSWORD = cfg.password
        self.ACC_URL = cfg.base_url
        self.USER = cfg.user_endpoint

    # GET - Get all user details
    def get_user_details(self) -> AccountList:
        builder = PlaywrightApiRequestBuilder(self.client.playwright).add_basic_authorisation(self.LOGIN,
                                                                                              self.PASSWORD)
        request = builder.build(self.ACC_URL,method="GET")
        AllureReport.attach_request("Get All Accounts Request", request)
        response = self.client.get(request, self.ACC_URL)
        return response.payload


    # POST - Create account
    def create_account(self, account: Account) -> Account:
        account_payload = {
            "name": account.get_name(),
            "emailAddress": account.get_email_address(),
            "phoneNumber": account.get_phone_number(),
            "website": account.get_website(),
        }
        builder = (
            PlaywrightApiRequestBuilder(self.client.playwright)
            .add_basic_authorisation(self.LOGIN, self.PASSWORD)
            .with_payload("application/json", account_payload)
        )
        request = builder.build(self.ACC_URL,method="POST")
        AllureReport.attach_request("Create Account Request", request)
        response = self.client.post(request, self.ACC_URL)
        AllureReport.attach_response("Post Account Response", response.code)
        return response.payload


    # DELETE - Delete account by username
    def delete_account(self, account: Account):
        builder = PlaywrightApiRequestBuilder(self.client.playwright).add_basic_authorisation(self.LOGIN, self.PASSWORD)
        request = builder.build(self.ACC_URL,method="POST")
        AllureReport.attach_request("Delete Account Request", request)
        response = self.client.delete(request, f"{self.ACC_URL}{self.SLASH}{account.id}")
        AllureReport.attach_response("Delete Account Response", response.code)
        return response.code


    # PUT - Edit account
    def edit_account(self, account: Account) -> Account:
        account_payload = {
            "name": account.get_name(),
            "emailAddress": account.get_email_address(),
            "phoneNumber": account.get_phone_number(),
            "website": account.get_website(),
        }
        builder = (
            PlaywrightApiRequestBuilder(self.client.playwright)
            .add_basic_authorisation(self.LOGIN, self.PASSWORD)
            .with_payload("application/json", account_payload)
        )
        request = builder.build(self.ACC_URL,method="POST")
        AllureReport.attach_request("Edit Account Request", request)
        response = self.client.put(request, f"{self.ACC_URL}{self.SLASH}{account.id}")
        AllureReport.attach_response("Edit Account Response", response.code)
        return response.payload


    # PATCH - Edit account (partial update)
    def edit_account_patch(self, account: Account) -> Account:
        builder = PlaywrightApiRequestBuilder(self.client.playwright).add_basic_authorisation(self.LOGIN, self.PASSWORD)
        request = builder.build(self.ACC_URL,method="POST")
        response = self.client.patch(request, f"{self.ACC_URL}{self.SLASH}{account.id}")
        return response.payload
