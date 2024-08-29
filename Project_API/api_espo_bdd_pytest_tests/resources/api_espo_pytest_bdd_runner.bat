@echo off
setlocal enabledelayedexpansion

REM Define paths and variables
set ROOT_DIR=C:\Driven_Reports
set REPORTS_DIR=%ROOT_DIR%\Reports
set ARCHIVE_DIR=%ROOT_DIR%\Archive_Reports
set ARCHIVE_NAME=Reports_%date:~-4,4%%date:~-10,2%%date:~-7,2%_%time:~0,2%%time:~3,2%%time:~6,2%.zip

REM Create the archive directory and reports directory if they don't exist
if not exist "%ARCHIVE_DIR%" (
    mkdir "%ARCHIVE_DIR%"
)
if not exist "%REPORTS_DIR%" (
    mkdir "%REPORTS_DIR%"
)

REM Delete the Reports directory if it exists
if exist "%ROOT_DIR%\Allure_Reports\allure-results" (
    rmdir /S /Q "%ROOT_DIR%\Allure_Reports\allure-results")

REM Change directory to the project root
cd ../..

REM Run pytest
pytest -v api_espo_bdd_pytest_tests/StepDefinition/GET_stepdefinition.py api_espo_bdd_pytest_tests/StepDefinition/POST_stepdefinition.py api_espo_bdd_pytest_tests/StepDefinition/PUT_stepdefinition.py api_espo_bdd_pytest_tests/StepDefinition/DELETE_stepdefinition.py --alluredir=%ROOT_DIR%\Allure_Reports\allure-results

REM Move environment.properties to allure-results
move /y environment.properties "%ROOT_DIR%\Allure_Reports\allure-results/"

REM Delete the Reports directory if it exists
if exist "%ROOT_DIR%\Allure_Reports\allure-results" (
    rmdir /S /Q "%ROOT_DIR%\Allure_Reports\allure-reports"
)

REM Generate the Allure report
call allure generate %ROOT_DIR%\Allure_Reports\allure-results -o %ROOT_DIR%\Allure_Reports\allure-reports --clean

REM Copy the history folder to allure-results
if exist "%ROOT_DIR%\Allure_Reports\allure-reports\history" (
    xcopy /E /I /Y "%ROOT_DIR%\Allure_Reports\allure-reports\history" "%ROOT_DIR%\Allure_Reports\allure-results\history"
)

REM Serve the allure results
allure serve %ROOT_DIR%\Allure_Reports\allure-results