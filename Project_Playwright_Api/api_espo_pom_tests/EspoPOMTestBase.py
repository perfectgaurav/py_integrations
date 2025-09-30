from Client.client_playwright.PlaywrightApiDriverFactory import PlaywrightApiDriverFactory
from Client.client_playwright_api.PlaywrightApiImpl import PlaywrightApiImpl


class EspoTestBase:
    def __init__(self):
        self.playwright = PlaywrightApiDriverFactory.start()
        self.api_client = PlaywrightApiImpl(self.playwright)

    def cleanup(self):
        PlaywrightApiDriverFactory.stop()
