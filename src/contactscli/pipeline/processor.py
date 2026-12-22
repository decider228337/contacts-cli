"""Класс для последовательной обработки контактов."""

from collections.abc import Iterator

from contactscli.factories.filters import ContactFilter, ContactList


class ContactPipeline:
    """Конвейер для обработки телефонной книги."""

    def __init__(self, operations: list[ContactFilter]) -> None:
        """Инициализирует конвейер списком операций."""
        self._operations = operations.copy()

    def process(self, contacts: ContactList) -> ContactList:
        """Применяет операции к контактам и сортирует результат."""
        result = [contact.copy() for contact in contacts]

        for operation in self._operations:
            result = operation(result)

        return sorted(result, key=lambda contact: contact["name"].lower())

    def __len__(self) -> int:
        """Возвращает количество операций в конвейере."""
        return len(self._operations)

    def __iter__(self) -> Iterator[ContactFilter]:
        """Возвращает итератор по операциям конвейера."""
        return iter(self._operations)