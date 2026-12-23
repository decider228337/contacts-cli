"""Тесты граничных случаев."""

import unittest

from contactscli.analyzers import ContactBook
from contactscli.factories import (
    create_category_filter,
    create_name_search,
    create_pipeline,
)
from contactscli.pipeline import ContactPipeline


class TestEdgeCases(unittest.TestCase):
    """Проверка граничных случаев."""

    def test_empty_contacts_category_filter(self) -> None:
        """Проверяет фильтрацию пустого списка."""
        filter_func = create_category_filter("работа")

        self.assertEqual(filter_func([]), [])

    def test_empty_contacts_name_search(self) -> None:
        """Проверяет поиск в пустом списке."""
        search = create_name_search("иван")

        self.assertEqual(search([]), [])

    def test_empty_pipeline(self) -> None:
        """Проверяет конвейер без операций."""
        pipeline = ContactPipeline([])

        self.assertEqual(pipeline.process([]), [])
        self.assertEqual(len(pipeline), 0)

    def test_invalid_emails_are_ignored(self) -> None:
        """Проверяет пропуск некорректных адресов."""
        book = ContactBook([
            {"name": "Иван", "phone": "", "email": "invalid",
             "category": "работа", "added_at": ""},
            {"name": "Анна", "phone": "", "email": "",
             "category": "личное", "added_at": ""},
        ])

        self.assertEqual(book.count_by_domain(), {})

    def test_empty_pipeline_factory(self) -> None:
        """Проверяет фабрику пустого конвейера."""
        pipeline = create_pipeline([])

        contacts = [
            {"name": "Иван", "email": "ivan@example.com",
             "phone": "", "category": "работа", "added_at": ""}
        ]

        self.assertEqual(pipeline(contacts), contacts)


if __name__ == "__main__":
    unittest.main()