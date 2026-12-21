from operations import get_number, get_operation, perform
from theme6_logging import CalcLogger

def main():
    logger = CalcLogger("calc.log")
    print("=== Калькулятор з логуванням ===")
    print("Усі дії записуються у файл calc.log")

    while True:
        op = get_operation()
        if op in ("x", "X"):
            print("Вихід із програми.")
            logger.log_error("Вихід із програми (команда x)")
            break

        a = get_number("Введіть перше число a: ")
        b = get_number("Введіть друге число b: ")

        try:
            result = perform(op, a, b)
            print(f"Результат: {a} {op} {b} = {result}")
            logger.log_operation(a, op, b, result)
        except ZeroDivisionError as e:
            print(f"Помилка: {e}")
            logger.log_error(f"Ділення на нуль: {a} / {b}")

if __name__ == "__main__":
    main()