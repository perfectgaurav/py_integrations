from Project_Mfa.mfa_tests.Config.Config import Config


class ConfigHolder:
    _instance = None

    @staticmethod
    def get_instance():
        if ConfigHolder._instance is None:
            ConfigHolder._instance = Config()
        return ConfigHolder._instance
