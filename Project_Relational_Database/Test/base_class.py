import pytest
from Client.client_relational_database.db_connectors.client_mysql.mySQL import MySQLConnection
from Client.client_relational_database.db_connectors.client_postgres.postGres import PostgresConnection
from Client.client_relational_database.db_connectors.client_mssql.pyODBC import PyODBCConnection
from Core.utilities.file_reader import read_file

from Project_Relational_Database.Config.config import Configuration


# Defining a base class
class BaseClass:
    # Reading database type from a JSON file
    query_reader = read_file('Project_Relational_Database\\Data\\query_input.csv')

    # Reading configuration values from a JSON file
    config = Configuration()

    # Close Connection
    @pytest.fixture(scope='function')
    def database_connection_source(self, request):
        connection = self.database_instance(request.param)
        yield connection
        connection.close()

    @pytest.fixture(scope='function')
    def database_connection_target(self, request):
        connection = self.database_instance(request.param)
        yield connection
        connection.close()

    # Create Connection
    def database_instance(self, database_type):
        connections = {
            'PostGres': lambda: PostgresConnection(),
            'MySQL': lambda: MySQLConnection(),
            'MSSQL': lambda: PyODBCConnection()
        }
        conn = connections[database_type]()
        conn.connect(**self.config.json_config(database_type))
        return conn
