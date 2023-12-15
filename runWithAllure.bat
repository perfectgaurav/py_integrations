call .\venv\Scripts\activate
pytest -v --color=no Project_Relational_Database/Test/test_meta_data.py --alluredir=./Reports/Allure/allure-results
pytest -v --color=no Project_Relational_Database/Test/test_data_format.py --alluredir=./Reports/Allure/allure-results
pytest -v --color=no Project_Relational_Database/Test/test_scd.py --alluredir=./Reports/Allure/allure-results
pytest -v --color=no Project_Relational_Database/Test/test_data_validation.py --alluredir=./Reports/Allure/allure-results
pytest -v --color=no Project_Relational_Database/Test/test_api_data.py --alluredir=./Reports/Allure/allure-results
pytest -v --color=no Project_PowerBI/test/test_powerbi.py --alluredir=./Reports/Allure/allure-results
pytest -v --color=no Project_FlatFiles/Test/test_data_validation.py --alluredir=./Reports/Allure/allure-results
pytest -v --color=no Project_FlatFiles/Test/test_excel_meta_data.py --alluredir=./Reports/Allure/allure-results
pytest -v --color=no Project_FlatFiles/Test/test_json_meta_data.py --alluredir=./Reports/Allure/allure-results
pytest -v --color=no Project_FlatFiles/Test/test_xml_meta_data.py --alluredir=./Reports/Allure/allure-results
pytest -v --color=no Project_Non_Relational_Database/Test/test_non_relational_data_validation.py --alluredir=./Reports/Allure/allure-results
allure serve ./Reports/Allure/allure-results