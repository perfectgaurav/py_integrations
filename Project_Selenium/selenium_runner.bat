del ./Reports
pytest -v ./Test/test_login.py ./Test/test_edit.py --alluredir=./Reports/Allure/allure-results
allure serve ./Reports/Allure/allure-results