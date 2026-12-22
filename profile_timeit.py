"""Профилирование режимов работы приложения."""

import timeit
from pathlib import Path
from statistics import median

from contactscli.analyzers import ContactBook
from main import (
    process_contacts,
    analyze_contacts,
    stats_contacts,
)


def main() -> None:
    """Сравнивает производительность режимов приложения."""

    book = ContactBook.from_json(
        Path("data/contacts.json")
    )

    operations = {
        "process": lambda: process_contacts(
            book,
            category="работа",
            domain="example.com"
        ),
        "analyze": lambda: analyze_contacts(
            book,
            query="иван"
        ),
        "stats": lambda: stats_contacts(book),
    }

    number = 1000
    repeats = 5

    print(f"Повторений за один замер: {number}")
    print(f"Количество замеров: {repeats}\n")

    for name, operation in operations.items():
        measurements = timeit.repeat(
            operation,
            number=number,
            repeat=repeats
        )

        elapsed = median(measurements)

        print(f"Режим: {name}")
        print(f"Среднее за вызов: {elapsed / number:.8f} сек.")
        print()


if __name__ == "__main__":
    main()