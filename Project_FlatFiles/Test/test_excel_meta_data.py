import inspect

import pytest
import jsonpath_ng
from Client.client_flatfile.validators.data_validator import FlatFileValidator
from Core.utilities.file_reader import read_file, get_absolute
from Project_FlatFiles.Test.base_class import BaseClass
from Client.client_flatfile.validators.excel_meta_data_validator import ExcelMetaDataValidator
from Core.utilities.validate import BaseValidator


class TestMetaData(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.excel_meta_data_validator = ExcelMetaDataValidator(request)
        self.flat_file_validator = FlatFileValidator(request)
        self.base_validator = BaseValidator(request)

    excel_meta_data = read_file("Project_FlatFiles\\espo_data\\excelMetaData.json")
    database_type = excel_meta_data['target_db']
    excel_file_path = excel_meta_data['file_path']
    excel_query = excel_meta_data['query']
    flat_file_data = read_file('Project_FlatFiles\\espo_data\\flatfile.json')

    caller_frame = inspect.stack()[1]
    # Extract the file path from the frame
    caller_file_path = caller_frame[1]
    project_path = caller_file_path

    # espo_pom_tests to validate file extension
    def test_get_file_extension(self):
        self.base_validator.validate_file_extension(self.excel_meta_data['file_path'], "excel")

    # espo_pom_tests to get names and numbers of sheets
    def test_get_sheets(self):
        data_list = jsonpath_ng.parse("$.format[*].get_sheets[*]").find(self.excel_meta_data)
        for table in data_list:
            self.excel_meta_data_validator.get_sheets(file_path=get_absolute(self.excel_meta_data['file_path'], project_path=self.project_path),
                                                      number_of_worksheets=table.value['number_of_sheets'],
                                                      name_of_worksheets=table.value['name_of_sheets'])

    # espo_pom_tests to get header of file
    def test_file_header(self):
        data_list = jsonpath_ng.parse("$.format[*].file_headers[*]").find(self.excel_meta_data)
        for table in data_list:
            self.excel_meta_data_validator.file_header(file_path=self.excel_meta_data['file_path'],
                                                       target_headers=table.value['headers'])

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_excel_validation(self, database_connection):
        excel_data = jsonpath_ng.parse("$.flat_file[*].excel[*]").find(self.flat_file_data)
        for data in excel_data:
            self.flat_file_validator.validate_data(database_obj=database_connection,
                                                   table_name=data.value['target_table'],
                                                   table_schema=data.value['target_schema'],
                                                   file_path=data.value['file_path'],
                                                   sheet_name=data.value['sheet_name'])

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_excel_count_validation(self, database_connection):
        excel_data = jsonpath_ng.parse("$.flat_file[*].excel[*]").find(self.flat_file_data)
        for data in excel_data:
            self.flat_file_validator.validate_count(database_obj=database_connection,
                                                    table_name=data.value['target_table'],
                                                    table_schema=data.value['target_schema'],
                                                    file_path=data.value['file_path'],
                                                    sheet_name=data.value['sheet_name'])
