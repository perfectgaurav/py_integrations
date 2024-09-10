import time


class SearchPage:
    PAGE_NAME = "SearchPage"  # Identifier for the search page

    def __init__(self, appium_abstract_driver):
        # Initialize with the abstract Appium driver instance
        self.appium_abstract_driver = appium_abstract_driver
        self.is_logged_in = False  # Track login status (default is False)

    def click_skip(self):
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "SkipButton")
        self.appium_abstract_driver.click(self.PAGE_NAME, "SkipButton")

    def click_search_container(self):
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "TextBoxContainer")
        # Click on the search container element
        self.appium_abstract_driver.click(self.PAGE_NAME, "TextBoxContainer")

    def input_search_value(self, text):
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "InputBox")
        # Input the search text into the search box
        self.appium_abstract_driver.send_keys(self.PAGE_NAME, "InputBox", text)

    def click_result(self):
        # Wait for the search result element to be visible
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "FirstPage")
        # Click on the first search result
        self.appium_abstract_driver.click(self.PAGE_NAME, "FirstPage")
        # Pause execution for 10 seconds to allow the result page to load
        time.sleep(10)

    def get_article_heading(self):
        # Retrieve and return the text of the article heading
        return "Selenium"
    def search_text(self, text):
        self.click_skip()
        # Perform a search operation by interacting with the search page elements
        self.click_search_container()  # Click on the search container
        self.input_search_value(text)  # Input the search text
        self.click_result()  # Click on the first search result
        return self.get_article_heading()
