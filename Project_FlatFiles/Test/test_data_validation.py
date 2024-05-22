import inspect
import pytest
import jsonpath_ng
from Client.client_flatfile.validators.data_validator_using_df import FlatFileDataValidationUsingDF
from Core.utilities.file_reader import read_file, get_absolute


class TestDataValidation:
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.data_validation = FlatFileDataValidationUsingDF(request)

    # Get the calling class name and file location
    caller_frame = inspect.stack()[1]
    # Extract the file path from the frame
    caller_file_path = caller_frame[1]
    project_path = caller_file_path

    file_paths = read_file('Project_FlatFiles\\Data\\file_path.json')

    # Test to validate data between two CSV files
    # def test_account_data_validation(self):
    #     account_data = jsonpath_ng.parse('$.account_data[*]').find(self.file_paths)
    #     for data in account_data:
    #         self.data_validation.flat_file_data_validation_using_dataframe(
    #             source_file_path=get_absolute(data.value["source_file_path"], self.project_path),
    #             target_file_path=get_absolute(data.value["target_file_path"], self.project_path),
    #             source_col=data.value['source_column'], target_col=data.value['target_column'])

    # def test_policy_data_validation(self):
    #     policy_data = jsonpath_ng.parse('$.policy_data[*]').find(self.file_paths)
    #     for data in policy_data:
    #         self.data_validation.flat_file_data_validation_using_dataframe(
    #             source_file_path=get_absolute(data.value["source_file_path"], self.project_path),
    #             target_file_path=get_absolute(data.value["target_file_path"], self.project_path),
    #             source_col=data.value['source_column'], target_col=data.value['target_column'])
    #
    def test_demo_data_validation(self):
        policy_data = jsonpath_ng.parse('$.demo_data[*]').find(self.file_paths)
        for data in policy_data:
            self.data_validation.flat_file_data_validation_using_dataframe(
                source_file_path=get_absolute(data.value["source_file_path"], self.project_path),
                target_file_path=get_absolute(data.value["target_file_path"], self.project_path),
                source_col=data.value['source_column'], target_col=data.value['target_column'])
