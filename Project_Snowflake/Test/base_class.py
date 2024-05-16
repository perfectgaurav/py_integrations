import pytest
from Client.client_relational_database.connection.client_mssql.pyODBC import PyODBCConnection
from Client.client_relational_database.connection.client_mysql.mySQL import MySQLConnection
from Client.client_relational_database.connection.client_postgres.postGres import PostgresConnection
from Client.client_snowflake.connection.client_snowflake.snowflake import SnowflakeConnection
from Project_Snowflake.Config.config import Configuration


class BaseClass:

    config = Configuration()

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

    def database_instance(self, database_type):
        connections = {
            'PostGres': lambda: PostgresConnection(),
            'MySQL': lambda: MySQLConnection(),
            'MSSQL': lambda: PyODBCConnection(),
            'Snowflake': lambda: SnowflakeConnection()
        }
        conn = connections[database_type]()
        conn.connect(**self.config.json_config(database_type))
        return conn
