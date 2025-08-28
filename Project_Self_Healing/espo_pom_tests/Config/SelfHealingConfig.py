from dataclasses import dataclass
from self_healing.config import load_default_config


@dataclass
class SelfHealingConfigHolder:
    application_url: str
    browser: str


def load_config() -> SelfHealingConfigHolder:
    cfg = load_default_config()
    return SelfHealingConfigHolder(
        application_url=cfg.application_url,
        browser=cfg.browser,
    )


