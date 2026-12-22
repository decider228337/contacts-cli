"""Точка входа консольного приложения."""

import argparse
import csv
import json
import sys
from pathlib import Path

from contactscli.analyzers import ContactBook
from contactscli.factories import (
    create_category_filter,
    create_email_domain_filter,
    create_name_search,
)
from contactscli.logger import setup_logging
from contactscli.pipeline import ContactPipeline


def parse_args() -> argparse.Namespace:
    """Создаёт парсер и обрабатывает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Консольная система управления контактами."
    )

    parser.add_argument(
        "-i", "--input",
        type=Path,
        required=True,
        help="Путь к входному файлу JSON или CSV."
    )

    parser.add_argument(
        "-o", "--output",
        type=Path,
        required=True,
        help="Путь к выходному файлу."
    )

    parser.add_argument(
        "-m", "--mode",
        choices=["process", "analyze", "stats"],
        required=True,
        help="Режим работы программы."
    )

    parser.add_argument(
        "--category",
        type=str,
        help="Категория контактов для фильтрации."
    )

    parser.add_argument(
        "--search",
        type=str,
        help="Имя для поиска контактов."
    )

    parser.add_argument(
        "--domain",
        type=str,
        help="Домен электронной почты для фильтрации."
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Включить подробный вывод."
    )

    return parser.parse_args()


def process_contacts(
    book: ContactBook,
    category: str | None = None,
    domain: str | None = None
) -> list[dict[str, str]]:
    """Фильтрует и сортирует контакты."""

    operations = []

    if category:
        operations.append(create_category_filter(category))

    if domain:
        operations.append(create_email_domain_filter(domain))

    pipeline = ContactPipeline(operations)

    return pipeline.process(list(book))


def analyze_contacts(
    book: ContactBook,
    query: str | None = None
) -> list[dict[str, str]]:
    """Ищет контакты по имени."""

    if query:
        search = create_name_search(query)
        return book(search)

    return list(book)


def stats_contacts(
    book: ContactBook,
    domain: str | None = None
) -> dict[str, int]:
    """Возвращает статистику контактов по почтовым доменам."""

    counts = book.count_by_domain()

    if domain:
        domain = domain.strip().lower().lstrip("@")
        return {domain: counts.get(domain, 0)}

    return counts


def save_result(
    result: list[dict[str, str]] | dict[str, int],
    output_path: Path
) -> None:
    """Сохраняет результат работы программы в JSON-файл."""

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=4)


def load_contacts(input_path: Path) -> ContactBook:
    """Загружает контакты из JSON или CSV."""

    if not input_path.exists():
        raise FileNotFoundError(
            f"Входной файл не найден: {input_path}"
        )

    if not input_path.is_file():
        raise IsADirectoryError(
            f"Указанный путь является папкой: {input_path}"
        )

    if input_path.suffix.lower() == ".json":
        return ContactBook.from_json(input_path)

    if input_path.suffix.lower() == ".csv":
        return ContactBook.from_csv(input_path)

    raise ValueError(
        "Поддерживаются только файлы JSON и CSV."
    )


def main() -> int:
    """Запускает консольное приложение."""

    args = parse_args()

    logger = setup_logging(
        Path("data/app.log"),
        args.verbose
    )

    logger.info("Приложение запущено")

    try:
        book = load_contacts(args.input)

        if len(book) == 0:
            logger.warning("Входной файл не содержит контактов")
        else:
            logger.info(
                "Загружено контактов: %d",
                len(book)
            )

    except (csv.Error, ValueError) as error:
        logger.error(
            "Ошибка формата входных данных: %s",
            error
        )
        return 3

    except OSError as error:
        logger.error(
            "Ошибка чтения входного файла: %s",
            error
        )
        return 1

    try:
        if args.mode == "process":
            result = process_contacts(
                book,
                args.category,
                args.domain
            )

        elif args.mode == "analyze":
            result = analyze_contacts(
                book,
                args.search
            )

        elif args.mode == "stats":
            result = stats_contacts(
                book,
                args.domain
            )

    except (KeyError, TypeError, ValueError, AttributeError) as error:
        logger.error(
            "Ошибка обработки контактов: %s",
            error
        )
        return 3

    try:
        save_result(result, args.output)

    except OSError as error:
        logger.error(
            "Ошибка сохранения результата: %s",
            error
        )
        return 2

    logger.info(
        "Результат сохранён: %s",
        args.output
    )

    return 0


if __name__ == "__main__":
    sys.exit(main())