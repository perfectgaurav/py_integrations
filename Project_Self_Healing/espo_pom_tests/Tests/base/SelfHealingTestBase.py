from __future__ import annotations

import pytest

from self_healing.config import load_default_config
from self_healing.driver import SeleniumAbstractDriver


class SelfHealingTestBase:
    @pytest.fixture(autouse=True)
    def _setup_and_teardown(self):
        cfg = load_default_config()
        self.driver = SeleniumAbstractDriver(browser=cfg.browser)
        yield
        self.driver.cleanUp()


