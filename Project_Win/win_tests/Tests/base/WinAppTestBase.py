
from Client.client_win.DriverFactory import AppConnection
from Project_Win.win_pageobjects.ordersPage import PageObject
from Client.client_win.WebLocatorsLoader import WebLocatorLoader


class WinAppTestBase:

    def __init__(self):
        self.app = None
        self.main_window = None
        self.page = None
        self.app_connection = AppConnection()
        self.web = WebLocatorLoader()

    def before_class(self):
        self.app, self.main_window = self.app_connection.start_app()
        self.page = PageObject(self.app, self.main_window)

    def after_class(self):
        if self.app:
            self.app.kill()
