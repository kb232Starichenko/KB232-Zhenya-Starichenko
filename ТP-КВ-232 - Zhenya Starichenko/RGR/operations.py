from functions import add, sub, mul, div

def get_number(prompt):
    """Запитує число; повторює при помилці."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Помилка: введіть коректне число.")

def get_operation():
    """Запитує операцію; перевіряє допустимі значення."""
    while True:
        op = input("Введіть операцію (+ - * /) або 'x' для виходу: ").strip()
        if op in ("+", "-", "*", "/", "x", "X"):
            return op
        print("Помилка: невідома операція.")

def perform(op, a, b):
    """Виконує операцію над a та b."""
    match op:
        case "+":
            return add(a, b)
        case "-":
            return sub(a, b)
        case "*":
            return mul(a, b)
        case "/":
            return div(a, b)
        case _:
            return None