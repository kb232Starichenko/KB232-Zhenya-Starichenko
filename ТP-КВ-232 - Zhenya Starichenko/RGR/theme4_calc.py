from theme2_calc_if import calc_if

def get_number(prompt):
    """Запитує число; якщо введено не число — повторює запит."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Помилка: введіть коректне число.")

def get_operation():
    """Запитує операцію; перевіряє, що вона серед допустимих."""
    while True:
        op = input("Введіть операцію (+ - * /) або 'x' для виходу: ").strip()
        if op in ("+", "-", "*", "/", "x", "X"):
            return op
        print("Помилка: невідома операція. Спробуйте ще раз.")

def main():
    print("=== Калькулятор з обробкою помилок ===")
    while True:
        op = get_operation()
        if op in ("x", "X"):
            print("Вихід із програми.")
            break

        a = get_number("Введіть перше число a: ")
        b = get_number("Введіть друге число b: ")

        try:
            result = calc_if(op, a, b)
            print(f"Результат: {a} {op} {b} = {result}")
        except ZeroDivisionError:
            print("Помилка: ділення на нуль неможливе.")
        except Exception as e:
            print(f"Помилка: {e}")

if __name__ == "__main__":
    main()