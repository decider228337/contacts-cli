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
    query = query.strip().lower()

    def name_search(contacts: ContactList) -> ContactList:
        return [
            contact for contact in contacts
            if query in contact["name"].lower().split()
        ]

    return name_search


def create_email_domain_filter(domain: str) -> ContactFilter:
    """Создаёт фильтр контактов по домену электронной почты."""
    domain = domain.strip().lower().lstrip("@")

    def email_domain_filter(contacts: ContactList) -> ContactList:
        return [
            contact for contact in contacts
            if contact["email"].strip().lower().endswith("@" + domain)
        ]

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