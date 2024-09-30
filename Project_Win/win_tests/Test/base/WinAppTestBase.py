from Client.client_win.DriverFactory import AppConnection
from Project_Win.win_pageobjects.ordersPage import PageObject


class WinAppTestBase:
    def __init__(self):
        self.app = None
        self.main_window = None
        self.page = None
        self.app_connection = AppConnection()

    def before_class(self):
        # Start the application
        self.app, self.main_window = self.app_connection.start_app()

        # Initialize the page object with the path to the object repository
        self.page = PageObject(self.app, self.main_window,
                               "C:\\Users\\sanyamgupta\\OneDrive - Nagarro\\AQT PROJECT\\Windows Automation\\Integration\\A2A.DRIVEN_PythonIntegrations\\Project_Win\\win_objectrepository\\Resources\\Orders.json")

    def after_class(self):
        if self.app:
            self.app.kill()
