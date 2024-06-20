import jsonpath_ng
import pytest
from Client.client_relational_database.validators.validators_etl_test.scd_validator import ScdValidator
from Core.utilities.file_reader import read_file
from Project_Relational_Database.Test.base_class import BaseClass


@pytest.fixture
def setup(request):
    request.cls.scd_validator = ScdValidator(request)


class TestSCDValidation(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.scd_validator = ScdValidator(request)

    scd_data = read_file('Project_Relational_Database\\espo_data\\MsSQL\\scd_input.json')
    database_type_source = scd_data['source_db']

    @pytest.mark.parametrize("database_connection_source", [database_type_source], indirect=True)
    def test_scd_type_1(self, database_connection_source):
        # Find scd_1 columns in the scd using JSONPath
        data_list = jsonpath_ng.parse("$.scd[*].scd_type_1[*]").find(self.scd_data)
        for scd_data in data_list:
            self.scd_validator.scd_type1_validation(db_type_source=self.database_type_source,
                                                    database_obj_source=database_connection_source,
                                                    table_name_source=scd_data.value['source_table'],
                                                    source_schema=scd_data.value['source_schema'],
                                                    table_name_target=scd_data.value['target_table'],
                                                    target_schema=scd_data.value['target_schema'],
                                                    source_column=scd_data.value['source_primaryKey'],
                                                    end_date=scd_data.value['end_date'])

    @pytest.mark.parametrize("database_connection_source", [database_type_source], indirect=True)
    def test_scd_type_2(self, database_connection_source):
        # Find scd_2 columns in the scd using JSONPath
        data_list = jsonpath_ng.parse("$.scd[*].scd_type_2[*]").find(self.scd_data)
        for scd_data in data_list:
            self.scd_validator.scd_type2_validation(database_obj_source=database_connection_source,
                                                    table_name_source=scd_data.value['source_table'],
                                                    source_schema=scd_data.value['source_schema'],
                                                    target_schema=scd_data.value['target_schema'],
                                                    table_name_target=scd_data.value['target_table'],
                                                    source_column=scd_data.value['source_column'],
                                                    target_end_date_column=scd_data.value['end_date_column'],
                                                    flag_column=scd_data.value['flag_column'],
                                                    positive_flag=scd_data.value['positive_flag'],
                                                    negative_flag=scd_data.value['negative_flag'])

    @pytest.mark.parametrize("database_connection_source", [database_type_source], indirect=True)
    def test_scd_type_3(self, database_connection_source):
        # Find scd_3 columns in the scd using JSONPath
        data_list = jsonpath_ng.parse("$.scd[*].scd_type_3[*]").find(self.scd_data)
        for scd_data in data_list:
            self.scd_validator.scd_type3_validation(db_type_source=self.database_type_source,
                                                    database_obj_source=database_connection_source,
                                                    table_name_source=scd_data.value['source_table'],
                                                    source_schema=scd_data.value['source_schema'],
                                                    table_name_target=scd_data.value['target_table'],
                                                    target_schema=scd_data.value['target_schema'],
                                                    source_column_update=scd_data.value['source_column_update'],
                                                    source_column=scd_data.value['source_primaryKey'],
                                                    current_column=scd_data.value['current_column'],
                                                    end_date=scd_data.value['end_date'])
