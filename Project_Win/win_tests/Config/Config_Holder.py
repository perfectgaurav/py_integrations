from Project_Win.win_tests.Config.Config import Config


class ConfigHolder:
    _instance = None

    @staticmethod
    def get_instance():
        if ConfigHolder._instance is None:
            ConfigHolder._instance = Config()
        return ConfigHolder._instance
