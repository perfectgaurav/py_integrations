import unittest

from Client.client_win.DriverFactory import AppConnection

from Project_Win.win_pageobjects.ordersPage import PageObject


class TestOrder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app_connection = AppConnection()
        cls.app = app_connection.start_app()
        cls.page = PageObject(cls.app,
                              r"C:\AQT_Projects\New folder\A2A.DRIVEN_PythonIntegrations\Project_Win\win_objectrepository\Resources\Orders.json")

    def test_maximize_window(self):
        self.page.create_order()

    @classmethod
    def tearDownClass(cls):
        cls.app.kill()
