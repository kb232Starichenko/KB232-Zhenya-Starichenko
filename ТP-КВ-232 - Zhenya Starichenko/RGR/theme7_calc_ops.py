from theme7_calculator import Calculator
from theme7_calc_ui import get_number, get_operation


def main():
    calc = Calculator()
    print("=== Калькулятор (ООП, модульний підхід) ===")

    while True:
        op = get_operation()
        if op in ("x", "X"):
            print("Вихід із програми.")
            break

        a = get_number("Введіть перше число a: ")
        b = get_number("Введіть друге число b: ")

        try:
            result = calc.perform(op, a, b)
            if result is None:
                print("Помилка: невідома операція.")
            else:
                print(f"Результат: {a} {op} {b} = {result}")
        except ZeroDivisionError as e:
            print(f"Помилка: {e}")


if __name__ == "__main__":
    main()