import pytest
from Client.client_relational_database.validators.validators_db_test.meta_data_validator import MetaDataValidator
from Core.utilities.file_reader import read_file
from Project_Relational_Database.Test.base_class import BaseClass


class TestMetaData(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.meta_data_validator = MetaDataValidator(request)

    meta_data = read_file('Project_Relational_Database\\Data\\MsSQL\\AdventureWorks2019.json')
    database_type = meta_data['dbType']

    # Test for primary key validation
    # @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    # def test_primary_validation(self, database_connection_source):
    #     for table in self.meta_data['tables']:
    #         self.meta_data_validator.primary_validation(database_type=self.database_type,
    #                                                     database_obj=database_connection_source,
    #                                                     table_name=table['table_name'],
    #                                                     schema_name=table['table_schema'],
    #                                                     expected_primary_keys=table['primary_key'])

    # Test for meta_data data_type validation
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_datatype_validation(self, database_connection_source):
        for table in self.meta_data['tables']:
            self.meta_data_validator.validate_metadata(database_type=self.database_type,
                                                       database_obj=database_connection_source,
                                                       table_name=table['table_name'],
                                                       schema_name=table['table_schema'],
                                                       columns=table['columns'],
                                                       validation_type="datatype")

    # # Test for meta_data length validation
    # @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    # def test_data_length_validation(self, database_connection_source):
    #     for table in self.meta_data['tables']:
    #         self.meta_data_validator.validate_metadata(database_type=self.database_type,
    #                                                    database_obj=database_connection_source,
    #                                                    table_name=table['table_name'],
    #                                                    schema_name=table['table_schema'],
    #                                                    columns=table['columns'],
    #                                                    validation_type="data_length")
    #
    # # Test for default key validation
    # @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    # def test_default_validation(self, database_connection_source):
    #     for table in self.meta_data['tables']:
    #         self.meta_data_validator.validate_metadata(database_type=self.database_type,
    #                                                    database_obj=database_connection_source,
    #                                                    table_name=table['table_name'],
    #                                                    schema_name=table['table_schema'],
    #                                                    columns=table['columns'],
    #                                                    validation_type="default")
    #
    # # Test for not-null validation
    # @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    # def test_is_nullable_validation(self, database_connection_source):
    #     for table in self.meta_data['tables']:
    #         self.meta_data_validator.validate_metadata(database_type=self.database_type,
    #                                                    database_obj=database_connection_source,
    #                                                    table_name=table['table_name'],
    #                                                    schema_name=table['table_schema'],
    #                                                    columns=table['columns'],
    #                                                    validation_type="is_nullable")
    #
    # # Test for check constraint validation
    #
    # @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    # def test_check_validation(self, database_connection_source):
    #     for table in self.meta_data['tables']:
    #         self.meta_data_validator.validate_metadata(database_type=self.database_type,
    #                                                    database_obj=database_connection_source,
    #                                                    table_name=table['table_name'],
    #                                                    schema_name=table['table_schema'],
    #                                                    columns=table['columns'],
    #                                                    validation_type="check")
    #
    # # Test for foreign key validation
    # @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    # def test_foreign_key_validation(self, database_connection_source):
    #     for table in self.meta_data['tables']:
    #         self.meta_data_validator.validate_metadata(database_type=self.database_type,
    #                                                    database_obj=database_connection_source,
    #                                                    table_name=table['table_name'],
    #                                                    schema_name=table['table_schema'],
    #                                                    columns=table['columns'],
    #                                                    validation_type="foreign_key")
    #
    # # Test for Sequence validation
    # @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    # def test_sequence_validation(self, database_connection_source):
    #     # Iterate over the sequence columns and perform validation
    #     for table in self.meta_data['tables']:
    #         column_names = [column["column_name"] for column in table["columns"]]
    #         self.meta_data_validator.column_sequence_validation(database_obj=database_connection_source,
    #                                                             table_name=table['table_name'],
    #                                                             schema_name=table['table_schema'],
    #                                                             columns_sequence=column_names)
