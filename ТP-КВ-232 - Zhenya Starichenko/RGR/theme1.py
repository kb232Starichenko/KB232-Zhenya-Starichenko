# 1) Обернути рядок у зворотному порядку
def reverse_string(s: str) -> str:
    return s[::-1]

# 2) Тестування рядкових методів
def test_string_methods():
    s = "  hello world  "
    print("strip():", repr(s.strip()))
    print("capitalize():", "hello world".capitalize())
    print("title():", "hello world".title())
    print("upper():", "hello".upper())
    print("lower():", "HELLO".lower())

# 3) Дискримінант
def discriminant(a: float, b: float, c: float) -> float:
    return b * b - 4 * a * c

if __name__ == "__main__":
    print(reverse_string("hello"))      # olleh
    test_string_methods()
    print("D =", discriminant(1, -5, 6))  # 1.0