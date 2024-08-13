from project_btm.espo_keywords.Keywords.HomeKeyword import HomePage
from project_btm.espo_keywords.Keywords.LoginKeyword import LoginPage

# WebUI class to interact with different UI elements of the application using a Selenium driver
class WebUI:
    # Initialize the class with a Selenium abstract driver
    def __init__(self, selenium_abstract_driver):
        self.selenium_abstract_driver = selenium_abstract_driver

    # Method to create an instance of the LoginPage class with the provided driver
    def login_ui(self):
        return LoginPage(self.selenium_abstract_driver)

    # Method to create an instance of the HomePage class with the provided driver
    def home_ui(self):
        return HomePage(self.selenium_abstract_driver)
