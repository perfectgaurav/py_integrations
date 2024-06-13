del Reports
pytest -v ./Test/Get_AccountTest.py ./Test/Post_AccountTest.py ./Test/Put_AccountTest.py ./Test/Delete_AccountTest.py --alluredir=./Reports/Allure/allure-results
allure serve ./Reports/Allure/allure-results