import jsonpath_ng
import pytest
from Client.client_snowflake.validators.data_validation import DataValidation
from Core.utilities.file_reader import read_file
from Project_Snowflake.Test.base_class import BaseClass


class TestSnowflakeDataValidation(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.data_validation = DataValidation(request)

    query_reader = read_file('Project_Snowflake\\espo_data\\query_input.json')
    database_conn_source = 'Snowflake'
    database_conn_target = 'Snowflake'

    @pytest.mark.parametrize("database_connection_source", [database_conn_source], indirect=True)
    @pytest.mark.parametrize("database_connection_target", [database_conn_target], indirect=True)
    def test_source_target_validation_using_json(self, database_connection_source, database_connection_target):
        # Find sequence columns in the data_format using JSONPath
        data_list = jsonpath_ng.parse("$.Queries[*].data_validation[*]").find(self.query_reader)
        for table in data_list:
            self.data_validation.source_target_validation(database_obj_source=database_connection_source,
                                                          database_obj_target=database_connection_target,
                                                          source_query=table.value['source_query'],
                                                          target_query=table.value['target_query'])
