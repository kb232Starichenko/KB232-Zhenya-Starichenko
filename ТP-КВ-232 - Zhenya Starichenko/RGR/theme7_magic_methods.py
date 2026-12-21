class Student:
    """Клас студента з демонстрацією магічних методів."""

    def __init__(self, name, age):
        """Конструктор: викликається автоматично при створенні екземпляра.
        Ініціалізує атрибути name та age."""
        self.name = name
        self.age = age

    def __str__(self):
        """Повертає зрозуміле рядкове подання об'єкта.
        Використовується функціями print() та str()."""
        return f"Student(name={self.name}, age={self.age})"

    def __repr__(self):
        """Технічне подання об'єкта (для відлагодження).
        Використовується функцією repr() та у контейнерах."""
        return f"Student({self.name!r}, {self.age!r})"


if __name__ == "__main__":
    # 1. __init__ автоматично викликається при створенні об'єкта
    s1 = Student("Alice", 20)
    s2 = Student("Bob", 22)

    print("--- Атрибути, задані через __init__ ---")
    print("s1.name =", s1.name)        # Alice
    print("s1.age  =", s1.age)         # 20
    print("s2.name =", s2.name)        # Bob
    print("s2.age  =", s2.age)         # 22

    # 2. __str__ використовується print() і str()
    print("\n--- __str__ (для print) ---")
    print(s1)                          # Student(name=Alice, age=20)
    print(str(s2))                     # Student(name=Bob, age=22)

    # 3. __repr__ використовується repr() і для контейнерів
    print("\n--- __repr__ (для відлагодження) ---")
    print(repr(s1))                    # Student('Alice', 20)
    print([s1, s2])                    # [Student('Alice', 20), Student('Bob', 22)]