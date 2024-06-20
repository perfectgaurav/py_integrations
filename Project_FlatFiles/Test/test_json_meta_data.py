import inspect

import jsonpath_ng
import pytest
from Client.client_flatfile.validators.data_validator import FlatFileValidator
from Client.client_flatfile.validators.json_meta_data_validator import JsonMetaDataValidator
from Core.utilities.file_reader import read_file, get_absolute
from Project_FlatFiles.Test.base_class import BaseClass
from Core.utilities.validate import BaseValidator


class TestJsonMetaData(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.json_meta_data_validator = JsonMetaDataValidator(request)
        self.flat_file_validator = FlatFileValidator(request)
        self.base_validator = BaseValidator(request)

    # Reading Xml file path from json file
    json_data = read_file("Project_FlatFiles\\espo_data\\jsonMetaData.json")
    database_type = json_data['target_db']

    caller_frame = inspect.stack()[1]
    # Extract the file path from the frame
    caller_file_path = caller_frame[1]
    project_path = caller_file_path

    def test_json_file(self):
        self.base_validator.validate_file_extension(file_path=get_absolute(self.json_data['file_path'], self.project_path),
                                                    expected_file_type='json')

    def test_structure(self):
        self.json_meta_data_validator.validate_structure(file_path=get_absolute(self.json_data['file_path'], self.project_path))

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_json_data_validation(self, database_connection):
        json_data = jsonpath_ng.parse("$.flat_file[*].json [*]").find(self.json_data)
        for data in json_data:
            self.flat_file_validator.validate_data(database_obj=database_connection,
                                                   table_name=data.value['target_table'],
                                                   table_schema=data.value['target_schema'],
                                                   file_path=data.value['file_path'])

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_json_data_count_validation(self, database_connection):
        json_data = jsonpath_ng.parse("$.flat_file[*].json [*]").find(self.json_data)
        for data in json_data:
            self.flat_file_validator.validate_count(database_obj=database_connection,
                                                    table_name=data.value['target_table'],
                                                    table_schema=data.value['target_schema'],
                                                    file_path=data.value['file_path'])
