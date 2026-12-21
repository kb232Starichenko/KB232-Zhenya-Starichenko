import math
from theme1 import discriminant

def roots(a, b, c):
    """Повертає корені квадратного рівняння a*x^2 + b*x + c = 0."""
    d = discriminant(a, b, c)
    if d < 0:
        return None
    if d == 0:
        return (-b / (2 * a),)
    sqrt_d = math.sqrt(d)
    return ((-b + sqrt_d) / (2 * a), (-b - sqrt_d) / (2 * a))

def main():
    print("=== Розв'язання квадратного рівняння a*x^2 + b*x + c = 0 ===")
    a = float(input("Введіть a: "))
    b = float(input("Введіть b: "))
    c = float(input("Введіть c: "))

    if a == 0:
        print("Це не квадратне рівняння (a = 0).")
        return

    d = discriminant(a, b, c)
    print(f"Дискримінант D = {d}")

    r = roots(a, b, c)
    if r is None:
        print("Коренів немає (D < 0).")
    elif len(r) == 1:
        print(f"Один корінь (D = 0): x = {r[0]}")
    else:
        print(f"Два корені: x1 = {r[0]}, x2 = {r[1]}")

if __name__ == "__main__":
    main()