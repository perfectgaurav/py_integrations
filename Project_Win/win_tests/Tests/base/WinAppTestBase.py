from Project_Win.win_tests.Config.Config_Holder import ConfigHolder
from Client.client_win.DriverFactory import AppConnection
from Project_Win.win_pageobjects.ordersPage import OrdersPage
from Project_Win.win_pageobjects.deletePage import DeletePage


class WinAppTestBase:

    def __init__(self):
        self.app = None
        self.main_window = None
        self.app_connection = AppConnection()
        self.app_path = ConfigHolder.get_instance().app_path
        self.window_title = ConfigHolder.get_instance().window_title

    def before_method(self):
        self.app, self.main_window = self.app_connection.start_app(self.app_path, self.window_title)
        self.orders_page = OrdersPage(self.app, self.main_window)
        self.delete_page = DeletePage(self.app, self.main_window)

    def after_method(self):
        if self.app:
            self.app.kill()
