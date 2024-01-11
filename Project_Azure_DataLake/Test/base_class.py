import pytest
from Client.client_relational_database.db_connectors.client_mysql.mySQL import MySQLConnection
from Client.client_relational_database.db_connectors.client_postgres.postGres import PostgresConnection
from Client.client_relational_database.db_connectors.client_mssql.pyODBC import PyODBCConnection
from Project_Azure_DataLake.Config.config import Configuration
from Client.client_azure.connections.client_azure_data_lake import azure_datalake_connection


class BaseClass:
    # Reading configuration values from a JSON file
    config = Configuration()
    data_lake_connection = azure_datalake_connection(
        account_url=config.json_config("AzureDataLake").get("account_url"),
        tenant_id=config.json_config("AzureDataLake").get("tenant_id"),
        client_id=config.json_config("AzureDataLake").get("client_id"),
        client_secret=config.json_config("AzureDataLake").get("client_secret"))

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
