import xml.etree.ElementTree as ET


class LocatorLoader:
    def __init__(self, xml_file_path):
        self.xml_file_path = xml_file_path
        self.locators = self.load_locators()

    def load_locators(self):
        locators = {}
        tree = ET.parse(self.xml_file_path)
        root = tree.getroot()
        for element in root.findall('Element'):
            name = element.find('NameOfElement').text
            type_ = element.find('ElementProperty/Type').text
            value = element.find('ElementProperty/Value').text
            locators[name] = (type_, value)
        return locators

    def get_locator(self, element_name):
        return self.locators.get(element_name, (None, None))
