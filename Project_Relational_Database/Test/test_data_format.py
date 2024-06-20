import jsonpath_ng
import pytest
from Client.client_relational_database.validators.validators_db_test.data_format_validator import DataFormatValidator
from Core.utilities.file_reader import read_file
from Project_Relational_Database.Test.base_class import BaseClass


class TestDataFormat(BaseClass):
    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.data_format_validator = DataFormatValidator(request)

    data_format = read_file('Project_Relational_Database\\espo_data\\MsSQL\\dataFormat.json')
    database_type = data_format['dbType']

    # espo_pom_tests for Date-Time validation
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_date_validation(self, database_connection_source):
        # Find date columns in the data_format using JSONPath
        date_column_list = jsonpath_ng.parse("$.format[*].date_time[*]").find(self.data_format)

        # Iterate over the date columns and perform date and time validation
        for column in date_column_list:
            self.data_format_validator.date_and_time_validation(database_obj=database_connection_source,
                                                                table_name=column.value['table_name'],
                                                                schema_name=column.value['schema'],
                                                                column_name=column.value['column'],
                                                                date_format=column.value['date_time_format'])

    # espo_pom_tests for Credit Debit Card validation
    @pytest.mark.skip(reason="Skipping credit card validation espo_pom_tests as we dont have actual credit card numbers.")
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_creditDebitCard_validation(self, database_connection_source):
        # Find credit/debit card columns in the data_format using JSONPath
        date_column_list = jsonpath_ng.parse("$.format[*].credit_debit_card[*]").find(self.data_format)

        # Iterate over the credit/debit card columns and perform validation
        for column in date_column_list:
            self.data_format_validator.credit_debit_card_validation(database_obj=database_connection_source,
                                                                    table_name=column.value['table_name'],
                                                                    schema_name=column.value['schema'],
                                                                    column_name=column.value['column'])

    # espo_pom_tests for Email validation
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_email_validation(self, database_connection_source):
        # Find email columns in the data_format using JSONPath
        date_column_list = jsonpath_ng.parse("$.format[*].e_Mail[*]").find(self.data_format)

        # Iterate over the email columns and perform validation
        for column in date_column_list:
            self.data_format_validator.email_validation(database_connection_source,
                                                        column.value['table_name'],
                                                        column.value['schema'], column.value['column'],
                                                        column.value['email_domain'])

    # espo_pom_tests for Phone Number validation
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_phone_number_validation(self, database_connection_source):
        # Find phone number columns in the data_format using JSONPath
        date_column_list = jsonpath_ng.parse("$.format[*].phone_number[*]").find(self.data_format)

        # Iterate over the phone number columns and perform validation
        for column in date_column_list:
            self.data_format_validator.phone_number_validation(database_connection_source,
                                                               column.value['table_name'],
                                                               column.value['schema'], column.value['column'])

    # espo_pom_tests for number format validation
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_number_format_validation(self, database_connection_source):
        # Find number validation columns in the data_format using JSONPath
        numbers_list = jsonpath_ng.parse("$.format[*].number_validation[*]").find(self.data_format)

        # Iterate over numbers and perform format validation
        for column in numbers_list:
            self.data_format_validator.number_format_validation(database_connection_source,
                                                                column.value['table_name'],
                                                                column.value['schema'], column.value['column'],
                                                                column.value['precision'])

    # espo_pom_tests for sequence generator logic validation
    @pytest.mark.parametrize("database_connection_source", [database_type], indirect=True)
    def test_sequence_generator_validation(self, database_connection_source):
        # Find sequence columns in the data_format using JSONPath
        data_list = jsonpath_ng.parse("$.format[*].sequence_generator[*]").find(self.data_format)

        # Iterate over the sequence columns and perform validation
        for column in data_list:
            self.data_format_validator.sequence_generator_validation(database_connection_source,
                                                                     column.value['table_name'],
                                                                     column.value['schema'],
                                                                     column.value['columns'],
                                                                     column.value['range_start'],
                                                                     column.value['range_upto'], column.value['prefix'],
                                                                     column.value['padlength'])
