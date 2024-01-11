import pytest
from Client.client_azure.validators.datalake_validator import DataLakeDataValidator
from Core.Util.file_reader import read_file

from Project_Azure_DataLake.Test.base_class import BaseClass


class TestDatalake(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.datalake_validator = DataLakeDataValidator(request)

    datalake_input = read_file("Project_Azure_DataLake/data/datalake_input.json")
    database_type = datalake_input['dbType']

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_datalake_validation(self, database_connection):
        for table in self.datalake_input['tables']:
            self.datalake_validator.download_file_and_validate(azure_service_client= self.data_lake_connection,
                                                               file_system_name=table["file_system_name"],
                                                               directory_name=table["directory_name"],
                                                               file_name=table["file_name"],
                                                               database_obj=database_connection,
                                                               query=table["query"])