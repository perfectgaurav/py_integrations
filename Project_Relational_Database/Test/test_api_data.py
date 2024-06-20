import jsonpath_ng
import pytest
from Client.cilent_api.validators.data_validator import APIDataValidation
from Core.utilities.file_reader import read_file
from Project_Relational_Database.Test.base_class import BaseClass


@pytest.mark.usefixtures("setup")
class TestAPIData(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.api_data_validator = APIDataValidation(request)

    input_data = read_file('Project_Relational_Database\\espo_data\\api_input.json')
    database_type = input_data['dbType']
    base_url = input_data['base_url']

    # espo_pom_tests for Api data validation
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_API_Data_validation(self, database_connection_source):
        # Parse the 'input_data' using JSONPath to get a list of data validation objects
        data_list = jsonpath_ng.parse("$.table_data[*]").find(self.input_data)
        # Iterate through the list of data validation objects
        for table in data_list:
            # Call the 'data_validation_json' method for each data validation object
            self.api_data_validator.api_data_validator(
                database_obj=database_connection_source,  # Pass the database connection object
                query=table.value['query'],  # Pass the target table name
                base_url=self.base_url,  # Pass the base URL for the API
                endpoint=table.value['url_endpoint']  # Pass the API endpoint for validation
            )
