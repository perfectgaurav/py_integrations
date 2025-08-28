from __future__ import annotations

from loguru import logger


class HomePage:
    PAGE_NAME = "HomePage"

    def __init__(self, selenium_client):
        self.selenium_client = selenium_client

    def inputUsername(self, username: str) -> None:
        self.selenium_client.element(self.PAGE_NAME, "username").send_keys(username)

    def inputPassword(self, password: str) -> None:
        self.selenium_client.element(self.PAGE_NAME, "password").send_keys(password)

    def login(self, username: str, password: str) -> None:
        self.inputUsername(username)
        self.inputPassword(password)
        self.selenium_client.element(self.PAGE_NAME, "login").click()

    def getLoggedInUsername(self) -> str:
        self.selenium_client.element(self.PAGE_NAME, "accountDropdown").click()
        return self.selenium_client.element(self.PAGE_NAME, "usernameHolder").text

    def openVersion0(self) -> None:
        logger.info("Navigating to self healing endpoint with no issues")
        self.selenium_client.go("http://10.127.129.52/SelfHealingPlayground/login.php")

    def openVersion1(self) -> None:
        logger.info("Navigating to self healing endpoint for algorithm 1")
        self.selenium_client.go(
            "http://10.127.129.52/SelfHealingPlayground/login_wrong_locators.php"
        )

    def openVersion2(self) -> None:
        logger.info("Navigating to self healing endpoint for algorithm 2")
        self.selenium_client.go(
            "http://10.127.129.52/SelfHealingPlayground/login_no_locators.php"
        )

    def openVersion3(self) -> None:
        logger.info("Navigating to self healing endpoint for algorithm 3")
        self.selenium_client.go(
            "http://10.127.129.52/SelfHealingPlayground/login_no_relatives.php"
        )

    def isLoggedIn(self) -> bool:
        return "index" in self.selenium_client.getCurrentUrl()


