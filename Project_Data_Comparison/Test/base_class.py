import pytest
from Client.client_relational_database.db_connectors.client_mysql.mySQL import MySQLConnection
from Client.client_relational_database.db_connectors.client_postgres.postGres import PostgresConnection
from Client.client_relational_database.db_connectors.client_mssql.pyODBC import PyODBCConnection
from Project_Data_Comparison.Config.config import Configuration


class BaseClass:
    # Reading configuration values from a JSON file
    config = Configuration()

    @pytest.fixture(scope='function')
    def database_connection(self, request):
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
