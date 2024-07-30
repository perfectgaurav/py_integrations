import os
from Core.utilities.CSVutil import CSVutil
from Core.utilities.validate import BaseValidator


class TestDataProvider(CSVutil, BaseValidator):
    USER_DIRECTORY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    FILE_NAME = "CsvWikiData.csv"
    DATA_FILE = os.path.join(USER_DIRECTORY, 'project_wikipedia_data', FILE_NAME)

    def credentials(self, method_name):
        data = None
        try:
            self.log_result(True, info_log=f'Reading CSV file for test: {method_name}')
            csv_data = self.reader(
                method_name, ',', TestDataProvider.DATA_FILE
            )
            filtered_data = [tuple([value for value in sublist if value]) for sublist in csv_data]
            data = [item for item in filtered_data if len(item) >= 1]
        except Exception as e:
            self.log_result(False, error_log=f'Exception raised: {e}')
            raise Exception(e)
        return data
