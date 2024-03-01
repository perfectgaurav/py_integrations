import pytest
from Client.client_non_relational_database.connection.client_couch.couch import CouchDBConnection
from Client.client_non_relational_database.connection.client_mongodb.mongodb import MongoDBConnection
from Client.client_relational_database.connection.client_mssql.pyODBC import PyODBCConnection
from Client.client_relational_database.connection.client_mysql.mySQL import MySQLConnection
from Client.client_relational_database.connection.client_postgres.postGres import PostgresConnection
from Project_Non_Relational_Database.Config.config import Configuration


class BaseClass:
    config = Configuration()
    
    @pytest.fixture(scope='function')
    def database_connection(self, request):
        mongo_connection = MongoDBConnection()
        mongo_connection.mongo_connect(**self.config.json_config("connection"))
        relational_connection = self.database_instance(request.param)
        yield mongo_connection, relational_connection

    @pytest.fixture(scope='function')
    def couch_connection(self, request):
        couch_connection = CouchDBConnection()
        couch_connection.couch_connect(**self.config.json_config("Couch"))
        relational_connection = self.database_instance(request.param)
        yield couch_connection, relational_connection

    def database_instance(self, db_type):
        connections = {
            'PostGres': lambda: PostgresConnection(),
            'MySQL': lambda: MySQLConnection(),
            'MSSQL': lambda: PyODBCConnection()
        }
        conn = connections[db_type]()
        conn.connect(**self.config.json_config(db_type))
        return conn
