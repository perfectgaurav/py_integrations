from Project_Mobile_IOS.project_wikipedia_ios_test.config.wiki_config import WikiConfig


class WikiConfigHolder:
    _instance = None  # Class-level attribute to hold the singleton instance

    @staticmethod
    def get_instance():
        # Static method to get the singleton instance of WikiConfigHolder
        if WikiConfigHolder._instance is None:
            # Create a new instance of WikiConfig if it doesn't exist
            WikiConfigHolder._instance = WikiConfig()
        # Return the singleton instance of WikiConfigHolder
        return WikiConfigHolder._instance
