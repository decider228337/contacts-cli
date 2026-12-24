"""Тесты класса ContactBook."""

import unittest
import json
import tempfile
from pathlib import Path

from contactscli.analyzers.contact_book import ContactBook


class TestContactBook(unittest.TestCase):
    """Проверка методов телефонной книги."""

    def setUp(self) -> None:
        self.contacts = [
            {
                "name": "Иван Петров",
                "phone": "+7-900-100-00-01",
                "email": "ivan@example.com",
                "category": "работа",
                "added_at": "2026-01-15"
            },
            {
                "name": "Мария Сидорова",
                "phone": "+7-900-100-00-02",
                "email": "maria@gmail.com",
                "category": "учёба",
                "added_at": "2026-02-20"
            }
        ]
        self.book = ContactBook(self.contacts)

    def test_len(self) -> None:
        self.assertEqual(len(self.book), 2)

    def test_str(self) -> None:
        self.assertEqual(
            str(self.book),
            "Телефонная книга: 2 контактов"
        )

    def test_iter(self) -> None:
        self.assertEqual(
            list(iter(self.book)),
            self.contacts
        )

    def test_call(self) -> None:
        result = self.book(lambda contacts: [contact for contact in contacts
                                             if "Иван" in contact["name"]])

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "Иван Петров")

    def test_from_json(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "contacts.json"
            path.write_text(
                json.dumps(self.contacts, ensure_ascii=False),
                encoding="utf-8"
            )

            book = ContactBook.from_json(path)

            self.assertEqual(len(book), 2)
            self.assertEqual(
                list(book),
                self.contacts
            )

    def test_from_csv(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "contacts.csv"
            path.write_text(
                "name,phone,email,category,added_at\n"
                "Иван Петров,+7-900-100-00-01,"
                "ivan@example.com,работа,2026-01-15\n"
                "Мария Сидорова,+7-900-100-00-02,"
                "maria@gmail.com,учёба,2026-02-20\n",
                encoding="utf-8"
            )

            book = ContactBook.from_csv(path)

            self.assertEqual(len(book), 2)
            self.assertEqual(list(book), self.contacts)

    def test_find_duplicates(self) -> None:
        contacts = [contact.copy() for contact in self.contacts]

        contacts[1]["email"] = " IVAN@example.com "

        book = ContactBook(contacts)
        result = book.find_duplicates()

        self.assertEqual(len(result), 1)
        self.assertEqual(len(result[0]), 2)

    def test_group_by_category(self) -> None:
        result = self.book.group_by_category()

        self.assertEqual(
            set(result.keys()),
            {"работа", "учёба"}
        )
        self.assertEqual(len(result["работа"]), 1)
        self.assertEqual(len(result["учёба"]), 1)
        self.assertEqual(
            result["работа"][0]["name"],
            "Иван Петров"
        )

    def test_count_by_domain(self) -> None:
        result = self.book.count_by_domain()

        self.assertEqual(
            result,
            {
                "example.com": 1,
                "gmail.com": 1
            }
        )

    def test_iter_does_not_modify_internal_contacts(self) -> None:
        """Проверяет защиту контактов при итерации."""

        contact = next(iter(self.book))
        contact["name"] = "Новое имя"

        original = next(iter(self.book))

        self.assertEqual(
            original["name"],
            "Иван Петров"
        )


if __name__ == "__main__":
    unittest.main()
