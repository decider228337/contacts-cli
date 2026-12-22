"""Декораторы для функций обработки контактов."""

import logging
from functools import wraps
from time import perf_counter
from typing import Any, Callable


def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Логирует вызовы функции."""
    logger = logging.getLogger(func.__module__)

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger.debug("Вызвана функция %s", func.__name__)
        return func(*args, **kwargs)

    return wrapper


def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Подсчитывает количество вызовов функции."""
    logger = logging.getLogger(func.__module__)
    call_count = 0

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        nonlocal call_count
        call_count += 1

        logger.debug(
            "Функция %s вызвана %d раз",
            func.__name__,
            call_count
        )

        return func(*args, **kwargs)

    return wrapper


def measure_time(func: Callable[..., Any]) -> Callable[..., Any]:
    """Измеряет время выполнения функции."""
    logger = logging.getLogger(func.__module__)

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_time = perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            elapsed = perf_counter() - start_time
            logger.info(
                "Функция %s выполнена за %.6f сек.",
                func.__name__,
                elapsed
            )

    return wrapper