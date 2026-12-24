"""Класс для последовательной обработки контактов."""

import logging
from collections.abc import Iterator

from contactscli.factories.filters import ContactFilter, ContactList


logger = logging.getLogger("contactscli")


class ContactPipeline:
    """Конвейер для обработки телефонной книги."""

    def __init__(self, operations: list[ContactFilter]) -> None:
        """Инициализирует конвейер списком операций."""
        self._operations = operations.copy()

    def process(self, contacts: ContactList) -> ContactList:
        """Применяет операции и сортирует контакты."""

        result = [contact.copy() for contact in contacts]

        logger.debug(
            "Начало конвейера: %d контактов",
            len(result)
        )

        for operation in self._operations:
            operation_name = getattr(
                operation,
                "__name__",
                type(operation).__name__
            )

            logger.debug(
                "Шаг '%s': до выполнения %d контактов",
                operation_name,
                len(result)
            )

            result = operation(result)

            logger.debug(
                "Шаг '%s': после выполнения %d контактов",
                operation_name,
                len(result)
            )

        result = sorted(
            result,
            key=lambda contact: contact["name"].lower()
        )

        logger.debug(
            "Конвейер завершён: %d контактов",
            len(result)
        )

        return result

    def __len__(self) -> int:
        """Возвращает количество операций в конвейере."""
        return len(self._operations)

    def __iter__(self) -> Iterator[ContactFilter]:
        """Возвращает итератор по операциям конвейера."""
        return iter(self._operations)