import inspect
import pytest
import pandas as pd
from Client.client_relational_database.validators.validators_db_test.meta_data_validator import MetaDataValidator
from Core.utilities.file_reader import get_absolute
from Project_Relational_Database.Test.base_class import BaseClass


class TestMetaData(BaseClass):

    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.meta_data_validator = MetaDataValidator(request)

    caller_frame = inspect.stack()[1]
    caller_file_path = caller_frame[1]
    project_path = caller_file_path
    path = get_absolute('Project_Relational_Database\\espo_data\\CsvMetaData\\MsSQL\\metaData.csv', project_path)
    meta_data = pd.read_csv(path)
    metadata_filtered = meta_data[~meta_data.duplicated(subset='table_name', keep='first')]
    columns = []
    tables = meta_data.table_name.unique()
    for table in tables:
        columns_list = meta_data[meta_data['table_name'] == table].iloc[:, 3:].to_dict(orient='records')
        columns.append(columns_list)
    database_type = 'MSSQL'

    # espo_pom_tests for primary key validation
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_primary_validation(self, database_connection_source):
        for i in range(len(self.metadata_filtered)):
            self.meta_data_validator.primary_validation(self.database_type, database_connection_source,
                                                        self.metadata_filtered.iloc[i, 0],
                                                        self.metadata_filtered.iloc[i, 1],
                                                        self.metadata_filtered.iloc[i, 2])

    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_datatype_validation(self, database_connection_source):
        for i in range(len(self.metadata_filtered)):
            self.meta_data_validator.validate_metadata(database_type=self.database_type,
                                                       database_obj=database_connection_source,
                                                       table_name=self.metadata_filtered.iloc[i, 0],
                                                       schema_name=self.metadata_filtered.iloc[i, 1],
                                                       columns=self.columns[i],
                                                       validation_type="datatype")

    # espo_pom_tests for length validation
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_data_length_validation(self, database_connection_source):
        for i in range(len(self.metadata_filtered)):
            self.meta_data_validator.validate_metadata(database_type=self.database_type,
                                                       database_obj=database_connection_source,
                                                       table_name=self.metadata_filtered.iloc[i, 0],
                                                       schema_name=self.metadata_filtered.iloc[i, 1],
                                                       columns=self.columns[i],
                                                       validation_type="data_length")

    # espo_pom_tests for default key validation
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_default_validation(self, database_connection_source):
        for i in range(len(self.metadata_filtered)):
            self.meta_data_validator.validate_metadata(database_type=self.database_type,
                                                       database_obj=database_connection_source,
                                                       table_name=self.metadata_filtered.iloc[i, 0],
                                                       schema_name=self.metadata_filtered.iloc[i, 1],
                                                       columns=self.columns[i],
                                                       validation_type="default")

    # espo_pom_tests for not-null validation
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_notnull_validation(self, database_connection_source):
        for i in range(len(self.metadata_filtered)):
            self.meta_data_validator.validate_metadata(database_type=self.database_type,
                                                       database_obj=database_connection_source,
                                                       table_name=self.metadata_filtered.iloc[i, 0],
                                                       schema_name=self.metadata_filtered.iloc[i, 1],
                                                       columns=self.columns[i],
                                                       validation_type="is_nullable")

    # espo_pom_tests for check constraint validation
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    # @pytest.mark.skip("to check for query")
    def test_check_validation(self, database_connection_source):
        for i in range(len(self.metadata_filtered)):
            self.meta_data_validator.validate_metadata(database_type=self.database_type,
                                                       database_obj=database_connection_source,
                                                       table_name=self.metadata_filtered.iloc[i, 0],
                                                       schema_name=self.metadata_filtered.iloc[i, 1],
                                                       columns=self.columns[i],
                                                       validation_type="check")
