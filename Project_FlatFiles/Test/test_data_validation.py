import inspect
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

    file_paths = read_file('Project_FlatFiles\\Data\\file_path.json')
    source_data = file_paths['source_file_path']
    target_data = file_paths['target_file_path']

    # Test to validate data between two CSV files
    def test_csv_data_validation(self):
        self.data_validation.flat_file_data_validation_using_dataframe(
            source_file_path=get_absolute(self.source_data, self.project_path),
            target_file_path=get_absolute(self.target_data, self.project_path))
