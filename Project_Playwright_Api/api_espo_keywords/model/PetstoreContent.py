from dataclasses import dataclass


@dataclass
class PetStoreContent:
    id: int
    name: str
    status: str
    category: Category

    def __init__(self, id: int, name: str, status: str, category_id: int, category_name: str):
        self.id = id
        self.name = name
        self.status = status
        self.category = Category(category_id, category_name)
