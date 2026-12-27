#!/usr/bin/python3
import sys

def factorial(n):
    """
    Function description:
        Recursively calculates the factorial of a non-negative integer.

    Parameters:
        n (int): The non-negative integer whose factorial is to be computed.

    Returns:
        int: The factorial of n (1 if n is 0, otherwise n * factorial(n - 1)).
    """
    if n == 0:
        return 1
    return n * factorial(n - 1)

if __name__ == "__main__":
    print(factorial(int(sys.argv[1])))
