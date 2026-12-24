"""Класс для хранения и анализа контактов."""

import csv
from collections.abc import Callable, Iterator
import json
from pathlib import Path
from contactscli.decorators import (
    count_calls,
    log_calls,
    measure_time,
)


class ContactBook:
    """Телефонная книга для управления контактами."""

    def __init__(self, contacts: list[dict[str, str]]) -> None:
        """Инициализирует телефонную книгу списком контактов."""
        self._contacts = [contact.copy() for contact in contacts]

    def __len__(self) -> int:
        """Возвращает количество контактов."""
        return len(self._contacts)

    def __str__(self) -> str:
        """Возвращает текстовое описание телефонной книги."""
        return f"Телефонная книга: {len(self)} контактов"

    def __iter__(self) -> Iterator[dict[str, str]]:
        """Возвращает итератор по копиям контактов."""
        return iter(
            contact.copy()
            for contact in self._contacts
        )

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
                grouped.setdefault(email, []).append(contact.copy())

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
            grouped.setdefault(category, []).append(contact.copy())

        return grouped

    @count_calls
    @log_calls
    @measure_time
    def count_by_domain(self) -> dict[str, int]:
        """Подсчитывает количество контактов по доменам почты."""

        counts: dict[str, int] = {}

        for contact in self._contacts:
            email = contact["email"].strip().lower()

            local_part, separator, domain = email.rpartition("@")

            if (
                    not separator
                    or not local_part
                    or not domain
                    or "@" in local_part
                    or any(char.isspace() for char in email)
                    or domain.startswith(".")
                    or domain.endswith(".")
                    or ".." in domain
            ):
                continue

            counts[domain] = counts.get(domain, 0) + 1

        return counts

    @classmethod
    def from_json(cls, path: str | Path) -> "ContactBook":
        """Создаёт телефонную книгу из JSON-файла."""

        content = Path(path).read_text(encoding="utf-8")

        if not content.strip():
            return cls([])

        try:
            contacts = json.loads(content)
        except json.JSONDecodeError as error:
            raise ValueError(
                f"Некорректный JSON: {error.msg}"
            ) from error

        if not isinstance(contacts, list):
            raise ValueError(
                "JSON-файл должен содержать список контактов."
            )

        required_fields = {
            "name",
            "phone",
            "email",
            "category",
            "added_at",
        }

        for index, contact in enumerate(contacts, start=1):

            if not isinstance(contact, dict):
                raise ValueError(
                    f"Контакт №{index} должен быть словарём."
                )

            missing_fields = required_fields - contact.keys()

            if missing_fields:
                fields = ", ".join(sorted(missing_fields))
                raise ValueError(
                    f"В контакте №{index} отсутствуют поля: {fields}."
                )

            invalid_fields = [
                field
                for field in required_fields
                if not isinstance(contact[field], str)
            ]

            if invalid_fields:
                fields = ", ".join(sorted(invalid_fields))
                raise ValueError(
                    f"Некорректный тип полей контакта №{index}: {fields}."
                )

        return cls(contacts)

    @classmethod
    def from_csv(cls, path: str | Path) -> "ContactBook":
        """Создаёт телефонную книгу из CSV-файла."""

        with Path(path).open(
                "r", encoding="utf-8-sig", newline=""
        ) as file:

            first_line = file.readline()

            if not first_line.strip():
                return cls([])

            file.seek(0)

            reader = csv.DictReader(file)

            required_fields = {
                "name",
                "phone",
                "email",
                "category",
                "added_at",
            }

            missing_fields = required_fields - set(
                reader.fieldnames or []
            )

            if missing_fields:
                fields = ", ".join(sorted(missing_fields))
                raise ValueError(
                    f"В CSV отсутствуют столбцы: {fields}."
                )

            contacts = list(reader)

        for index, contact in enumerate(contacts, start=1):

            if None in contact:
                raise ValueError(
                    f"В строке №{index} слишком много значений."
                )

            missing_values = [
                field
                for field in required_fields
                if contact[field] is None
            ]

            if missing_values:
                fields = ", ".join(sorted(missing_values))
                raise ValueError(
                    f"В строке №{index} отсутствуют значения: {fields}."
                )

        return cls(contacts)