from __future__ import annotations

from pathlib import Path
from typing import Dict, Tuple
from lxml import etree


Locator = Tuple[str, str]


class ObjectRepository:
    def __init__(self, base_dir: Path):
        self.base_dir = base_dir
        self._cache: Dict[str, Dict[str, Locator]] = {}

    def load_page(self, page_name: str) -> Dict[str, Locator]:
        key = page_name.lower()
        if key in self._cache:
            return self._cache[key]

        xml_path = self.base_dir / f"{page_name}.xml"
        if not xml_path.exists():
            raise FileNotFoundError(f"Object repository not found: {xml_path}")

        tree = etree.parse(str(xml_path))
        root = tree.getroot()
        elements: Dict[str, Locator] = {}
        for elem in root.findall("Element"):
            name_node = elem.find("NameOfElement")
            prop_node = elem.find("ElementProperty")
            if name_node is None or prop_node is None:
                continue
            type_node = prop_node.find("Type")
            value_node = prop_node.find("Value")
            if type_node is None or value_node is None:
                continue
            name = (name_node.text or "").strip()
            locator_type = (type_node.text or "").strip().lower()
            locator_value = (value_node.text or "").strip()
            if name:
                elements[name] = (locator_type, locator_value)
        self._cache[key] = elements
        return elements

    def get_locator(self, page_name: str, element_name: str) -> Locator:
        page_map = self.load_page(page_name)
        try:
            return page_map[element_name]
        except KeyError as exc:
            raise KeyError(
                f"Locator not found for {page_name}.{element_name}"
            ) from exc


