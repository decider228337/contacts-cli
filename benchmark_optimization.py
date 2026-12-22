"""Сравнение способов подсчёта почтовых доменов."""

import timeit
from pathlib import Path

from contactscli.analyzers import ContactBook


def count_by_domain_split(
    contacts: list[dict[str, str]]
) -> dict[str, int]:
    """Подсчёт доменов через split()."""
    counts = {}

    for contact in contacts:
        email = contact["email"].strip().lower()

        if "@" not in email:
            continue

        domain = email.split("@")[-1]
        counts[domain] = counts.get(domain, 0) + 1

    return counts


def count_by_domain_partition(
    contacts: list[dict[str, str]]
) -> dict[str, int]:
    """Подсчёт доменов через rpartition()."""
    counts = {}

    for contact in contacts:
        email = contact["email"].strip().lower()
        _, separator, domain = email.rpartition("@")

        if not separator:
            continue

        counts[domain] = counts.get(domain, 0) + 1

    return counts


def main() -> None:
    book = ContactBook.from_json(
        Path("data/contacts.json")
    )

    contacts = list(book) * 10000

    number = 20

    old_time = timeit.timeit(
        lambda: count_by_domain_split(contacts),
        number=number
    )

    new_time = timeit.timeit(
        lambda: count_by_domain_partition(contacts),
        number=number
    )

    print(f"Количество контактов: {len(contacts)}")
    print(f"Старый алгоритм: {old_time:.6f} сек.")
    print(f"Новый алгоритм: {new_time:.6f} сек.")

    if new_time < old_time:
        print(f"Ускорение: {old_time / new_time:.2f} раза")
    else:
        print("Измеримого ускорения нет.")


if __name__ == "__main__":
    main()