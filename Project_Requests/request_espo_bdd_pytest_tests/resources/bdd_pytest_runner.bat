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

REM Archive the Reports directory if it exists
if exist "%REPORTS_DIR%\Allure\allure-results" (
    powershell.exe -Command "Add-Type -A 'System.IO.Compression.FileSystem'; [IO.Compression.ZipFile]::CreateFromDirectory('%REPORTS_DIR%\Allure\allure-results', '%ARCHIVE_DIR%\%ARCHIVE_NAME%')"
    rmdir /S /Q "%REPORTS_DIR%\Allure\allure-results"
)

REM Change directory to the project root
cd ../..

REM Run pytest for Get_AccountTest.py
pytest -v request_espo_bdd_pytest_tests/StepDefinition/GET_stepdefinition.py request_espo_bdd_pytest_tests/StepDefinition/POST_stepdefinition.py request_espo_bdd_pytest_tests/StepDefinition/PUT_stepdefinition.py request_espo_bdd_pytest_tests/StepDefinition/DELETE_stepdefinition.py  --alluredir=%REPORTS_DIR%\Allure\allure-results

REM Serve the allure results
allure serve %REPORTS_DIR%\Allure\allure-results
