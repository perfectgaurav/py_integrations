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

if not exist "%ROOT_DIR%\Allure_Reports\allure-results" (
    mkdir "%ROOT_DIR%\Allure_Reports\allure-results"
)

REM Delete the Reports directory if it exists
if exist "%ROOT_DIR%\Allure_Reports\allure-results" (
    rmdir /S /Q "%ROOT_DIR%\Allure_Reports\allure-results")

REM Run Behave tests with Allure formatter
REM behave Project_Requests/request_espo_bdd_behave_tests/features/get_feature/get_request.feature Project_Requests/request_espo_bdd_behave_tests/features/post_feature/post_request.feature Project_Requests/request_espo_bdd_behave_tests/features/delete_feature/delete_request.feature Project_Requests/request_espo_bdd_behave_tests/features/put_feature/put_request.feature -f allure_behave.formatter:AllureFormatter -o %REPORTS_DIR%\Allure\allure-results
behave Project_Selenium/espo_bdd_behave_tests/features/login_feature/login_test.feature Project_Selenium/espo_bdd_behave_tests/features/account_feature/account_test.feature

REM Step 1: Create the environment.txt file using echo commands
(
echo URL: https://ngro.espocloud.eu
echo Browser: Chrome
echo Environment: QA
) > "%ROOT_DIR%\Allure_Reports\allure-results\environment.properties"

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