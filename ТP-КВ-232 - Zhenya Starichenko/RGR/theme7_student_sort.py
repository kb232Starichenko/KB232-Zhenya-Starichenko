class Student:
    """Клас студента з двома атрибутами: name та age."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} ({self.age})"

    def __repr__(self):
        return f"Student({self.name!r}, {self.age!r})"


def main():
    # Список об'єктів класу Student (не відсортований)
    students = [
        Student("Zak", 22),
        Student("Alice", 18),
        Student("Bob", 20),
        Student("Emma", 19),
    ]

    print("=== Початковий список ===")
    for s in students:
        print(s)

    # Сортування за іменем через sorted + lambda
    sorted_by_name = sorted(students, key=lambda s: s.name)
    print("\n=== Відсортовано за іменем (lambda s: s.name) ===")
    for s in sorted_by_name:
        print(s)

    # Сортування за віком через sorted + lambda
    sorted_by_age = sorted(students, key=lambda s: s.age)
    print("\n=== Відсортовано за віком (lambda s: s.age) ===")
    for s in sorted_by_age:
        print(s)

    # Сортування за віком у зворотному порядку
    sorted_by_age_desc = sorted(students, key=lambda s: s.age, reverse=True)
    print("\n=== Відсортовано за віком (спадання) ===")
    for s in sorted_by_age_desc:
        print(s)


if __name__ == "__main__":
    main()