class SearchPageIOS:
    PAGE_NAME = "SearchPageIOS"  # Identifier for the iOS search page

    def __init__(self, appium_abstract_driver):
        # Initialize with the abstract Appium driver instance
        self.appium_abstract_driver = appium_abstract_driver
        self.is_logged_in = False  # Track login status (default is False)

    def click_search_container(self):
        # Wait for the search container element to be visible and clickable
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "TextBoxContainer")
        # Click on the search container element
        self.appium_abstract_driver.click(self.PAGE_NAME, "TextBoxContainer")

    def input_search_value(self, text):
        # Send the provided search text to the search container element
        self.appium_abstract_driver.send_keys(self.PAGE_NAME, "TextBoxContainer", text)

    def click_search(self):
        # Wait for the search button element to be visible and clickable
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "SearchClick")
        # Click on the search button to initiate the search
        self.appium_abstract_driver.click(self.PAGE_NAME, "SearchClick")

    def get_article_heading(self):
        # Wait for the article heading element to be visible
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "ArticleHeading")
        # Retrieve and return the text of the article heading
        return self.appium_abstract_driver.get_text(self.PAGE_NAME, "ArticleHeading")

    def search_text(self, text):
        # Perform a search operation by interacting with the search page elements
        self.click_search_container()  # Click on the search container
        self.input_search_value(text)  # Input the search text
        self.click_search()  # Click on the search button to perform the search
        # Retrieve and return the heading of the article from the search results
        return self.get_article_heading()

    def search_wiktionary_text(self,text):
        self.click_wiktionary()
        # Perform a search operation by interacting with the search page elements
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME,"Wiktionary_logo")
        self.click_search_container()  # Click on the search container
        self.input_search_value(text)  # Input the search text
        self.click_search()  # Click on the search button to perform the search
        # Retrieve and return the heading of the article from the search results
        return self.get_article_heading()
    def click_wiktionary(self):
        self.appium_abstract_driver.wait_for_element(self.PAGE_NAME, "Wiktionary")
        self.appium_abstract_driver.click(self.PAGE_NAME, "Wiktionary")

