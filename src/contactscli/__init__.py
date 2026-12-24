"""Пакет системы управления контактами."""

__version__ = "1.0.0"

from .decorators import (
    count_calls,
    log_calls,
    measure_time,
)
from .analyzers import ContactBook
from .factories import (
    create_category_filter,
    create_email_domain_filter,
    create_name_search,
    create_pipeline,
)
from .pipeline import ContactPipeline

__all__ = [
    "__version__",
    "ContactBook",
    "ContactPipeline",
    "create_category_filter",
    "create_email_domain_filter",
    "create_name_search",
    "create_pipeline",
    "count_calls",
    "log_calls",
    "measure_time",
]