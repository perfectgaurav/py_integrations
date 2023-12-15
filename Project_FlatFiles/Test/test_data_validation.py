import pytest
from Client.client_flatfile.validators_flat_file_test.data_validation import DataValidation
from Core.Util.file_reader import pandas_excel_data, read_parquet_data, read_file
from Core.Util.file_reader import pandas_json_data
from Core.Util.file_reader import xml_data
from Core.Util.file_reader import pdf_data
from Project_FlatFiles.Test.base_class import BaseClass


class TestDataValidation(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.data_validation = DataValidation(request)

    database_type = "MSSQL"
    excel_meta_data = read_file("Project_FlatFiles\\Data\\excelMetaData.json")
    excel_file_path = excel_meta_data['file_path']
    excel_query = excel_meta_data['query']

    # Reading JSON file path from json file
    json_meta_data = read_file("Project_FlatFiles\\Data\\jsonMetaData.json")
    json_file_path = json_meta_data['file_path']
    json_query = json_meta_data['query']

    # Reading Xml file path from json file
    xml_meta_data = read_file("Project_FlatFiles\\Data\\xmlMetaData.json")
    xml_file_path = xml_meta_data['file_path']
    xml_query = xml_meta_data['query']

    # Reading Xml file path from json file
    pdf_meta_data = read_file("Project_FlatFiles\\Data\\pdfMetaData.json")
    pdf_file_path = pdf_meta_data['file_path']
    pdf_query = pdf_meta_data['query']

    # Test to validate data between Excel file and target db
    def test_excel_data_validation(self):
        self.data_validation.data_validation_flat_file(source_data=pandas_excel_data(file_path=self.excel_file_path),
                                                       database_obj=self.database_instance(),
                                                       query=self.excel_query)

    # Test to validate data count between Excel file and target db
    def test_excel_count_validation(self):
        self.data_validation.count_validation_flat_file(source_data=pandas_excel_data(file_path=self.excel_file_path),
                                                        database_obj=self.database_instance(),
                                                        query=self.excel_query)

    # Test to validate data between JSON file and target db
    def test_json_data_validation(self):
        self.data_validation.data_validation_flat_file(source_data=pandas_json_data(file_path=self.json_file_path),
                                                       database_obj=self.database_instance(),
                                                       query=self.json_query)

    # Test to validate data count between JSON file and target db
    def test_json_count_validation(self):
        self.data_validation.count_validation_flat_file(source_data=pandas_json_data(file_path=self.json_file_path),
                                                        database_obj=self.database_instance(),
                                                        query=self.json_query)

    # Test to validate data between XML file and target db
    def test_xml_data_validation(self):
        self.data_validation.data_validation_flat_file(source_data=xml_data(self.xml_file_path),
                                                       database_obj=self.database_instance(),
                                                       query=self.xml_query)

    # Test to validate data count between XML file and target db
    def test_xml_count_validation(self):
        self.data_validation.count_validation_flat_file(source_data=xml_data(self.xml_file_path),
                                                        database_obj=self.database_instance(),
                                                        query=self.xml_query)

    @pytest.mark.skip(reason="Skipping PDF data validation as we dont have any data to test.")
    def test_pdf_data_validation(self):
        self.data_validation.data_validation_flat_file(source_data=pdf_data(self.pdf_file_path),
                                                       database_obj=self.database_instance(),
                                                       query=self.pdf_query)

    # Test to validate data count between PDF file and target db
    @pytest.mark.skip(reason="Skipping PDF data count validation as we dont have any data to test.")
    def test_pdf_count_validation(self):
        self.data_validation.count_validation_flat_file(source_data=pdf_data(self.pdf_file_path),
                                                        database_obj=self.database_instance(),
                                                        query=self.pdf_query)

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_parquet_data_validation(self, database_connection):
        self.data_validation.data_validation_flat_file(source_data=read_parquet_data(r'Project_FlatFiles/Data/parquet_data.parquet'),
                                                       database_obj=database_connection,
                                                       query="select * from Person_target order by BusinessEntityID;")

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_parquet_count_validation(self, database_connection):
        self.data_validation.count_validation_flat_file(source_data=read_parquet_data(r'Project_FlatFiles/Data/parquet_data.parquet'),
                                                        database_obj=database_connection,
                                                        query="select * from Person_target order by BusinessEntityID;")
