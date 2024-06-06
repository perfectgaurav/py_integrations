import inspect
import jsonpath_ng
import pytest
from Client.client_flatfile.validators.data_validator_using_df import FlatFileDataValidationUsingDF
from Core.utilities.file_reader import read_file, get_absolute
from Project_FlatFiles.Test.base_class import BaseClass


class TestDataValidation(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.data_validation = FlatFileDataValidationUsingDF(request)

    # Get the calling class name and file location
    caller_frame = inspect.stack()[1]
    # Extract the file path from the frame
    caller_file_path = caller_frame[1]
    project_path = caller_file_path

    file_paths = read_file('Project_FlatFiles\\Data\\file_paths.json')

    # Test to validate data between Excel file and target db
    # @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_table_data_validation(self, database_connection):
        path = jsonpath_ng.parse("$.table_data[*]").find(self.file_paths)
        for data in path:
            self.data_validation.table_validation(
                source_file_path=get_absolute(data.value['source_file_path'], self.project_path),
                target_file_path=get_absolute(data.value['target_file_path'], self.project_path),
                json_expr=data.value['json_expression_table'])
            self.data_validation.relationships_validation(
                source_file_path=get_absolute(data.value['source_file_path'], self.project_path),
                target_file_path=get_absolute(data.value['target_file_path'], self.project_path),
                json_expr=data.value['json_expression_relationship'])

    def test_relationships_data_validation(self, database_connection):
        path = jsonpath_ng.parse("$.relationships_data[*]").find(self.file_paths)
        for data in path:
            self.data_validation.relationships_validation(
                source_file_path=get_absolute(data.value['source_file_path'], self.project_path),
                target_file_path=get_absolute(data.value['target_file_path'], self.project_path),
                json_expr=data.value['json_expression_relationship'])


