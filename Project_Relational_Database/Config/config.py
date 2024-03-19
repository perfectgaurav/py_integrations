from Core.utilities.file_reader import read_file


class Configuration:
    def __init__(self):

        # Load JSON meta_data from the config file
        self.json_data = read_file("Project_Relational_Database\\Config\\Resources\\config.json")
        self.properties_data = read_file(r"Project_Relational_Database\\Config\\Resources\\config.properties")

    # Defining a method to read values from the .properties Config file
    def properties_config(self, key):
        # Returning the key corresponding to the specified key in the "Config" section of the .properties file
        return self.properties_data.get("Config", key)

    # Defining a method to read values from the .json Config file
    def json_config(self, key):
        # Return the key corresponding to the given key
        return self.json_data[key]
