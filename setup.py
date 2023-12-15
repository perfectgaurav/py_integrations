# This script sets up the package distribution for a2aDriven.
# It defines the required packages, dependencies and console script entry point.
# To run the console script, use the command "myproject" in the terminal.
from setuptools import setup, find_packages

setup(  # to setup customized_report
    name='A2A.DRIVEN_PythonIntegrations',
    author='sanyam.gupta@nagarro.com',
    version='1.0.0',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "configparser",
        "mysql",
        "mysql-connector-python",
        "multipledispatch",
        "pyodbc",
        "psycopg2",
        "pytest",
        "setuptools",
        "allure-pytest",
        "jsonpath-ng",
        "pytest-check",
        "xlrd",
        "openpyxl",
        "pandas",
        "requests",
        "PyPDF2",
        "selenium",
        "tabula"
    ]
    #
    # # Dependencies include configparser, mysql-connector, psycopg2-binary, pyodbc, allure-pytest, pyhamcrest, behave,
    # # and pytest etc.
    #
    # entry_points={
    #     'console_scripts': [
    #         'myproject=myproject.__main__:main'
    #     ]
    # }
)
