from Project_Mfa_Duo.mfa_duo_tests.config.config import config


class configholder:
    _instance = None

    @staticmethod
    def get_instance():
        if configholder._instance is None:
            configholder._instance = config()
        return configholder._instance
