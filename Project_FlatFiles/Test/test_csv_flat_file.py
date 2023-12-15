import jsonpath_ng
import pytest
from Client.client_flatfile.validators_flat_file_test.flatfile_validation import FlatFileValidator
from Core.Util.file_reader import read_file
from Project_FlatFiles.Test.base_class import BaseClass


@pytest.mark.usefixtures("setup")
class TestFlatFile(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.flat_file_validator = FlatFileValidator(request)

    flat_file_data = read_file(r'Project_FlatFiles/Data/flatfile.json')
    database_type = flat_file_data['dbType']

    # Test for CSV validation
    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_csv_validation(self, database_connection):
        # Find date columns in the data_format using JSONPath
        csv_table_list = jsonpath_ng.parse(f"$.flat_file[*].csv[*]").find(self.flat_file_data)
        # Iterate over the date columns and perform date and time validation
        for key in csv_table_list:
            self.flat_file_validator.validate_data(database_connection, key.value['target_table'],key.value['target_schema'], key.value['csv_path'])

