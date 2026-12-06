"""Simple calculator - Unit 3 project."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def main():
    ops = {"+": add, "-": subtract, "*": multiply, "/": divide}
    a = float(input("First number: "))
    op = input("Operation (+ - * /): ")
    b = float(input("Second number: "))
    print("Result:", ops[op](a, b))


if __name__ == "__main__":
    main()
