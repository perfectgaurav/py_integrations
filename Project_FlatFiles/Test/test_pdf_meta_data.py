import pytest
import jsonpath_ng
from Project_FlatFiles.Test.base_class import BaseClass
from Client.client_flatfile.validators_flat_file_test.pdf_meta_data_validator import \
    PdfMetaDataValidator


@pytest.fixture(scope="class")
def setup(request):
    request.cls.pdf_meta_data_validator = PdfMetaDataValidator(request)


@pytest.mark.usefixtures("setup")
class TestMetaData(BaseClass):

    # Test to validate file extension
    def test_get_file_extension(self):
        self.pdf_meta_data_validator.validate_pdf(file_path=self.pdf_file_path)

    # Test to validate file properties
    def test_file_properties(self):
        data_list = jsonpath_ng.parse(f"$.format[*].file_properties[*]").find(self.pdf_meta_data)
        for data in data_list:
            self.pdf_meta_data_validator.validate_pdf_properties(file_path=self.pdf_file_path,
                                                                 Title=data.value['title'],
                                                                 Author=data.value['author'],
                                                                 Subject=data.value['subject'],
                                                                 Creator=data.value['creator'],
                                                                 Producer=data.value['producer'],
                                                                 Created_On=data.value['created_on'],
                                                                 Modified_Date=data.value['modified_data'])
