from Project_Playwright_Api.config.PetstoreConfig import PetstoreConfig


class PetStoreConfigHolder:
    _instance = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = PetstoreConfig()
        return cls._instance
