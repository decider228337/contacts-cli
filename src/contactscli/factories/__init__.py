"""Фабрики для работы с контактами."""

from contactscli.factories.filters import (
    create_category_filter,
    create_email_domain_filter,
    create_name_search,
    create_pipeline,
)

__all__ = [
    "create_category_filter",
    "create_email_domain_filter",
    "create_name_search",
    "create_pipeline",
]