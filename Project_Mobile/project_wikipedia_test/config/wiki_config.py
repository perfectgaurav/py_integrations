class WikiConfig:
    def __init__(self):
        # Configuration for Android native application testing
        # self.application_type = "AndroidNativeApp"  # Type of application being tested
        # self.platform_name = "Android"  # Platform on which the app is running
        # self.device_name = "1905264510BA02TP"  # Unique identifier for the Android device
        # self.app = r"C:\Users\mohitsharma08\Downloads\wikipedia-2-7-50490-r-2024-05-28.apk"  # Path to the APK file of the Wikipedia app
        # self.app_package = "org.wikipedia"  # Package name of the Wikipedia app
        # self.app_activity = "org.wikipedia.main.MainActivity"  # Main activity of the Wikipedia app
        # self.automation_name = "UiAutomator2"  # Automation engine used for testing
        # self.platform_version = "11"  # Version of the Android OS
        # self.no_reset = True  # Do not reset the app state between sessions

        # Configuration for BrowserStack iOS web application testing
        self.application_type = "BrowserStackIosWebApp"  # Type of application being tested on BrowserStack
        self.user_name = "mohitsharma_34IS59"  # BrowserStack username
        self.access_key = "a586kzUby7ohgQa1nxkA"  # BrowserStack access key
        self.project_name = "My Appium Project"  # Name of the Appium project
        self.build_name = "Wikipedia Web Test"  # Name of the build
        self.session_name = "Wikipedia Search Test on Safari"  # Name of the session
        self.device_name = "iPhone 12"  # Device name for testing
        self.os_version = "14.0"  # Version of iOS
        self.browser_name = "safari"  # Browser to be used for testing
        self.application_url = "https://www.wikipedia.org/"  # URL of the Wikipedia website
