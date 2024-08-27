import json
import os

from Core.utilities.logger_helper import setup_logging


class JsonTestProvider:
    def __init__(self):
        self.logs = setup_logging()

    USER_DIRECTORY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    FILE_NAME = "JsonDataFile.json"
    DATA_FILE = os.path.join(USER_DIRECTORY, 'espo_data', FILE_NAME)

    def credentials(self, method_name):
        data = None
        try:
            self.logs.info(f'Reading JSON file for test: {method_name}')
            with open(JsonTestProvider.DATA_FILE, 'r') as file:
                json_data = json.load(file)
                data_for_json = json_data.get(method_name, [])
                data_array = data_for_json if isinstance(data_for_json, list) else [data_for_json]
                data = [[value for value in testData.values()] for testData in data_array]
        except IOError as e:
            self.logs.error(f'Exception raised: {e}')
            raise IOError(e)
        return data
