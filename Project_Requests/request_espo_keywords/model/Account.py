from typing import List


class PhoneNumberData:
    def __init__(self, number: str, type: str):
        self.number = number
        self.type = type


class Account:
    def __init__(self, name, email_address, phone_number, website):
        self.id = None
        self.name = name
        self.deleted = False
        self.website = website
        self.email_address = email_address
        self.phone_number = phone_number
        self.phone_number_data = [PhoneNumberData(phone_number, "Office")]
        self.type = None
        self.industry = None
        self.created_at = None
        self.modified_at = None
        self.created_by_id = None
        self.assigned_user_name = None

    def get_id(self) -> str:
        return self.id

    def set_id(self, id: str):
        self.id = id

    def get_phone_data(self) -> List[PhoneNumberData]:
        return self.phone_number_data

    def get_name(self) -> str:
        return self.name

    def set_name(self, name: str):
        self.name = name

    def is_deleted(self) -> bool:
        return self.deleted

    def set_deleted(self, deleted: bool):
        self.deleted = deleted

    def get_website(self) -> str:
        return self.website

    def set_website(self, website: str):
        self.website = website

    def get_email_address(self) -> str:
        return self.email_address

    def set_email_address(self, email_address: str):
        self.email_address = email_address

    def get_phone_number(self) -> str:
        return self.phone_number

    def set_phone_number(self, phone_number: str):
        self.phone_number = phone_number

    def get_type(self) -> str:
        return self.type

    def set_type(self, type: str):
        self.type = type

    def get_industry(self) -> str:
        return self.industry

    def set_industry(self, industry: str):
        self.industry = industry

    def get_created_at(self) -> str:
        return self.created_at

    def set_created_at(self, created_at: str):
        self.created_at = created_at

    def get_modified_at(self) -> str:
        return self.modified_at

    def set_modified_at(self, modified_at: str):
        self.modified_at = modified_at

    def get_created_by_id(self) -> str:
        return self.created_by_id

    def set_created_by_id(self, created_by_id: str):
        self.created_by_id = created_by_id

    def get_assigned_user_name(self) -> str:
        return self.assigned_user_name

    def set_assigned_user_name(self, assigned_user_name: str):
        self.assigned_user_name = assigned_user_name
