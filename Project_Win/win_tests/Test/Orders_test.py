import pytest
from Client.client_win.DriverFactory import AppConnection

from Project_Win.win_pageobjects.ordersPage import PageObject


@pytest.fixture(scope="class")
def setup_class(request):
    app_connection = AppConnection()
    request.cls.app, request.cls.main_window = app_connection.start_app()
    request.cls.page = PageObject(request.cls.app, request.cls.main_window,
                                  r"C:\AQT\Windows automation\Integration\A2A.DRIVEN_PythonIntegrations\Project_Win\win_objectrepository\Resources\Orders.json")
    yield
    request.cls.app.kill()


@pytest.mark.usefixtures("setup_class")
class TestOrder:
    def test_maximize_window(self):
        self.page.create_order()
