from Client.client_playwright_api.IPlaywrightApi import IPlaywrightApi

from Project_Playwright_Api.config.PetStoreConfigHolder import PetStoreConfigHolder


class ServiceKeywords:
    def __init__(self, client: IPlaywrightApi):
        self.client = client
        cfg = PetStoreConfigHolder.get_instance()
        self.LOGIN = cfg.username
        self.PASSWORD = cfg.password
        self.ACC_URL = cfg.base_url

    def add_authorisation_for_all_requests(self):
        self.client.set_authentication_for_all("admin", "76388479")
        return self

    def set_base_url_for_requests(self):
        self.client.set_base_url("https://nagarro.espocloud.com/api/v1/Account")
