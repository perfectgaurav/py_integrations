from pathlib import Path
from typing import Dict


def _parse_properties(contents: str) -> Dict[str, str]:
    properties: Dict[str, str] = {}
    for raw_line in contents.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            key, value = line.split("=", 1)
            properties[key.strip()] = value.strip()
    return properties


class ProjectConfig:
    def __init__(self, props: Dict[str, str]):
        self._props = props

    def get(self, key: str, default: str | None = None) -> str | None:
        return self._props.get(key, default)

    @property
    def application_url(self) -> str:
        return self._props.get(
            "application.url",
            "http://10.127.129.52/SelfHealingPlayground/login.php",
        )

    @property
    def browser(self) -> str:
        return self._props.get("browser", "CHROME").upper()


def load_default_config() -> ProjectConfig:
    project_root = Path(__file__).resolve().parent.parent
    props_path = (
        project_root
        / "self_healing"
        / "resources"
        / "SelfHealingProjectConfig.properties"
    )
    if props_path.exists():
        contents = props_path.read_text(encoding="utf-8")
        props = _parse_properties(contents)
    else:
        props = {}
    return ProjectConfig(props)


