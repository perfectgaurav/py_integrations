import json
import os

from Core.utilities.validate import BaseValidator


class JsonTestProvider(BaseValidator):
    USER_DIRECTORY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    FILE_NAME = "JsonDataFile.json"
    DATA_FILE = os.path.join(USER_DIRECTORY, 'espo_data', FILE_NAME)

    def credentials(self, method_name):
        data = None
        try:
            self.log_result(True, info_log=f'Reading JSON file for test: {method_name}')
            with open(JsonTestProvider.DATA_FILE, 'r') as file:
                jsonData = json.load(file)
                dataForJson = jsonData.get(method_name, [])
                dataArray = dataForJson if isinstance(dataForJson, list) else [dataForJson]
                data = [[value for value in testData.values()] for testData in dataArray]
        except IOError as e:
            self.log_result(False, error_log=f'Exception raised: {e}')
            raise IOError(e)
        return data
