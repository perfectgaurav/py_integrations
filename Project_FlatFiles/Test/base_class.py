import pytest
from Client.client_relational_database.db_connectors.client_mysql.mySQL import MySQLConnection
from Client.client_relational_database.db_connectors.client_mssql.pyODBC import PyODBCConnection
from Client.client_relational_database.db_connectors.client_postgres.postGres import PostgresConnection
from Project_Relational_Database.Config.config import Configuration


class BaseClass:
    # Reading configuration values from a JSON file
    config = Configuration()

    @pytest.fixture(scope='function')
    def database_connection(self):
        connection = self.database_instance()
        yield connection
        connection.close()

    def database_instance(self):
        connections = {
            'PostGres': lambda: PostgresConnection(),
            'MySQL': lambda: MySQLConnection(),
            'MSSQL': lambda: PyODBCConnection()
        }
        conn = connections[self.database_type]()
        conn.connect(**self.config.json_config(self.database_type))
        return conn
