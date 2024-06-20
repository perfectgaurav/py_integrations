import inspect

import jsonpath_ng
import pytest
from Client.client_flatfile.validators.data_validator import FlatFileValidator
from Client.client_flatfile.validators.xml_meta_data_validator import XmlMetaDataValidator
from Core.utilities.file_reader import read_file, get_absolute
from Project_FlatFiles.Test.base_class import BaseClass
from Core.utilities.validate import BaseValidator


class TestXMLMetaData(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.xml_meta_data_validator = XmlMetaDataValidator(request)
        self.flat_file_validator = FlatFileValidator(request)
        self.base_validator = BaseValidator(request)

    # Reading Xml file path from json file
    xml_meta_data = read_file("Project_FlatFiles\\espo_data\\xmlMetaData.json")
    database_type = xml_meta_data['target_db']
    flat_file_data = read_file('Project_FlatFiles\\espo_data\\flatfile.json')

    # Get the calling class name and file location
    caller_frame = inspect.stack()[1]
    # Extract the file path from the frame
    caller_file_path = caller_frame[1]
    project_path = caller_file_path

    # espo_pom_tests to check the valid xml file
    def test_xml_file(self):
        self.base_validator.validate_file_extension(file_path=get_absolute(self.xml_meta_data['file_path'],
                                                                           self.project_path), expected_file_type='xml')

    # espo_pom_tests to validate file headers
    def test_validate_headers(self):
        data_list = jsonpath_ng.parse("$.format[*].file_headers[*]").find(self.xml_meta_data)
        for table in data_list:
            self.xml_meta_data_validator.validate_headers(
                file_path=get_absolute(self.xml_meta_data['file_path'], self.project_path),
                headers=table.value['headers'])

    # espo_pom_tests to validate encoding of XML file
    def test_encoding_validation(self):
        self.xml_meta_data_validator.validate_encoding(
            file_path=get_absolute(self.xml_meta_data['file_path'], self.project_path))

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_xml_validation(self, database_connection):
        xml_data = jsonpath_ng.parse("$.flat_file[*].xml[*]").find(self.flat_file_data)
        for data in xml_data:
            self.flat_file_validator.validate_data(database_obj=database_connection,
                                                   table_name=data.value['target_table'],
                                                   table_schema=data.value['target_schema'],
                                                   file_path=data.value['file_path'])

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_xml_count_validation(self, database_connection):
        xml_data = jsonpath_ng.parse("$.flat_file[*].xml[*]").find(self.flat_file_data)
        for data in xml_data:
            self.flat_file_validator.validate_count(database_obj=database_connection,
                                                    table_name=data.value['target_table'],
                                                    table_schema=data.value['target_schema'],
                                                    file_path=data.value['file_path'])
