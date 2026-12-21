def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b

def calc_match(op, a, b):
    match op:
        case "+": return add(a, b)
        case "-": return sub(a, b)
        case "*": return mul(a, b)
        case "/": return div(a, b)
        case _:   return None

def main():
    print("=== Калькулятор (match) ===")
    op = input("Введіть операцію (+ - * /): ").strip()
    a = float(input("Введіть перше число a: "))
    b = float(input("Введіть друге число b: "))

    result = calc_match(op, a, b)
    if result is None:
        print("Помилка: невідома операція.")
    else:
        print(f"Результат: {a} {op} {b} = {result}")

if __name__ == "__main__":
    main()