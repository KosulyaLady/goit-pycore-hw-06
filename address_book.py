from __future__ import annotations
from collections import UserDict
from typing import List, Optional


class Field:
    """Базове поле запису."""
    def __init__(self, value: str) -> None:
        self.value = value

    def __str__(self) -> str:
        return str(self.value)


class Name(Field):
    """Поле імені (обовʼязкове)."""
    pass


class Phone(Field):
    """Поле телефону з валідацією на 10 цифр."""
    def __init__(self, value: str) -> None:
        self._validate(value)
        super().__init__(value)

    @staticmethod
    def _validate(value: str) -> None:
        if not (value.isdigit() and len(value) == 10):
            raise ValueError("Phone must contain exactly 10 digits")

    def set(self, new_value: str) -> None:
        self._validate(new_value)
        self.value = new_value


class Record:
    """Один контакт: імʼя + список телефонів."""
    def __init__(self, contact_title: str) -> None:
        self.name: Name = Name(contact_title)
        self.phones: List[Phone] = []

    def add_phone(self, phone: str) -> None:
        self.phones.append(Phone(phone))

    def remove_phone(self, phone: str) -> bool:
        for idx, ph in enumerate(self.phones):
            if ph.value == phone:
                self.phones.pop(idx)
                return True
        return False

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        for ph in self.phones:
            if ph.value == old_phone:
                ph.set(new_phone)
                return
        raise ValueError("Old phone not found")

    def find_phone(self, phone: str) -> Optional[str]:
        for ph in self.phones:
            if ph.value == phone:
                return ph.value
        return None

    def __str__(self) -> str:
        phones_str = "; ".join(p.value for p in self.phones) if self.phones else "—"
        return f"Contact name: {self.name.value}, phones: {phones_str}"


class AddressBook(UserDict):
    """Книга контактів (словник імʼя -> Record)."""

    def add_record(self, record_item: Record) -> None:
        self.data[record_item.name.value] = record_item

    def find(self, name_key: str) -> Optional[Record]:
        return self.data.get(name_key)

    def delete(self, name_key: str) -> None:
        self.data.pop(name_key, None)


if __name__ == "__main__":
    # Демонстрація роботи
    book = AddressBook()

    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")
    book.add_record(john_record)

    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів
    for contact_label, record_obj in book.data.items():
        print(record_obj)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    if john:
        john.edit_phone("1234567890", "1112223333")
        print(john)  # Contact name: John, phones: 1112223333; 5555555555

        # Пошук конкретного телефону
        found_phone = john.find_phone("5555555555")
        print(f"{john.name.value}: {found_phone}")  # 5555555555

    # Видалення запису Jane
    book.delete("Jane")
