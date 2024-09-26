from Project_Selenium.espo_pom_tests.Config.EspoConfig import EspoConfig
from Project_Salesforce.salesforce_tests.Config.SalesforceConfig import SalesforceConfig


class SalesforceConfigHolder:
    _instance = None

    @staticmethod
    def get_instance():
        if SalesforceConfigHolder._instance is None:
            SalesforceConfigHolder._instance = SalesforceConfig()
        return SalesforceConfigHolder._instance
