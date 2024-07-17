class PhoneNumberData:
    def __init__(self, phone: str, type: str):
        self.phone_number = phone
        self.type = type
        self.primary = True

    def get_phone_number(self) -> str:
        return self.phone_number

    def set_phone_number(self, phone_number: str):
        self.phone_number = phone_number

    def is_primary(self) -> bool:
        return self.primary

    def set_primary(self, primary: bool):
        self.primary = primary

    def get_type(self) -> str:
        return self.type

    def set_type(self, type: str):
        self.type = type
