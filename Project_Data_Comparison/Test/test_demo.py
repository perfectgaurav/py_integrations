import pytest
from Client.client_relational_database.validators.validators_migration_test.query_result import DataComparisonUsingQuery
from Core.Util.file_reader import read_file
from Project_Data_Comparison.Test.base_class import BaseClass


class TestDemo(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.validator = DataComparisonUsingQuery(request)

    input = read_file("Project_Data_Comparison/Data/queries_input.json")
    database_type = input['dbType']

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_data_comparison(self, database_connection):
        for query in self.input["queries"]:
            self.validator.validation(database_obj=database_connection,
                                      query=query)
