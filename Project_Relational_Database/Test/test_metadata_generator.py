import inspect
import pytest
from Core.utilities.file_reader import get_absolute
from Core.schema_generator.mysql import InputJsonGeneratorMySQL
from Core.schema_generator.mssql import InputJsonGeneratorMSSQL
from Core.schema_generator.postgres import InputJsonGeneratorPostGres
from Project_Relational_Database.Test.base_class import BaseClass


class TestDataFormat(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.mysql_generator = InputJsonGeneratorMySQL()
        self.mssql_generator = InputJsonGeneratorMSSQL()
        self.postgres_generator = InputJsonGeneratorPostGres()

    database_type_MySQL = 'MySQL'
    database_type_MSSQL = 'MSSQL'
    database_type_PostGres = 'PostGres'

    caller_frame = inspect.stack()[1]
    # Extract the file path from the frame
    caller_file_path = caller_frame[1]
    project_path = caller_file_path

    # espo_pom_tests for Date-Time validation
    @pytest.mark.parametrize("database_connection_source", [database_type_MySQL], indirect=True)
    def test_meta_data_mysql(self, database_connection_source):
        self.mysql_generator.get_input_json_mysql(
            path=get_absolute('Project_Relational_Database\\espo_data\\MySQL\\MetaDataMySQL.json',
                              project_path=self.project_path), database_obj=database_connection_source)

    @pytest.mark.parametrize("database_connection_source", [database_type_MSSQL], indirect=True)
    def test_metadata_mssql(self, database_connection_source):
        self.mssql_generator.get_input_json_mssql(
            path=get_absolute('Project_Relational_Database\\espo_data\\MSSQL\\MetaDataMSSQL.json',
                              project_path=self.project_path), database_obj=database_connection_source)

    @pytest.mark.parametrize("database_connection_source", [database_type_PostGres], indirect=True)
    def test_metadata_postgres(self, database_connection_source):
        self.postgres_generator.get_input_json_postgres(database_obj=database_connection_source, file_path=get_absolute(
            'Project_Relational_Database\\espo_data\\PostGres\\MetaDataPostGres.json', project_path=self.project_path))
