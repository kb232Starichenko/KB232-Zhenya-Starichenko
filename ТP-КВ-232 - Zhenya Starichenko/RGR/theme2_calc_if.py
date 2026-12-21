def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b

def calc_if(op, a, b):
    if op == "+":
        return add(a, b)
    elif op == "-":
        return sub(a, b)
    elif op == "*":
        return mul(a, b)
    elif op == "/":
        return div(a, b)
    else:
        return None

def main():
    print("=== Калькулятор (if/else) ===")
    op = input("Введіть операцію (+ - * /): ").strip()
    a = float(input("Введіть перше число a: "))
    b = float(input("Введіть друге число b: "))

    result = calc_if(op, a, b)
    if result is None:
        print("Помилка: невідома операція.")
    else:
        print(f"Результат: {a} {op} {b} = {result}")

if __name__ == "__main__":
    main()