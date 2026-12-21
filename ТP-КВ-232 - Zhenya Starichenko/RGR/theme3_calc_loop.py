from theme2_calc_if import calc_if

def main():
    print("=== Калькулятор (цикл) ===")
    print("Введіть 'x' як операцію для виходу.")
    while True:
        op = input("\nВведіть операцію (+ - * /) або 'x' для виходу: ").strip()
        if op == "x" or op == "X":
            print("Вихід із програми.")
            break

        try:
            a = float(input("Введіть перше число a: "))
            b = float(input("Введіть друге число b: "))
        except ValueError:
            print("Помилка: введіть коректне число.")
            continue

        result = calc_if(op, a, b)
        if result is None:
            print("Помилка: невідома операція.")
        else:
            print(f"Результат: {a} {op} {b} = {result}")

if __name__ == "__main__":
    main()