class Student:
    """Клас, що представляє студента групи."""

    def __init__(self, name="", phone="", email="", address=""):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    def to_dict(self):
        """Повертає словник для серіалізації."""
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "address": self.address,
        }

    @classmethod
    def from_dict(cls, data):
        """Створює об'єкт Student зі словника."""
        return cls(
            name=data.get("name", ""),
            phone=data.get("phone", ""),
            email=data.get("email", ""),
            address=data.get("address", ""),
        )

    def __str__(self):
        return f"{self.name} | {self.phone} | {self.email} | {self.address}"

    def __repr__(self):
        return f"Student({self.name!r}, {self.phone!r}, {self.email!r}, {self.address!r})"

    def __eq__(self, other):
        if not isinstance(other, Student):
            return False
        return self.to_dict() == other.to_dict()