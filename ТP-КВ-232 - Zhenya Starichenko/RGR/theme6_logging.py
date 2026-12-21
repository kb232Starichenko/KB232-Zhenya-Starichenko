import logging
from datetime import datetime

class CalcLogger:
    """Клас для логування дій калькулятора у файл."""

    def __init__(self, filename="calc.log"):
        self.filename = filename
        logging.basicConfig(
            filename=self.filename,
            level=logging.INFO,
            format="%(asctime)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
            encoding="utf-8"
        )
        self.logger = logging.getLogger("CalcLogger")

    def log_operation(self, a, op, b, result):
        """Oryx введені дані, операцію та результат."""
        msg = f"Введено: a={a}, b={b} | Операція: {op} | Результат: {result}"
        self.logger.info(msg)

    def log_error(self, message):
        """Логує помилку."""
        self.logger.error(f"Помилка: {message}")