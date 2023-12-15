import jsonpath_ng
import pytest

from Client.client_flatfile.validators_flat_file_test.flatfile_validation import FlatFileValidator
from Client.client_flatfile.validators_flat_file_test.xml_meta_data_validator import XmlMetaDataValidator
from Core.Util.file_reader import read_file, get_absolute
from Project_FlatFiles.Test.base_class import BaseClass


class TestXMLMetaData(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.xml_meta_data_validator = XmlMetaDataValidator(request)
        self.flat_file_validator = FlatFileValidator(request)

    # Reading Xml file path from json file
    xml_meta_data = read_file("Project_FlatFiles\\Data\\xmlMetaData.json")
    database_type = xml_meta_data['target_db']
    flat_file_data = read_file('Project_FlatFiles\\Data\\flatfile.json')

    # Test to check the valid xml file
    def test_xml_file(self):
        self.xml_meta_data_validator.validate_extension(file_path=get_absolute(self.xml_meta_data['file_path']),
                                                        expected_file_type="xml")

    # Test to validate file headers
    def test_validate_headers(self):
        data_list = jsonpath_ng.parse(f"$.format[*].file_headers[*]").find(self.xml_meta_data)
        for table in data_list:
            self.xml_meta_data_validator.validate_headers(file_path=get_absolute(self.xml_meta_data['file_path']),
                                                          headers=table.value['headers'])

    # Test to validate encoding of XML file
    def test_encoding_validation(self):
        self.xml_meta_data_validator.validate_encoding(file_path=get_absolute(self.xml_meta_data['file_path']))

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_xml_validation(self, database_connection):
        xml_data = jsonpath_ng.parse(f"$.flat_file[*].xml[*]").find(self.flat_file_data)
        for data in xml_data:
            self.flat_file_validator.validate_data(database_obj=database_connection,
                                                   table_name=data.value['target_table'],
                                                   table_schema=data.value['target_schema'],
                                                   file_path=data.value['file_path'])

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_xml_count_validation(self, database_connection):
        xml_data = jsonpath_ng.parse(f"$.flat_file[*].xml[*]").find(self.flat_file_data)
        for data in xml_data:
            self.flat_file_validator.validate_count(database_obj=database_connection,
                                                    table_name=data.value['target_table'],
                                                    table_schema=data.value['target_schema'],
                                                    file_path=data.value['file_path'])
