class WikiConfig:
    def __init__(self):
        self.application_type = "BrowserStackIosWebApp"  # Type of application being tested on BrowserStack

        # Configuration for BrowserStack iOS web application testing
        self.user_name = "mohitsharma_34IS59"  # BrowserStack username
        self.access_key = "a586kzUby7ohgQa1nxkA"  # BrowserStack access key
        self.project_name = "My Appium Project"  # Name of the Appium project
        self.build_name = "Wikipedia Web Test"  # Name of the build
        self.session_name = "Wikipedia Search Test on Safari"  # Name of the session
        self.device_name_ios = "iPhone 12"  # Device name for testing
        self.os_version = "14.0"  # Version of iOS
        self.browser_name = "safari"  # Browser to be used for testing
        self.application_url = "https://www.wikipedia.org/"  # URL of the Wikipedia website
