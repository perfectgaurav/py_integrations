@echo off
REM Ensure the script stops on the first error encountered
setlocal EnableExtensions EnableDelayedExpansion


Set Test_Folder =espo_bdd_pytest_tests\steps

REM Check if pytest is installed
pip show pytest >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo pytest is not installed. Installing pytest...
    pip install pytest
    if %ERRORLEVEL% neq 0 (
        echo Failed to install pytest. Exiting.
        exit /b 1
    )
)

REM Check if pytest-xdist is installed
pip show pytest-xdist >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo pytest-xdist is not installed. Installing pytest-xdist...
    pip install pytest-xdist
    if %ERRORLEVEL% neq 0 (
        echo Failed to install pytest-xdist. Exiting.
        exit /b 1
    )
)

REM Number of CPU cores to use for parallel testing
set NUM_CORES=2

echo Running pytest with %NUM_CORES% parallel workers...

REM Run pytest with the specified number of parallel workers
pytest -n %NUM_CORES% %Test_Folder% > pytest.log

REM Capture the exit code of pytest
set EXIT_CODE=%ERRORLEVEL%

REM Display error messages from pytest.log if there were errors
if %EXIT_CODE% neq 0 (
    echo Error occurred. Check pytest.log for details.
    type pytest.log
)

REM Pause command to keep the window open after execution (optional)
pause

REM Return the exit code of pytest
exit /b %EXIT_CODE%
