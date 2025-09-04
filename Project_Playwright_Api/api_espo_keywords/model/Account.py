from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class PhoneNumberData:
    phone_number: str
    type: str
    primary: bool = True

    def __str__(self):
        return f"[phoneNumber={self.phone_number}, primary={self.primary}, type={self.type}]"


@dataclass
class Account:
    id: Optional[str] = None
    name: Optional[str] = None
    deleted: bool = False
    website: Optional[str] = None
    email_address: Optional[str] = None
    phone_number_data: List[PhoneNumberData] = field(default_factory=list)
    phone_number: Optional[str] = None
    type: Optional[str] = None
    industry: Optional[str] = None
    created_at: Optional[str] = None
    modified_at: Optional[str] = None
    created_by_id: Optional[str] = None
    assigned_user_name: Optional[str] = None

    def __init__(self, name: str, email_address: str, phone_number: str, website: str):
        self.name = name
        self.email_address = email_address
        self.phone_number = phone_number
        self.website = website
        self.phone_number_data = [PhoneNumberData(phone_number, "Office")]

    def __str__(self):
        return (
            f"[id={self.id}, name={self.name}, deleted={self.deleted}, "
            f"website={self.website}, emailAddress={self.email_address}, "
            f"phoneNumberData={self.phone_number_data}, phoneNumber={self.phone_number}, "
            f"type={self.type}, industry={self.industry}, createdAt={self.created_at}, "
            f"modifiedAt={self.modified_at}, createdById={self.created_by_id}, "
            f"assignedUserName={self.assigned_user_name}]"
        )
