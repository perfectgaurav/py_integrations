import pytest
from Client.client_non_relational_database.connection.connection_mongodb import MongoDBConnection
from Client.client_relational_database.db_connectors.client_mssql.pyODBC import PyODBCConnection
from Client.client_relational_database.db_connectors.client_mysql.mySQL import MySQLConnection
from Client.client_relational_database.db_connectors.client_postgres.postGres import PostgresConnection
from Project_Non_Relational_Database.Config.config import Configuration


class BaseClass:
    config = Configuration()
    
    @pytest.fixture(scope='function')
    def database_connection(self, request):
        mongo_connection = MongoDBConnection()
        mongo_connection.mongo_connect(**self.config.json_config("connection"))
        relational_connection = self.database_instance(request.param)
        yield mongo_connection, relational_connection

    def database_instance(self, db_type):
        connections = {
            'PostGres': lambda: PostgresConnection(),
            'MySQL': lambda: MySQLConnection(),
            'MSSQL': lambda: PyODBCConnection()
        }
        conn = connections[db_type]()
        conn.connect(**self.config.json_config(db_type))
        return conn
