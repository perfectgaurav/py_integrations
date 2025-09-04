from dataclasses import dataclass
from typing import List

from Project_Playwright_Api.api_espo_keywords.model.Account import Account


@dataclass
class AccountList:
    total: str
    list: List[Account]

    def get_accounts(self):
        return self.list

    def __str__(self):
        return f"[total={self.total}, list={self.list}]"
