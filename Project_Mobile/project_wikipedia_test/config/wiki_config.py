class WikiConfig:
    def __init__(self):
        self.application_type = "AndroidNativeApp"  # Type of application being tested

        # Configuration for Android native application testing
        self.platform_name = "Android"  # Platform on which the app is running
        self.device_name = "emulator-5554"  # Unique identifier for the Android device
        self.app = r"E:\appium_code after demo\A2A.DRIVEN_PythonIntegrations\Project_Mobile\project_wikipedia_test\resources\wikiLatest.apk" # Path to the APK file of the Wikipedia app
        self.app_package = "org.wikipedia"  # Package name of the Wikipedia app
        self.app_activity = "org.wikipedia.main.MainActivity"  # Main activity of the Wikipedia app
        self.automation_name = "UiAutomator2"  # Automation engine used for testing
        self.platform_version = "12"  # Version of the Android OS
        self.no_reset = False  # Do not reset the app state between sessions
