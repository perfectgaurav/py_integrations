from __future__ import annotations

import time

import pytest
from Project_Self_Healing.page_objects.home_page import HomePage
# from self_healing.page_objects.home_page import HomePage
from .base.SelfHealingTestBase import SelfHealingTestBase


class TestLogin(SelfHealingTestBase):
    @pytest.mark.smoke
    def test_login_v0_baseline(self):
        page = HomePage(self.driver)
        page.openVersion0()
        page.login("demo", "demo")
        time.sleep(1)
        assert page.isLoggedIn() is True

    @pytest.mark.smoke
    def test_login_v1_heal(self):
        page = HomePage(self.driver)
        page.openVersion1()
        page.login("demo", "demo")
        time.sleep(1)
        assert page.isLoggedIn() is True

    @pytest.mark.smoke
    def test_login_v2_heal(self):
        page = HomePage(self.driver)
        page.openVersion2()
        page.login("demo", "demo")
        time.sleep(1)
        assert page.isLoggedIn() is True

    @pytest.mark.smoke
    def test_login_v3_heal(self):
        page = HomePage(self.driver)
        page.openVersion3()
        page.login("demo", "demo")
        time.sleep(1)
        assert page.isLoggedIn() is True


