"""Тесты фабрик фильтрации контактов."""

import unittest

from contactscli.factories.filters import (
    create_category_filter,
    create_email_domain_filter,
    create_name_search,
    create_pipeline,
)


class TestContactFactories(unittest.TestCase):
    """Проверка фабрик контактов."""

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
                "name": "Ивангай",
                "phone": "+7-900-100-00-02",
                "email": "ivan@gmail.com",
                "category": "работа",
                "added_at": "2026-02-20"
            },
            {
                "name": "Мария Сидорова",
                "phone": "+7-900-100-00-03",
                "email": "maria@gmail.com",
                "category": "учёба",
                "added_at": "2026-03-05"
            },
            {
                "name": "Анна Иванова",
                "phone": "+7-900-100-00-04",
                "email": "anna@example.com",
                "category": "личное",
                "added_at": "2026-04-10"
            }
        ]

    def test_category_filter(self) -> None:
        category_filter = create_category_filter("работа")
        result = category_filter(self.contacts)

        self.assertEqual(len(result), 2)
        self.assertTrue(
            all(contact["category"] == "работа" for contact in result)
        )

    def test_name_search(self) -> None:
        name_search = create_name_search("иван")
        result = name_search(self.contacts)

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "Иван Петров")

    def test_email_domain_filter(self) -> None:
        domain_filter = create_email_domain_filter("gmail.com")
        result = domain_filter(self.contacts)

        self.assertEqual(len(result), 2)
        self.assertTrue(
            all(
                contact["email"].endswith("@gmail.com")
                for contact in result
            )
        )

    def test_pipeline(self) -> None:
        pipeline = create_pipeline([
            create_category_filter("работа"),
            create_email_domain_filter("gmail.com")
        ])

        result = pipeline(self.contacts)

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "Ивангай")

    def test_original_contacts_unchanged(self) -> None:
        original = [contact.copy() for contact in self.contacts]

        pipeline = create_pipeline([
            create_category_filter("работа"),
            create_email_domain_filter("gmail.com")
        ])

        pipeline(self.contacts)

        self.assertEqual(self.contacts, original)


if __name__ == "__main__":
    unittest.main()