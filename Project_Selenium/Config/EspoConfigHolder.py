class EspoConfig:
    def __init__(self):
        # Initialize configuration parameters
        self.initialize_selenium_grid = False
        self.application_url = "http://example.com"
        self.initiate_browser = "chrome"
        self.application_name = "EspoApp"
        self.grid_url = "http://localhost:4444/wd/hub"

class EspoConfigHolder:
    _instance = None

    @staticmethod
    def get_instance():
        if EspoConfigHolder._instance is None:
            EspoConfigHolder._instance = EspoConfig()
        return EspoConfigHolder._instance

# Usage example:
# espo_config = EspoConfigHolder.get_instance()

