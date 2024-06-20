import inspect
import pytest
from Core.utilities.file_reader import get_absolute
from Core.schema_generator.snowflake import InputJsonGeneratorSnowflake
from Project_Snowflake.Test.base_class import BaseClass


class TestDataFormat(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.snowflake_generator = InputJsonGeneratorSnowflake()

    database_type_Snowflake = 'Snowflake'

    caller_frame = inspect.stack()[1]
    # Extract the file path from the frame
    caller_file_path = caller_frame[1]
    project_path = caller_file_path

    @pytest.mark.parametrize("database_connection_source", [database_type_Snowflake], indirect=True)
    def test_meta_data_snowflake(self, database_connection_source):
        self.snowflake_generator.get_input_json_snowflake(
            path=get_absolute('Project_Snowflake\\espo_data\\MetaDataSnowflake.json',
                              project_path=self.project_path), database_obj=database_connection_source)
