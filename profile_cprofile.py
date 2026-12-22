"""Профилирование режимов приложения через cProfile."""

import cProfile
import pstats
from io import StringIO
from pathlib import Path

from contactscli.analyzers import ContactBook
from main import (
    process_contacts,
    analyze_contacts,
    stats_contacts,
)


def main() -> None:
    book = ContactBook.from_json(
        Path("data/contacts.json")
    )

    operations = {
        "process": lambda: process_contacts(
            book, "работа", "example.com"
        ),
        "analyze": lambda: analyze_contacts(
            book, "иван"
        ),
        "stats": lambda: stats_contacts(book),
    }

    output_path = Path("data/profile_cprofile.txt")

    with output_path.open("w", encoding="utf-8") as file:
        for name, operation in operations.items():
            profiler = cProfile.Profile()
            profiler.runcall(operation)

            stream = StringIO()

            stats = pstats.Stats(
                profiler,
                stream=stream
            )
            stats.strip_dirs().sort_stats("cumulative")
            stats.print_stats(5)

            file.write(f"Режим: {name}\n")
            file.write(stream.getvalue())
            file.write("\n\n")

    print(f"Результаты сохранены: {output_path}")


if __name__ == "__main__":
    main()