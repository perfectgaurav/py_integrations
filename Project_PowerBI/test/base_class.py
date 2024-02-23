import inspect

import pytest
from Client.client_relational_database.connection.client_mssql.pyODBC import PyODBCConnection
from Client.client_relational_database.connection.client_mysql.mySQL import MySQLConnection
from Client.client_relational_database.connection.client_postgres.postGres import PostgresConnection
from Client.client_selenium.selenium import SeleniumClient
from Core.utilities.file_reader import get_absolute
from Core.utilities.logger_helper import setup_logging
from Project_PowerBI.config.config import Configuration


class BaseClass:
    # Create a Configuration instance
    config = Configuration()

    caller_frame = inspect.stack()[1]
    # Extract the file path from the frame
    caller_file_path = caller_frame[1]
    project_path = caller_file_path

    browser_config = config.json_config("Browser")
    # Set up logger with a log file named 'test_log.log' and logger name 'Validator'
    logger = setup_logging('test_log.log', "Validator")

    # Get locator information from the specified XML file using GetLocator class
    locator_xml = get_absolute(browser_config["locator"], project_path)
    # Create a Selenium client with a base URL and browser type
    client = SeleniumClient(
        base_url=browser_config["base_url"],
        browser=browser_config["browser"])
    # Open the client's browser
    client.open()

    # Define a fixture for managing database connections
    @pytest.fixture(scope='function')
    def database_connection(self, request):
        # Create a database connection using the specified database type
        connection = self.database_instance(request.param)
        yield connection
        # Close the connection when the fixture goes out of scope
        connection.close()

    # Create a database instance based on the specified database type
    def database_instance(self, db_type):
        # Define a dictionary of database connection functions based on database type
        connections = {
            'PostGres': lambda: PostgresConnection(),
            'MySQL': lambda: MySQLConnection(),
            'MSSQL': lambda: PyODBCConnection()
        }
        # Get the appropriate connection function based on the database type
        conn = connections[db_type]()
        # Connect to the database using configuration from json_config
        conn.connect(**self.config.json_config(db_type))
        return conn
