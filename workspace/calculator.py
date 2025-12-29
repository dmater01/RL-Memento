"""
Simple Command-Line Calculator
--------------------------------
This script performs basic arithmetic operations — addition, subtraction,
multiplication and division — on two numbers provided by the user.

Usage:
    $ python calculator.py
Then follow the on-screen prompts.
"""

import operator

# Mapping of symbols to corresponding functions
operations = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
}

def calculate(a: float, b: float, op: str):
    """Return the result of applying operation *op* to *a* and *b*."""
    if op not in operations:
        raise ValueError(f"Unsupported operation '{op}'. Choose from {', '.join(operations)}")
    if op == '/' and b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return operations[op](a, b)


def main():
    print("Simple Python Calculator")
    print("Supports: +  -  *  /")
    while True:
        first_raw = input("\nEnter the first number (or 'q' to quit): ").strip()
        if first_raw.lower() == 'q':
            print("Goodbye!")
            break
        try:
            first = float(first_raw)
        except ValueError:
            print("Invalid number. Please try again.")
            continue

        op = input("Enter operation (+ - * /): ").strip()
        second_raw = input("Enter the second number: ").strip()
        try:
            second = float(second_raw)
        except ValueError:
            print("Invalid number. Start again.")
            continue

        try:
            result = calculate(first, second, op)
        except Exception as exc:
            print(f"Error: {exc}")
        else:
            print(f"Result: {first} {op} {second} = {result}")

if __name__ == "__main__":
    main()
