"""Фабрики для фильтрации и поиска контактов."""

from collections.abc import Callable


Contact = dict[str, str]
ContactList = list[Contact]
ContactFilter = Callable[[ContactList], ContactList]


def create_category_filter(category: str) -> ContactFilter:
    """Создаёт фильтр контактов по категории."""
    category = category.strip().lower()

    def category_filter(contacts: ContactList) -> ContactList:
        return [
            contact for contact in contacts
            if contact["category"].lower() == category
        ]

    return category_filter


def create_name_search(query: str) -> ContactFilter:
    """Создаёт функцию поиска контактов по имени."""

    query_words = query.strip().casefold().split()
    query_text = " ".join(query_words)

    def name_search(contacts: ContactList) -> ContactList:
        if not query_text:
            return []

        result = []

        for contact in contacts:
            name = " ".join(
                contact["name"].casefold().split()
            )

            if f" {query_text} " in f" {name} ":
                result.append(contact)

        return result

    return name_search


def create_email_domain_filter(domain: str) -> ContactFilter:
    """Создаёт фильтр контактов по домену электронной почты."""

    domain = domain.strip().casefold().lstrip("@")

    def email_domain_filter(contacts: ContactList) -> ContactList:
        result = []

        for contact in contacts:
            email = contact["email"].strip().casefold()
            local_part, separator, email_domain = email.rpartition("@")

            if (
                not separator
                or not local_part
                or not email_domain
                or "@" in local_part
                or any(char.isspace() for char in email)
                or email_domain.startswith(".")
                or email_domain.endswith(".")
                or ".." in email_domain
            ):
                continue

            if email_domain == domain:
                result.append(contact)

        return result

    return email_domain_filter


def create_pipeline(filters: list[ContactFilter]) -> ContactFilter:
    """Создаёт функцию для последовательного применения фильтров."""

    pipeline_filters = filters.copy()

    def pipeline(contacts: ContactList) -> ContactList:
        result = contacts

        for filter_func in pipeline_filters:
            result = filter_func(result)

        return result

    return pipeline