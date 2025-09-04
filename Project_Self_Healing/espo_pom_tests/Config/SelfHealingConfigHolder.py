from Project_Self_Healing.espo_pom_tests.Config.SelfHealingConfig import SelfHealingConfig


class SelfHealingConfigHolder:
    _instance = None

    @staticmethod
    def get_instance():
        if SelfHealingConfigHolder._instance is None:
            SelfHealingConfigHolder._instance = SelfHealingConfig()
        return SelfHealingConfigHolder._instance
