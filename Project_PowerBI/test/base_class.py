import inspect
from Client.client_selenium.selenium import SeleniumClient
from Core.utilities.logger_helper import setup_logging
from Project_PowerBI.config.config import Configuration
from Core.utilities.file_reader import get_absolute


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
