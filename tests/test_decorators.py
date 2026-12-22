"""Тесты декораторов."""

import unittest

from contactscli.decorators import (
    count_calls,
    log_calls,
    measure_time,
)


class TestDecorators(unittest.TestCase):
    """Проверка работы декораторов."""

    def test_log_calls(self) -> None:
        @log_calls
        def add(a: int, b: int) -> int:
            return a + b

        with self.assertLogs(level="DEBUG") as captured:
            result = add(2, 3)

        self.assertEqual(result, 5)
        self.assertIn("Вызвана функция add", captured.output[0])

    def test_count_calls(self) -> None:
        @count_calls
        def multiply(a: int, b: int) -> int:
            return a * b

        with self.assertLogs(level="DEBUG") as captured:
            multiply(2, 3)
            multiply(4, 5)

        self.assertEqual(len(captured.output), 2)
        self.assertIn("вызвана 1 раз", captured.output[0])
        self.assertIn("вызвана 2 раз", captured.output[1])

    def test_measure_time(self) -> None:
        @measure_time
        def example() -> str:
            return "Готово"

        with self.assertLogs(level="INFO") as captured:
            result = example()

        self.assertEqual(result, "Готово")
        self.assertIn("Функция example выполнена за", captured.output[0])

    def test_wraps(self) -> None:
        @log_calls
        def example() -> None:
            """Тестовая функция."""

        self.assertEqual(example.__name__, "example")
        self.assertEqual(example.__doc__, "Тестовая функция.")


if __name__ == "__main__":
    unittest.main()