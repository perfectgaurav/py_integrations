import pytest
import pandas as pd
from Client.client_relational_database.validators.validators_db_test.meta_data_validator import MetaDataValidator
from Core.utilities.file_reader import get_absolute
from Project_Relational_Database.Test.base_class import BaseClass


@pytest.fixture(scope="class")
def setup(request):
    request.cls.meta_data_validator = MetaDataValidator(request)


@pytest.mark.usefixtures("setup")
class TestMetaData(BaseClass):
    path = get_absolute('Project\\Project_Relational_Database\\Data\\MsSQL\\metaData.csv')
    meta_data = pd.read_csv(path)
    metadata_filtered = meta_data[~meta_data.duplicated(subset='table_name', keep='first')]
    columns = []
    tables = meta_data.table_name.unique()
    for table in tables:
        columns_list = meta_data[meta_data['table_name'] == table].iloc[:, 2:].to_dict(orient='records')
        columns.append(columns_list)
    database_type = 'MSSQL'

    # Test for primary key validation
    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_primary_validation(self, database_connection):
        for i in range(len(self.metadata_filtered)):
            self.meta_data_validator.primary_validation(self.database_type, database_connection,
                                                        self.metadata_filtered.iloc[i, 0],
                                                        [f'{self.metadata_filtered.iloc[i, 1]}'])

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_datatype_validation(self, database_connection):
        for i in range(len(self.metadata_filtered)):
            self.meta_data_validator.datatype_validation(database_connection, self.metadata_filtered.iloc[i, 0],
                                                         self.columns[i])

    # Test for length validation
    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_data_length_validation(self, database_connection):
        for i in range(len(self.metadata_filtered)):
            self.meta_data_validator.data_length_validation(database_connection, self.metadata_filtered.iloc[i, 0],
                                                            self.columns[i])

    # Test for default key validation
    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_default_validation(self, database_connection):
        for i in range(len(self.metadata_filtered)):
            self.meta_data_validator.default_validation(database_connection, self.metadata_filtered.iloc[i, 0],
                                                        self.columns[i])

    # Test for not-null validation
    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_notnull_validation(self, database_connection):
        for i in range(len(self.metadata_filtered)):
            self.meta_data_validator.is_nullable_validation(database_connection, self.metadata_filtered.iloc[i, 0],
                                                            self.columns[i])

    # Test for check constraint validation
    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    @pytest.mark.skip("to check for query")
    def test_check_validation(self, database_connection):
        for i in range(len(self.metadata_filtered)):
            self.meta_data_validator.check_validation(self.database_type, database_connection,
                                                      self.metadata_filtered.iloc[i, 0], self.columns[i])

