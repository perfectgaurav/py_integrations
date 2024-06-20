del Reports
pytest -v ./Bdd/features/login_test.feature  --alluredir=./Reports/Allure/allure-results
allure serve ./Reports/Allure/allure-results