import pytest
import jsonpath_ng
from Client.client_flatfile.validators_flat_file_test.flatfile_validation import FlatFileValidator
from Core.Util.file_reader import read_file
from Project_FlatFiles.Test.base_class import BaseClass
from Client.client_flatfile.validators_flat_file_test.excel_meta_data_validator import ExcelMetaDataValidator


class TestMetaData(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.excel_meta_data_validator = ExcelMetaDataValidator(request)
        self.flat_file_validator = FlatFileValidator(request)

    excel_meta_data = read_file("Project_FlatFiles\\Data\\excelMetaData.json")
    database_type=excel_meta_data['target_db']
    excel_file_path = excel_meta_data['file_path']
    excel_query = excel_meta_data['query']
    flat_file_data = read_file('Project_FlatFiles\\Data\\flatfile.json')

    # Test to validate file extension
    def test_get_file_extension(self):
        self.excel_meta_data_validator.validate_extension(self.excel_meta_data['file_path'], "excel")

    # Test to get names and numbers of sheets
    def test_get_sheets(self):
        data_list = jsonpath_ng.parse(f"$.format[*].get_sheets[*]").find(self.excel_meta_data)
        for table in data_list:
            self.excel_meta_data_validator.get_sheets(self.excel_meta_data['file_path'],
                                                      number_of_worksheets=table.value['number_of_sheets'],
                                                      name_of_worksheets=table.value['name_of_sheets'])

    # Test to get header of file
    def test_file_header(self):
        data_list = jsonpath_ng.parse(f"$.format[*].file_headers[*]").find(self.excel_meta_data)
        for table in data_list:
            self.excel_meta_data_validator.file_header(self.excel_meta_data['file_path'],
                                                       headers=table.value['headers'])

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_excel_validation(self, database_connection):
        excel_data = jsonpath_ng.parse(f"$.flat_file[*].excel[*]").find(self.flat_file_data)
        for data in excel_data:
            self.flat_file_validator.validate_data(database_obj=database_connection,
                                                   table_name=data.value['target_table'],
                                                   table_schema=data.value['target_schema'],
                                                   file_path=data.value['file_path'],
                                                   sheet_name=data.value['sheet_name'])

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_excel_count_validation(self, database_connection):
        excel_data = jsonpath_ng.parse(f"$.flat_file[*].excel[*]").find(self.flat_file_data)
        for data in excel_data:
            self.flat_file_validator.validate_count(database_obj=database_connection,
                                                    table_name=data.value['target_table'],
                                                    table_schema=data.value['target_schema'],
                                                    file_path=data.value['file_path'],
                                                    sheet_name=data.value['sheet_name'])
