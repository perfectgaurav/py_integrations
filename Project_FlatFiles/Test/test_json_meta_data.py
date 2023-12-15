import jsonpath_ng
import pytest
from Client.client_flatfile.validators_flat_file_test.flatfile_validation import FlatFileValidator
from Client.client_flatfile.validators_flat_file_test.json_meta_data_validator import JsonMetaDataValidator
from Core.Util.file_reader import read_file, get_absolute
from Project_FlatFiles.Test.base_class import BaseClass


class TestJsonMetaData(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.json_meta_data_validator = JsonMetaDataValidator(request)
        self.flat_file_validator = FlatFileValidator(request)

    # Reading Xml file path from json file
    json_data = read_file("Project_FlatFiles\\Data\\jsonMetaData.json")
    database_type = json_data['target_db']

    def test_json_file(self):
        self.json_meta_data_validator.validate_extension(file_path=get_absolute(self.json_data['file_path']),
                                                         expected_file_type='json')

    def test_structure(self):
        self.json_meta_data_validator.validate_structure(file_path=get_absolute(self.json_data['file_path']))

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_json_data_validation(self, database_connection):
        json_data = jsonpath_ng.parse(f"$.flat_file[*].json [*]").find(self.json_data)
        for data in json_data:
            self.flat_file_validator.validate_data(database_obj=database_connection,
                                                   table_name=data.value['target_table'],
                                                   table_schema=data.value['target_schema'],
                                                   file_path=data.value['file_path'])

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_json_data_count_validation(self, database_connection):
        json_data = jsonpath_ng.parse(f"$.flat_file[*].json [*]").find(self.json_data)
        for data in json_data:
            self.flat_file_validator.validate_count(database_obj=database_connection,
                                                    table_name=data.value['target_table'],
                                                    table_schema=data.value['target_schema'],
                                                    file_path=data.value['file_path'])
