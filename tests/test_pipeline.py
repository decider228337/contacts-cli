"""Тесты класса ContactPipeline."""

import unittest

from contactscli.factories import (
    create_category_filter,
    create_email_domain_filter,
)
from contactscli.pipeline.processor import ContactPipeline


class TestContactPipeline(unittest.TestCase):
    """Проверка конвейера обработки контактов."""

    def setUp(self) -> None:
        self.contacts = [
            {
                "name": "Иван Петров",
                "phone": "+7-900-100-00-01",
                "email": "ivan@gmail.com",
                "category": "работа",
                "added_at": "2026-01-15"
            },
            {
                "name": "Мария Сидорова",
                "phone": "+7-900-100-00-02",
                "email": "maria@gmail.com",
                "category": "учёба",
                "added_at": "2026-02-20"
            },
            {
                "name": "Анна Иванова",
                "phone": "+7-900-100-00-03",
                "email": "anna@gmail.com",
                "category": "работа",
                "added_at": "2026-03-05"
            },
            {
                "name": "Дмитрий Волков",
                "phone": "+7-900-100-00-04",
                "email": "dmitry@example.com",
                "category": "работа",
                "added_at": "2026-04-10"
            }
        ]

        self.operations = [
            create_category_filter("работа"),
            create_email_domain_filter("gmail.com")
        ]

        self.pipeline = ContactPipeline(self.operations)

    def test_process(self) -> None:
        result = self.pipeline.process(self.contacts)

        names = [contact["name"] for contact in result]

        self.assertEqual(names, ["Анна Иванова", "Иван Петров"])

    def test_len(self) -> None:
        self.assertEqual(len(self.pipeline), 2)

    def test_iter(self) -> None:
        self.assertEqual(
            list(iter(self.pipeline)),
            self.operations
        )

    def test_original_contacts_unchanged(self) -> None:
        original = [contact.copy() for contact in self.contacts]

        self.pipeline.process(self.contacts)

        self.assertEqual(self.contacts, original)

    def test_empty_pipeline(self) -> None:
        pipeline = ContactPipeline([])

        result = pipeline.process(self.contacts)

        names = [contact["name"] for contact in result]

        self.assertEqual(
            names,
            [
                "Анна Иванова",
                "Дмитрий Волков",
                "Иван Петров",
                "Мария Сидорова"
            ]
        )


if __name__ == "__main__":
    unittest.main()