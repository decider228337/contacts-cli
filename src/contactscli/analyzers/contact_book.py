import csv
from collections.abc import Callable, Iterator
import json
from pathlib import Path
from contactscli.decorators import (
    count_calls,
    log_calls,
    measure_time,
)

"""Класс для хранения и анализа контактов."""


class ContactBook:
    """Телефонная книга для управления контактами."""

    def __init__(self, contacts: list[dict[str, str]]) -> None:
        self._contacts = [contact.copy() for contact in contacts]

    def __len__(self) -> int:
        """Возвращает количество контактов."""
        return len(self._contacts)

    def __str__(self) -> str:
        """Возвращает текстовое описание телефонной книги."""
        return f"Телефонная книга: {len(self)} контактов"

    def __iter__(self) -> Iterator[dict[str, str]]:
        """Возвращает итератор по контактам."""
        return iter(self._contacts)

    def __call__(
        self,
        operation: Callable[
            [list[dict[str, str]]],
            list[dict[str, str]]
        ]
    ) -> list[dict[str, str]]:
        """Применяет операцию к контактам и возвращает результат."""
        contacts = [contact.copy() for contact in self._contacts]
        return operation(contacts)

    def find_duplicates(self) -> list[list[dict[str, str]]]:
        """Находит группы контактов с одинаковыми email."""
        grouped: dict[str, list[dict[str, str]]] = {}

        for contact in self._contacts:
            email = contact["email"].strip().lower()

            if email:
                grouped.setdefault(email, []).append(contact)

        return [
            contacts
            for contacts in grouped.values()
            if len(contacts) > 1
        ]

    def group_by_category(
        self
    ) -> dict[str, list[dict[str, str]]]:
        """Группирует контакты по категориям."""
        grouped: dict[str, list[dict[str, str]]] = {}

        for contact in self._contacts:
            category = contact["category"]
            grouped.setdefault(category, []).append(contact)

        return grouped

    @log_calls
    @count_calls
    @measure_time
    def count_by_domain(self) -> dict[str, int]:
        """Подсчитывает количество контактов по доменам почты."""

        counts: dict[str, int] = {}

        for contact in self._contacts:
            email = contact["email"].strip().lower()

            _, separator, domain = email.rpartition("@")

            if not separator:
                continue

            counts[domain] = counts.get(domain, 0) + 1

        return counts

    @classmethod
    def from_json(cls, path: str | Path) -> "ContactBook":
        """Создаёт телефонную книгу из JSON-файла."""
        with Path(path).open("r", encoding="utf-8") as file:
            contacts = json.load(file)

        return cls(contacts)

    @classmethod
    def from_csv(cls, path: str | Path) -> "ContactBook":
        """Создаёт телефонную книгу из CSV-файла."""
        with Path(path).open(
            "r", encoding="utf-8", newline=""
        ) as file:
            reader = csv.DictReader(file)
            contacts = list(reader)

        return cls(contacts)