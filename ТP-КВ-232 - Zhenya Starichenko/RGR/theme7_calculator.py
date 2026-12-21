class Calculator:
    """Калькулятор з методами арифметичних операцій."""

    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Ділення на нуль неможливе")
        return a / b

    def perform(self, op, a, b):
        """Виконує операцію за символом."""
        match op:
            case "+":
                return self.add(a, b)
            case "-":
                return self.sub(a, b)
            case "*":
                return self.mul(a, b)
            case "/":
                return self.div(a, b)
            case _:
                return None

    def __str__(self):
        return "Calculator()"