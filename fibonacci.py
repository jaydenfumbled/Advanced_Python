"""
Assignment 03: Calculate the nth Fibonacci number efficiently

Two approaches:
    recursive() - simple recursion, f(n) = f(n-1) + f(n-2)   -> O(2^n), slow
    dynamic()   - iterative / dynamic programming            -> O(n) time, O(1) space
"""

import time


class Fibonacci:
    def __init__(self, n):
        self.n = n

    def recursive(self):
        def fib(n):
            if n <= 1:                       # base condition to stop recursion
                return n
            return fib(n - 1) + fib(n - 2)   # two recursive calls
        return fib(self.n)

    def dynamic(self):
        if self.n <= 0:
            return 0
        elif self.n == 1:
            return 1

        a, b = 0, 1                          # initial Fibonacci values
        for i in range(2, self.n + 1):
            a, b = b, a + b                  # slide the pair forward
        return b

    def display_sequence(self):
        sequence = []
        a, b = 0, 1
        for i in range(self.n + 1):
            sequence.append(a)
            a, b = b, a + b
        return sequence


class MainProgram:
    """Creates one Fibonacci object with a chosen n and uses it (see class diagram)."""

    def main(self):
        try:
            num = int(input("Enter n: "))
        except ValueError:
            print("Please enter a whole number.")
            return
        if num < 0:
            print("n cannot be negative.")
            return

        fib = Fibonacci(num)

        print(f"Fibonacci sequence up to F({num}): {fib.display_sequence()}")
        print(f"Fib({num}) using Dynamic Programming = {fib.dynamic()}")

        # Recursion becomes very slow for big n, so only run it for small values
        if num <= 30:
            start = time.perf_counter()
            result = fib.recursive()
            rec_time = time.perf_counter() - start

            start = time.perf_counter()
            fib.dynamic()
            dp_time = time.perf_counter() - start

            print(f"Fib({num}) using Recursion           = {result}")
            print(f"\nTime taken (recursion): {rec_time:.6f} seconds")
            print(f"Time taken (dynamic)  : {dp_time:.6f} seconds")
        else:
            print("(Recursion skipped: it takes too long for n > 30)")


if __name__ == "__main__":
    MainProgram().main()
