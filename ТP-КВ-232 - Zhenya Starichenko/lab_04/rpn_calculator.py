import re # type: ignore

def tokenize(expr):
    return re.findall(r'\d+\.?\d*|[+\-*/^()]', expr.replace(' ', ''))

def precedence(op):
    if op == '^':
        return 3
    if op in ('*', '/'):
        return 2
    if op in ('+', '-'):
        return 1
    return 0

def to_rpn(expr):
    output = []
    stack = []
    tokens = tokenize(expr)

    for token in tokens:
        if re.match(r'\d+\.?\d*', token):
            output.append(token)
        elif token == '(':
            stack.append(token)
        elif token == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            if not stack:
                raise ValueError("Неузгоджені дужки")
            stack.pop()
        else:
            while (stack and stack[-1] != '(' and
                   precedence(stack[-1]) >= precedence(token)):
                output.append(stack.pop())
            stack.append(token)

    while stack:
        if stack[-1] == '(':
            raise ValueError("Неузгоджені дужки")
        output.append(stack.pop())

    return output

def evaluate_rpn(rpn):
    stack = []
    for token in rpn:
        if re.match(r'\d+\.?\d*', token):
            stack.append(float(token))
        else:
            if len(stack) < 2:
                raise ValueError("Недостатньо операндів")
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                if b == 0:
                    raise ValueError("Ділення на нуль")
                stack.append(a / b)
            elif token == '^':
                stack.append(a ** b)
    if len(stack) != 1:
        raise ValueError("Помилка у виразі")
    return stack[0]

def main():
    expr = input("Введіть математичний вираз: ")
    try:
        rpn = to_rpn(expr)
        print("ЗПЗ:", ' '.join(rpn))
        result = evaluate_rpn(rpn)
        print("Результат:", result)
    except ValueError as e:
        print("Помилка:", e)

if __name__ == "__main__":
    main()