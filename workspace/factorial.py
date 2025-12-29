"""factorial.py
Standalone factorial calculator.

Usage:
    python factorial.py            # prints factorials of 0..5
    python factorial.py 7          # prints factorial of 7
"""

def factorial(n: int) -> int:
    """Return n! for non-negative integer n."""
    if n < 0:
        raise ValueError("n must be non-negative")
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def _demo():
    for i in range(6):
        print(f"{i}! = {factorial(i)}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) == 2:
        try:
            n = int(sys.argv[1])
        except ValueError:
            print("Please pass an integer.")
            sys.exit(1)
        print(f"factorial({n}) = {factorial(n)}")
    else:
        _demo()
