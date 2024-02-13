import jsonpath_ng
import pytest
# from Client.client_non_relational_database.validators.data_validator import NonRelationalDataValidation
from Client.client_non_relational_database.validators.couchdb_data_validators import CouchDBDataValidation
from Core.utilities.file_reader import read_file
from Project_Non_Relational_Database.Test.base_class import BaseClass


class TestNonRelationalDataValidation(BaseClass):

    @pytest.fixture(autouse=True)
    def setup(self, request):
        self.data_validation = CouchDBDataValidation(request)

    couch_data_validation = read_file('Project_Non_Relational_Database\\Data\\CouchDB\\couchdataValidation.json')
    data_validation = read_file('Project_Non_Relational_Database\\Data\\MongoDB\\dataValidation.json')
    database_type = data_validation['database_type']
    data_list_csv = read_file("Project_Non_Relational_Database\\Data\\MongoDB\\datavalidation.csv",
                              return_csv_dictionaries=True)

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    @pytest.mark.parametrize("data_validation", [data_validation])
    def test_source_target_validation_using_json(self, database_connection, data_validation):
        mongo_connection, relational_connection = database_connection
        data_list = jsonpath_ng.parse("$.data_validation[*]").find(data_validation)
        for data in data_list:
            self.data_validation.mongodb_data_validation(relational_database_obj=relational_connection,
                                                         relational_database_query=data.value['relational_db_query'],
                                                         non_relational_database_obj=mongo_connection,
                                                         non_relational_database_name=data.value['database'],
                                                         non_relational_database_collection=data.value['collection'],
                                                         source_data_columns=data.value['source_columns'],
                                                         migrated_data_columns=data.value['migrated_columns'])

    @pytest.mark.parametrize("database_connection", [database_type], indirect=True)
    def test_source_target_validation_using_csv(self, database_connection):
        mongo_connection, relational_connection = database_connection
        for data in self.data_list_csv:
            source_columns = data['source_columns'].strip('"').split(', ')
            target_columns = data['migrated_columns'].strip('"').split(', ')
            self.data_validation.mongodb_data_validation(relational_database_obj=relational_connection,
                                                         relational_database_query=data['relational_db_query'],
                                                         non_relational_database_obj=mongo_connection,
                                                         non_relational_database_name=data['database'],
                                                         non_relational_database_collection=data['collection'],
                                                         source_data_columns=source_columns,
                                                         migrated_data_columns=target_columns)

