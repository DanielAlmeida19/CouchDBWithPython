from datetime import date


class Address:
    def __init__(
            self,
            street: str | None,
            city: str | None
    ) -> None:
        self._street = street
        self._city = city

    def to_dict(self) -> dict:
        return {
            "street": self._street,
            "city": self._city
        }


class Contact:
    def __init__(
            self,
            phone: str | None,
            email: str | None
    ) -> None:
        self._phone = phone
        self._email = email

    def to_dict(self) -> dict:
        return {
            "phone": self._phone,
            "email": self._email
        }


class Person:
    def __init__(
            self,
            id: str | None = None,
            rev: str | None = None,
            name: str | None = None,
            birthday: date | None = None,
            contact: Contact | None = None,
            address: list[Address] | None = [],
    ) -> None:
        self._id = id
        self._rev = rev
        self._name: str | None = name
        self._birthday = birthday
        self._contact = contact
        self._address: list[Address] | None = address

    def to_dict(self) -> dict:
        return {
            "_id": self._id if self._id else None,
            "_rev": self._rev if self._rev else None,
            "name": self._name,
            "birthday": self._birthday.isoformat() if self._birthday else None,
            "contact": self._contact.to_dict() if self._contact else None,
            "address": [addr.to_dict() for addr in self._address]
            if self._address else []
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Person':
        return cls(
            id=data.get("_id") if data.get("_id") else None,
            rev=data.get("_rev") if data.get("_rev") else None,
            name=data.get("name"),
            birthday=date.fromisoformat(
                data["birthday"]) if data.get("birthday") else None,
            contact=Contact(**data["contact"]
                            ) if data.get("contact") else None,
            address=[Address(**a) for a in data.get("address", [])]
        )
