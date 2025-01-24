from Project_Selenium.espo_pom_tests.Config.EspoConfig import EspoConfig


class EspoConfigHolder:
    _instance = None

    @staticmethod
    def get_instance():
        if EspoConfigHolder._instance is None:
            EspoConfigHolder._instance = EspoConfig()
        return EspoConfigHolder._instance
