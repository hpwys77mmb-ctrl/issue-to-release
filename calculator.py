"""Simple calculator - Unit 3 project."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide}


def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    a = read_number("First number: ")
    op = input("Operation (+ - * /): ").strip()
    if op not in OPERATIONS:
        print("Unknown operation:", op)
        return
    b = read_number("Second number: ")
    try:
        print("Result:", OPERATIONS[op](a, b))
    except ValueError as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
