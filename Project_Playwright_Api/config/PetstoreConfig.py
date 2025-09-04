from dataclasses import dataclass


@dataclass
class PetstoreConfig:
    base_url: str = "https://testespo.espocloud.com/api/v1/Account"
    user_endpoint: str = "Account"
    pet_endpoint: str = "pet"
    authorization: str = "Authorization"
    username: str = "admin"
    password: str = "50497519"
