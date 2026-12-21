def div(a, b):
    """Ділення з обробкою ділення на нуль."""
    if b == 0:
        raise ZeroDivisionError("Ділення на нуль неможливе")
    return a / b

def main():
    print("=== Ділення з обробкою виняткової ситуації ===")
    while True:
        op = input("Введіть 'd' для ділення або 'x' для виходу: ").strip().lower()
        if op == "x":
            print("Вихід із програми.")
            break
        if op != "d":
            print("Невідома команда. Введіть 'd' або 'x'.")
            continue

        try:
            a = float(input("Введіть перше число a: "))
            b = float(input("Введіть друге число b: "))
        except ValueError:
            print("Помилка: введіть коректне число.")
            continue

        try:
            result = div(a, b)
            print(f"Результат: {a} / {b} = {result}")
        except ZeroDivisionError as e:
            print(f"Помилка: {e}")

if __name__ == "__main__":
    main()