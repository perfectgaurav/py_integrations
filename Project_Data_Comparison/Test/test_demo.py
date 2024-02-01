import inspect

import pytest
from Client.client_relational_database.validators.validators_migration_test.query_result import DataComparisonUsingQuery
from Client.client_relational_database.validators.validators_migration_test.sequence_check import SequenceCheck
from Core.utilities.file_reader import read_file, get_absolute
from Project_Data_Comparison.Test.base_class import BaseClass


class TestDemo(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.validator = DataComparisonUsingQuery(request)
        self.sequence_validator = SequenceCheck(request)

    input = read_file("Project_Data_Comparison/Data/queries_input.json")
    database_type = input['dbType']
    # Get the calling class name and file location
    caller_frame = inspect.stack()[1]
    # Extract the file path from the frame
    caller_file_path = caller_frame[1]
    project_path = caller_file_path

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_data_comparison(self, database_connection):
        for query in self.input["queries"]:
            self.validator.validation(database_obj=database_connection,
                                      query=query)

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_sequence_validation(self, database_connection):
        self.sequence_validator.sequence_validation(database_obj=database_connection,
                                                    primary_table_schema=self.input['sequence_check']['table_schema'],
                                                    primary_table=self.input['sequence_check']['table_name'],
                                                    file_path=get_absolute(self.input['sequence_check']['file_path'],
                                                                           self.project_path),
                                                    sheet_name=self.input['sequence_check']['sheet_name'])

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_datatype_validation(self, database_connection):
        self.sequence_validator.datatype_check(database_obj=database_connection,
                                               table_schema=self.input['datatype_check']['table_schema'],
                                               table_name=self.input['datatype_check']['table_name'],
                                               excel_column_name=self.input['datatype_check']['excel_column_name'],
                                               file_path=get_absolute(self.input['datatype_check']['file_path'],
                                                                      self.project_path),
                                               sheet_name=self.input['datatype_check']['sheet_name'])
