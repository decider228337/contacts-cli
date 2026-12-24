"""Тесты граничных случаев."""

import unittest

from pathlib import Path
from tempfile import TemporaryDirectory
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

    def test_json_rejects_non_list_root(self) -> None:
        """Проверяет ошибку, если корень JSON не является списком."""

        with TemporaryDirectory() as directory:
            path = Path(directory) / "contacts.json"
            path.write_text(
                '{"name": "Иван"}',
                encoding="utf-8"
            )

            with self.assertRaises(ValueError):
                ContactBook.from_json(path)

    def test_json_rejects_non_dict_contact(self) -> None:
        """Проверяет ошибку, если контакт не является словарём."""

        with TemporaryDirectory() as directory:
            path = Path(directory) / "contacts.json"
            path.write_text(
                '["Иван"]',
                encoding="utf-8"
            )

            with self.assertRaises(ValueError):
                ContactBook.from_json(path)

    def test_json_rejects_missing_fields(self) -> None:
        """Проверяет ошибку при отсутствии обязательных полей."""

        with TemporaryDirectory() as directory:
            path = Path(directory) / "contacts.json"
            path.write_text(
                '[{"name": "Иван"}]',
                encoding="utf-8"
            )

            with self.assertRaises(ValueError):
                ContactBook.from_json(path)

    def test_csv_rejects_missing_columns(self) -> None:
        """Проверяет CSV без обязательных столбцов."""

        with TemporaryDirectory() as directory:
            path = Path(directory) / "contacts.csv"

            path.write_text(
                "name,email\n"
                "Иван,ivan@example.com\n",
                encoding="utf-8"
            )

            with self.assertRaises(ValueError):
                ContactBook.from_csv(path)

    def test_csv_rejects_incomplete_row(self) -> None:
        """Проверяет CSV с недостающим значением."""

        with TemporaryDirectory() as directory:
            path = Path(directory) / "contacts.csv"

            path.write_text(
                "name,phone,email,category,added_at\n"
                "Иван,+79990000000,ivan@example.com,работа\n",
                encoding="utf-8"
            )

            with self.assertRaises(ValueError):
                ContactBook.from_csv(path)

    def test_empty_csv_returns_empty_book(self) -> None:
        """Проверяет загрузку пустого CSV-файла."""

        with TemporaryDirectory() as directory:
            path = Path(directory) / "contacts.csv"
            path.write_text("", encoding="utf-8")

            book = ContactBook.from_csv(path)

            self.assertEqual(len(book), 0)


if __name__ == "__main__":
    unittest.main()