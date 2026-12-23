"""Тесты настройки логирования."""

import logging
import tempfile
import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path

from contactscli.logger import setup_logging


class TestLogging(unittest.TestCase):
    """Тестирование настройки логгера."""

    def close_logger(self, logger: logging.Logger) -> None:
        """Закрывает обработчики логгера."""
        for handler in logger.handlers[:]:
            logger.removeHandler(handler)
            handler.close()

    def test_logs_written_to_file_and_console(self) -> None:
        """Проверяет запись логов в файл и консоль."""
        with tempfile.TemporaryDirectory() as directory:
            log_file = Path(directory) / "app.log"
            console = StringIO()

            with redirect_stderr(console):
                logger = setup_logging(log_file, verbose=True)

                try:
                    logger.debug("debug message")
                    logger.info("info message")

                    for handler in logger.handlers:
                        handler.flush()
                finally:
                    self.close_logger(logger)

            file_text = log_file.read_text(encoding="utf-8")

            self.assertIn("debug message", file_text)
            self.assertIn("info message", file_text)
            self.assertIn("debug message", console.getvalue())

    def test_verbose_false_hides_debug_in_console(self) -> None:
        """Проверяет отключение DEBUG в консоли без verbose."""
        with tempfile.TemporaryDirectory() as directory:
            log_file = Path(directory) / "app.log"
            console = StringIO()

            with redirect_stderr(console):
                logger = setup_logging(log_file, verbose=False)

                try:
                    logger.debug("debug message")
                    logger.info("info message")

                    for handler in logger.handlers:
                        handler.flush()
                finally:
                    self.close_logger(logger)

            self.assertNotIn("debug message", console.getvalue())
            self.assertIn("info message", console.getvalue())

    def test_log_file_appends_new_records(self) -> None:
        """Проверяет сохранение старых записей в файле."""
        with tempfile.TemporaryDirectory() as directory:
            log_file = Path(directory) / "app.log"

            for message in ("first message", "second message"):
                with redirect_stderr(StringIO()):
                    logger = setup_logging(log_file)

                    try:
                        logger.info(message)

                        for handler in logger.handlers:
                            handler.flush()
                    finally:
                        self.close_logger(logger)

            content = log_file.read_text(encoding="utf-8")

            self.assertIn("first message", content)
            self.assertIn("second message", content)


if __name__ == "__main__":
    unittest.main()