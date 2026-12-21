from operations import get_number, get_operation, perform

def main():
    print("=== Калькулятор (модульний) ===")
    while True:
        op = get_operation()
        if op in ("x", "X"):
            print("Вихід із програми.")
            break

        a = get_number("Введіть перше число a: ")
        b = get_number("Введіть друге число b: ")

        try:
            result = perform(op, a, b)
            print(f"Результат: {a} {op} {b} = {result}")
        except ZeroDivisionError as e:
            print(f"Помилка: {e}")

if __name__ == "__main__":
    main()