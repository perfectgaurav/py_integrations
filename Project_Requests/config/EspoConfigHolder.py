from Project_Requests.config.EspoConfig import EspoConfig


class EspoConfigHolder:
    _instance = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = EspoConfig()
        return cls._instance
