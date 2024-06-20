import jsonpath_ng
import pytest
from Client.client_relational_database.validators.validators_migration_test.data_validation import DataValidation
from Core.utilities.file_reader import read_file
from Project_Relational_Database.Test.base_class import BaseClass


class TestDataValidation(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.data_validation = DataValidation(request)

    data_transformation = read_file('Project_Relational_Database\\espo_data\\MsSQL\\dataTransformation.json')
    query_reader = read_file('Project_Relational_Database\\espo_data\\query_Input.json')
    queries_csv = read_file('Project_Relational_Database\\espo_data\\query_input.csv', return_csv_dictionaries=True)
    database_type_source = query_reader['source_db']
    database_type_target = query_reader['target_db']

    # espo_pom_tests for validating data between source and target using CSV as input file
    @pytest.mark.parametrize("database_connection_source", [database_type_source], indirect=True)
    @pytest.mark.parametrize("database_connection_target", [database_type_target], indirect=True)
    @pytest.mark.parametrize("queries_csv", [queries_csv])
    def test_source_target_validation_using_csv(self, database_connection_source, database_connection_target,
                                                queries_csv):
        for query in queries_csv:
            self.data_validation.source_target_validation(database_obj_source=database_connection_source,
                                                          database_obj_target=database_connection_target,
                                                          source_query=query['source_query'],
                                                          target_query=query['target_query'])

    # espo_pom_tests for validating DATA between source and target using JSON as input file
    @pytest.mark.parametrize("database_connection_source", [database_type_source], indirect=True)
    @pytest.mark.parametrize("database_connection_target", [database_type_target], indirect=True)
    def test_source_target_validation_using_json(self, database_connection_source, database_connection_target):
        # Find sequence columns in the data_format using JSONPath
        data_list = jsonpath_ng.parse("$.Queries[*].test_case1[*]").find(self.query_reader)
        for table in data_list:
            self.data_validation.source_target_validation(database_obj_source=database_connection_source,
                                                          database_obj_target=database_connection_target,
                                                          source_query=table.value['source_query'],
                                                          target_query=table.value['target_query'])

    # espo_pom_tests to check for DATA truncation
    @pytest.mark.parametrize("database_connection_source", [database_type_source], indirect=True)
    @pytest.mark.parametrize("database_connection_target", [database_type_target], indirect=True)
    def test_data_truncate_check(self, database_connection_source, database_connection_target):
        # Find sequence columns in the data_format using JSONPath
        data_list = jsonpath_ng.parse("$.format[*].truncate_check[*]").find(self.data_transformation)

        for table in data_list:
            self.data_validation.data_truncate_check(database_obj_source=database_connection_source,
                                                     database_obj_target=database_connection_target,
                                                     source_schema=table.value['source_schema'],
                                                     target_schema=table.value['target_schema'],
                                                     source_table=table.value['source_table'],
                                                     source_column=table.value['source_column'],
                                                     target_table=table.value['target_table'],
                                                     target_column=table.value['target_column'])

    # espo_pom_tests to validate DATA count between source and target table
    @pytest.mark.parametrize("database_connection_source", [database_type_source], indirect=True)
    @pytest.mark.parametrize("database_connection_target", [database_type_target], indirect=True)
    def test_data_count_validation(self, database_connection_source, database_connection_target):
        # Find sequence columns in the data_format using JSONPath
        data_list = jsonpath_ng.parse("$.format[*].data_count[*]").find(self.data_transformation)

        for table in data_list:
            self.data_validation.data_count_validation(database_obj_source=database_connection_source,
                                                       database_obj_target=database_connection_target,
                                                       source_schema=table.value['source_schema'],
                                                       target_schema=table.value['target_schema'],
                                                       source_table=table.value['source_table'],
                                                       target_table=table.value['target_table'])

    @pytest.mark.skip(
        reason="Skipping flag column transformation as we are keeping this case to validate single column only after applying flag transformation.")
    @pytest.mark.parametrize("database_connection_source", [database_type_source], indirect=True)
    @pytest.mark.parametrize("database_connection_target", [database_type_target], indirect=True)
    def test_flag_column(self, database_connection_source, database_connection_target):
        # Find sequence columns in the data_format using JSONPath
        data_list = jsonpath_ng.parse("$.format[*].flag_column.tables[*]").find(self.data_transformation)

        for table in data_list:
            self.data_validation.validate_flag_column(database_obj_source=database_connection_source,
                                                      database_obj_target=database_connection_target,
                                                      source_table=table.value['source_name'],
                                                      target_table=table.value['target_name'],
                                                      source_schema=table.value['source_schema'],
                                                      target_schema=table.value['target_schema'],
                                                      flag_column=table.value['flag_column'],
                                                      source_column=table.value['source_column'],
                                                      database_type_source=self.database_type_source,
                                                      positive_flag_value=table.value['positive_flag_value'],
                                                      negative_flag_value=table.value['negative_flag_value'],
                                                      condition=table.value['condition'])

    @pytest.mark.parametrize("database_connection_source", [database_type_source], indirect=True)
    @pytest.mark.parametrize("database_connection_target", [database_type_target], indirect=True)
    def test_data_filter_validation(self, database_connection_source, database_connection_target):
        # Find sequence columns in the data_format using JSONPath
        data_list = jsonpath_ng.parse("$.format[*].filter_logic.tables[*]").find(self.data_transformation)

        for table in data_list:
            self.data_validation.data_filter_validation(database_obj_source=database_connection_source,
                                                        database_obj_target=database_connection_target,
                                                        source_table=table.value['source_name'],
                                                        source_schema=table.value['source_schema'],
                                                        target_schema=table.value['target_schema'],
                                                        target_table=table.value['target_name'],
                                                            filter_logic=table.value['filter_logic'])

    # espo_pom_tests for validating sorting transformation
    @pytest.mark.parametrize("database_connection_source", [database_type_source], indirect=True)
    @pytest.mark.parametrize("database_connection_target", [database_type_target], indirect=True)
    def test_sorting_transformation_validation(self, database_connection_source, database_connection_target):
        # Find sequence columns in the data_format using JSONPath
        data_list = jsonpath_ng.parse("$.format[*].sorting_transformation[*]").find(self.data_transformation)

        for table in data_list:
            self.data_validation.sorting_transformation_validation(database_obj_source=database_connection_source,
                                                                   database_obj_target=database_connection_target,
                                                                   source_table_name=table.value['source_table_name'],
                                                                   source_schema=table.value['source_schema'],
                                                                   target_schema=table.value['target_schema'],
                                                                   source_column_name=table.value['source_column_name'],
                                                                   order_column_name=table.value['order_column_name'],
                                                                   target_table_name=table.value['target_table_name'],
                                                                   target_column_name=table.value['target_column_name'],
                                                                   sequence=table.value['sequence'])

    # espo_pom_tests for validating masking transformation
    @pytest.mark.parametrize("database_connection_source", [database_type_source], indirect=True)
    @pytest.mark.parametrize("database_connection_target", [database_type_target], indirect=True)
    def test_masking_transformation_validation(self, database_connection_source, database_connection_target):
        # Find sequence columns in the data_format using JSONPath
        data_list = jsonpath_ng.parse("$.format[*].masking_transformation[*]").find(self.data_transformation)

        for table in data_list:
            self.data_validation.masking_transformation_validation(database_obj_source=database_connection_source,
                                                                   database_obj_target=database_connection_target,
                                                                   source_schema=table.value['source_schema'],
                                                                   target_schema=table.value['target_schema'],
                                                                   source_table=table.value['source_table'],
                                                                   source_column=table.value['source_column'],
                                                                   target_table=table.value['target_table'],
                                                                   target_column=table.value['target_column'])

    @pytest.mark.parametrize("database_connection_source", [database_type_source], indirect=True)
    @pytest.mark.parametrize("database_connection_target", [database_type_target], indirect=True)
    def test_validation_after_concatenation(self, database_connection_source, database_connection_target):
        data_list = jsonpath_ng.parse("$.format[*].concatenation[*].tables[*]").find(self.data_transformation)
        for concatenation_data in data_list:
            self.data_validation.validation_after_concatenation(database_obj_source=database_connection_source,
                                                                database_obj_target=database_connection_target,
                                                                source_schema=concatenation_data.value['source_schema'],
                                                                target_schema=concatenation_data.value['target_schema'],
                                                                source_table=concatenation_data.value['source_table'],
                                                                target_table=concatenation_data.value['target_table'],
                                                                columns=concatenation_data.value['columns'])

    # espo_pom_tests for Duplicate Entry validation
    @pytest.mark.parametrize("database_connection_target", [database_type_target], indirect=True)
    def test_duplicate_entries_validation(self, database_connection_target):
        data_list = jsonpath_ng.parse("$.format[*].duplicate_entry[*].tables[*]").find(self.data_transformation)
        # Iterate over the tables and perform validation
        for data in data_list:
            self.data_validation.duplicate_entry_validators(database_obj=database_connection_target,
                                                            table_name=data.value['table_name'],
                                                            table_schema=data.value['table_schema'])
