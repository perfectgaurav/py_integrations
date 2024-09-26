import os

from Core.utilities.AutomationFrameworkException import AutomationFrameworkException
from Core.utilities.CSVutil import CSVutil
from Core.utilities.logger_helper import setup_logging


class TestDataProvider(CSVutil):
    def __init__(self):
        self.logs = setup_logging()

    USER_DIRECTORY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    FILE_NAME = "CsvPomData.csv"
    DATA_FILE = os.path.join(USER_DIRECTORY, 'salesforce_data', FILE_NAME)

    def credentials(self, method_name):
        data = None
        try:
            self.logs.info(f'Reading CSV file for test: {method_name}')
            csv_data = self.reader(
                method_name, ',', TestDataProvider.DATA_FILE
            )
            filtered_data = [tuple([value for value in sublist if value]) for sublist in csv_data]
            data = [item for item in filtered_data if len(item) >= 2]
        except Exception as e:
            self.logs.error(f'Exception raised: {e}')
            raise AutomationFrameworkException(f'Exception raised: {e}')
        return data
