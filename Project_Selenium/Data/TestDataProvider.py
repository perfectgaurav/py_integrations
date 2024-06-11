import os
import logging
import pandas as pd
from functools import wraps


class DataConfigHolder:
    # This class should provide access to the configurations similar to the Java version
    @staticmethod
    def get_instance():
        return DataConfigHolder()

    @property
    def csv_file_path(self):
        # Placeholder for actual CSV file path
        return "/path/to/csv/"

    @property
    def csv_delimiter(self):
        # Placeholder for actual CSV delimiter
        return ','


class CSVUtil:
    @staticmethod
    def read_csv(file_path, delimiter):
        return pd.read_csv(file_path, delimiter=delimiter).values.tolist()


class TestDataProvider:
    LOG = logging.getLogger(__name__)
    FILE_PATH = DataConfigHolder.get_instance().csv_file_path
    USER_DIRECTORY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    FILE_NAME = "CsvPomData.csv"
    DATA_FILE = os.path.join(USER_DIRECTORY, FILE_PATH, FILE_NAME)

    @staticmethod
    def data_provider(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            test_data = None
            TestDataProvider.LOG.info(f"Reading the data from the file: {TestDataProvider.FILE_NAME}")
            try:
                csv_data = CSVUtil.read_csv(TestDataProvider.DATA_FILE, DataConfigHolder.get_instance().csv_delimiter)
                test_data = csv_data[1:]  # Skipping the header
            except Exception as e:
                TestDataProvider.LOG.error(f"Unable to load data from file {TestDataProvider.DATA_FILE}: {str(e)}")

            # Wrapping the test function with the test data
            if test_data:
                for data_row in test_data:
                    func(*args, *data_row, **kwargs)

        return wrapper


# Setup logger
logging.basicConfig(level=logging.INFO)


