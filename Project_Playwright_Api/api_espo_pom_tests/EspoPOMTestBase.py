from Client.client_playwright_api.PlaywrightApiImpl import PlaywrightApiImpl


class EspoTestBase:
    def __init__(self):
        # Initialize Playwright API client
        self.api_client = PlaywrightApiImpl()
