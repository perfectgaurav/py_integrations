from pydantic import BaseSettings, Field, AnyHttpUrl
from enum import Enum
import toml

class Browser(str, Enum):
    CHROME = "CHROME"
    FIREFOX = "FIREFOX"

class EspoConfig(BaseSettings):
    initiate_class_driver: bool = Field(True)
    application_url: AnyHttpUrl = Field("http://10.127.129.52/espocrm/")
    initialize_selenium_grid: bool = Field(False)
    initiate_browser: Browser = Field(Browser.CHROME)
    grid_url: AnyHttpUrl = Field("http://localhost:4444/wd/hub")
    application_name: str = Field("ESPOCRM")
    sikuli_screenshot_path: str = Field("\\src\\main\\resources\\TestData\\images")

    @classmethod
    def from_toml(cls, file_path: str):
        config_data = toml.load(file_path)
        return cls(**config_data['settings'])



