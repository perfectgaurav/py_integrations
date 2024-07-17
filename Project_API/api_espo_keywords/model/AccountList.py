from typing import List
from Project_API.api_espo_keywords.model.Account import Account

class AccountList:
    def __init__(self, total: str = "", list: List[Account] = None):
        self.total = total
        self.list = list if list is not None else []

    def get_accounts(self) -> List[Account]:
        return self.list

    def get_total(self) -> str:
        return self.total
