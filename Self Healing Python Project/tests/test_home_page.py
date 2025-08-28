from __future__ import annotations

import os
import pytest

from self_healing.config import load_default_config
from self_healing.driver import SeleniumAbstractDriver
from self_healing.page_objects.home_page import HomePage


USERNAME = "automationpractice"
PASSWORD = "automationpractice"


@pytest.fixture
def driver():
    config = load_default_config()
    browser = config.browser
    drv = SeleniumAbstractDriver(browser)
    try:
        yield drv
    finally:
        drv.cleanUp()


def _toggle_self_healing(default: str):
    # Placeholder for parity with Java's CoreConfig self-healing flag
    os.environ.setdefault("SH", default)


def test_login_version0(driver):
    _toggle_self_healing("false")
    home = HomePage(driver)
    home.openVersion0()
    home.login(USERNAME, PASSWORD)
    assert home.isLoggedIn()
    assert home.getLoggedInUsername() == USERNAME


def test_login_version1(driver):
    _toggle_self_healing("true")
    home = HomePage(driver)
    home.openVersion1()
    home.login(USERNAME, PASSWORD)
    assert home.isLoggedIn()
    assert home.getLoggedInUsername() == USERNAME


def test_login_version2(driver):
    _toggle_self_healing("true")
    home = HomePage(driver)
    home.openVersion2()
    home.login(USERNAME, PASSWORD)
    assert home.isLoggedIn()
    assert home.getLoggedInUsername() == USERNAME


def test_login_version3(driver):
    _toggle_self_healing("true")
    home = HomePage(driver)
    home.openVersion3()
    home.login(USERNAME, PASSWORD)
    assert home.isLoggedIn()
    assert home.getLoggedInUsername() == USERNAME


