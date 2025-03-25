from configparser import ConfigParser


class EspoConfig:
    def __init__(self, config_file="EspoConfig.properties"):
        self.config = ConfigParser()
        self.config.read(config_file)
        self._set_defaults()

    def _set_defaults(self):
        if not self.config.has_section('DEFAULT'):
            self.config['DEFAULT'] = {
                'username': 'admin',
                'password': '50811797',
                'base_url': 'https://nagarro.espocloud.com',
                'endpoints': '/api/v1/Account'
            }

    @property
    def username(self):
        return self.config['DEFAULT'].get('username', 'admin')

    @property
    def password(self):
        return self.config['DEFAULT'].get('password', '50811797')

    @property
    def base_url(self):
        return self.config['DEFAULT'].get('acc_url', 'https://nagarro.espocloud.com')

    @property
    def endpoints(self):
        return self.config['DEFAULT'].get('acc_url', '/api/v1/Account')

