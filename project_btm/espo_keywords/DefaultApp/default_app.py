from project_btm.espo_keywords.interface.web_ui import WebUI

# DefaultApp class to interact with the application using a Selenium driver
class DefaultApp:
    # Initialize the class with a Selenium abstract driver
    def __init__(self, selenium_abstract_driver):
        self.selenium_abstract_driver = selenium_abstract_driver

    # Method to create an instance of the WebUI class with the provided driver
    def web_ui(self):
        return WebUI(self.selenium_abstract_driver)
