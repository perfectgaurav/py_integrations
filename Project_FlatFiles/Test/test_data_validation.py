import inspect
import pytest
from Client.client_flatfile.validators.data_validator_using_df import FlatFileDataValidationUsingDF
from Core.utilities.file_reader import read_file, get_absolute
from Project_FlatFiles.Test.base_class import BaseClass


class TestDataValidation(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.data_validation = FlatFileDataValidationUsingDF(request)

    # Get the calling class name and file location
    caller_frame = inspect.stack()[1]
    # Extract the file path from the frame
    caller_file_path = caller_frame[1]
    project_path = caller_file_path

    database_type = "MySQL"
    # Reading Excel file path from json file
    excel_meta_data = read_file("Project_FlatFiles\\espo_data\\excelMetaData.json")
    excel_file_path = excel_meta_data['file_path']
    excel_query = excel_meta_data['query']

    # Reading JSON file path from json file
    json_meta_data = read_file("Project_FlatFiles\\espo_data\\jsonMetaData.json")
    json_file_path = json_meta_data['file_path']
    json_query = json_meta_data['query']

    # Reading Xml file path from json file
    xml_meta_data = read_file("Project_FlatFiles\\espo_data\\xmlMetaData.json")
    xml_file_path = xml_meta_data['file_path']
    xml_query = xml_meta_data['query']

    # Reading Parquet file path from json file
    parquet_meta_data = read_file("Project_FlatFiles\\espo_data\\parquetMetaData.json")
    parquet_file_path = parquet_meta_data['file_path']
    parquet_query = parquet_meta_data['query']

    # espo_pom_tests to validate data between Excel file and target db
    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_excel_data_validation(self, database_connection):
        self.data_validation.flat_file_data_validation_using_dataframe(file_path=get_absolute(self.excel_file_path, self.project_path),
                                                                       database_obj=database_connection,
                                                                       query=self.excel_query)

    # espo_pom_tests to validate data count between Excel file and target db
    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_excel_count_validation(self, database_connection):
        self.data_validation.count_validation_flat_file(file_path=get_absolute(self.excel_file_path, self.project_path),
                                                        database_obj=database_connection,
                                                        query=self.excel_query)

    # espo_pom_tests to validate data between JSON file and target db
    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_json_data_validation(self, database_connection):
        self.data_validation.flat_file_data_validation_using_dataframe(file_path=get_absolute(self.json_file_path, self.project_path),
                                                                       database_obj=database_connection,
                                                                       query=self.json_query)

    # espo_pom_tests to validate data count between JSON file and target db
    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_json_count_validation(self, database_connection):
        self.data_validation.count_validation_flat_file(file_path=get_absolute(self.json_file_path, self.project_path),
                                                        database_obj=database_connection,
                                                        query=self.json_query)

    # espo_pom_tests to validate data between XML file and target db
    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_xml_data_validation(self, database_connection):
        self.data_validation.flat_file_data_validation_using_dataframe(file_path=get_absolute(self.xml_file_path, self.project_path),
                                                                       database_obj=database_connection,
                                                                       query=self.xml_query)

    # espo_pom_tests to validate data count between XML file and target db
    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_xml_count_validation(self, database_connection):
        self.data_validation.count_validation_flat_file(file_path=get_absolute(self.xml_file_path, self.project_path),
                                                        database_obj=database_connection,
                                                        query=self.xml_query)

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_parquet_data_validation(self, database_connection):
        self.data_validation.flat_file_data_validation_using_dataframe(
            file_path=get_absolute(self.parquet_file_path, self.project_path),
            database_obj=database_connection,
            query=self.parquet_query)

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_parquet_count_validation(self, database_connection):
        self.data_validation.count_validation_flat_file(
            file_path=get_absolute(self.parquet_file_path, self.project_path),
            database_obj=database_connection,
            query=self.parquet_query)
