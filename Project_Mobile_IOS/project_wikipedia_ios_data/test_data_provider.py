import os
from Core.utilities.CSVutil import CSVutil


class TestDataProvider(CSVutil):
    USER_DIRECTORY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    FILE_NAME = "CsvWikiData.csv"
    DATA_FILE = os.path.join(USER_DIRECTORY, 'project_wikipedia_ios_data', FILE_NAME)

    def credentials(self, method_name):
        data = None
        try:
            csv_data = self.reader(
                method_name, ',', TestDataProvider.DATA_FILE
            )
            filtered_data = [tuple([value for value in sublist if value]) for sublist in csv_data]
            data = [item for item in filtered_data if len(item) >= 1]
        except Exception as e:
            raise Exception(e)
        return data
