from __future__ import annotations

from pathlib import Path
from typing import Any
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

from .object_repository_loader import ObjectRepository


BY_MAP = {
    "id": By.ID,
    "name": By.NAME,
    "xpath": By.XPATH,
    "css": By.CSS_SELECTOR,
    "linktext": By.LINK_TEXT,
    "partiallinktext": By.PARTIAL_LINK_TEXT,
    "tag": By.TAG_NAME,
    "classname": By.CLASS_NAME,
}


class SeleniumAbstractDriver:
    def __init__(self, browser: str = "CHROME"):
        self._driver = self._create_driver(browser)
        repo_dir = Path(__file__).resolve().parent / "object_repository"
        self._object_repo = ObjectRepository(repo_dir)
        # Lazy import flags for optional self-healing client package
        self._healing_client_loaded = False
        self._ElementProvider = None
        self._ElementProperty = None

    def _create_driver(self, browser: str):
        browser_upper = browser.upper()
        if browser_upper == "CHROME":
            options = ChromeOptions()
            options.add_argument("--start-maximized")
            driver = webdriver.Chrome(options=options)
            return driver
        raise ValueError(f"Unsupported browser: {browser}")

    # API compatibility with Java page object
    def go(self, url: str) -> None:
        self._driver.get(url)

    def element(self, page_name: str, element_name: str):
        locator_type, locator_value = self._object_repo.get_locator(page_name, element_name)
        by = BY_MAP.get(locator_type)
        if by is None:
            raise ValueError(f"Unsupported locator type: {locator_type}")
        try:
            return self._driver.find_element(by, locator_value)
        except NoSuchElementException:
            healed = self._attempt_self_heal(page_name, element_name, locator_type, locator_value)
            if healed is None:
                raise
            healed_by = BY_MAP.get(healed[0])
            if healed_by is None:
                raise ValueError(f"Unsupported healed locator type: {healed[0]}")
            return self._driver.find_element(healed_by, healed[1])

    def getCurrentUrl(self) -> str:
        return self._driver.current_url

    def cleanUp(self) -> None:
        try:
            self._driver.quit()
        except Exception:
            pass

    # Expose underlying driver if needed
    @property
    def driver(self) -> Any:
        return self._driver


    # --- Internal helpers ---
    def _attempt_self_heal(self, page_name: str, element_name: str, locator_type: str, locator_value: str):
        """
        Try to heal the locator using optional client package if available.
        Returns a tuple (locator_type, locator_value) on success, otherwise None.
        """
        if not self._ensure_healing_client_loaded():
            return None
        try:
            # Build ElementProperty from current locator
            element_property = self._ElementProperty(locator_type, locator_value)
            provider = self._ElementProvider()
            # Project name can be anything consistent; using 'SelfHealing'
            healed_property = provider.get_locator(
                "SelfHealing", page_name, element_name, element_property, self._driver
            )
            healed_type = healed_property.get_type()
            healed_value = healed_property.get_value()
            return healed_type.lower(), healed_value
        except Exception:
            return None

    def _ensure_healing_client_loaded(self) -> bool:
        """Attempt to import the client package types once."""
        if self._healing_client_loaded:
            return self._ElementProvider is not None and self._ElementProperty is not None
        self._healing_client_loaded = True
        try:
            from client_self_healing.element_provider import ElementProvider  # type: ignore
            from Core.weblocator.model.ElementProperty import ElementProperty  # type: ignore

            self._ElementProvider = ElementProvider
            self._ElementProperty = ElementProperty
            return True
        except Exception:
            # Client not installed or dependencies missing
            self._ElementProvider = None
            self._ElementProperty = None
            return False


