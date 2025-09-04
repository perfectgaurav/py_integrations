class SelfHealingConfig:
    def __init__(self):
        # Initialize configuration parameters
        self.username = "admin"
        self.password = "admin"
        self.application_url0 = "http://10.127.129.52/SelfHealingPlayground/login.php"
        self.application_url1 = "http://10.127.129.52/SelfHealingPlayground/login_wrong_locators.php"
        self.application_url2 = "http://10.127.129.52/SelfHealingPlayground/login_no_locators.php"
        self.application_url3 = "http://10.127.129.52/SelfHealingPlayground/login_no_relatives.php"
        self.initiate_browser = "CHROME"
        self.page_title = "EspoCRM"
        self.edit_test = 'Mona Mary'
        self.logs_directory = 'Logs'
        self.environment = 'QA'
        self.video_output_file = "TestVideo.avi"
