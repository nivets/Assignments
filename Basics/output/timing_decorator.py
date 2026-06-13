#!/usr/bin/env python3
# timing_decorator.py

import time
import argparse
from functools import wraps

def time_execution(func):
    """Decorator that measures and prints execution time of the wrapped function."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"Execution time for {func.__name__}: {end - start:.6f} seconds")
        return result
    return wrapper

@time_execution
def sum_to_n(n: int) -> int:
    """Calculate sum of integers from 1 to n (inclusive)."""
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

def main():
    parser = argparse.ArgumentParser(description="Sum numbers from 1 to N and time the execution.")
    parser.add_argument("N", type=int, help="Upper bound integer N (must be >= 0)")
    args = parser.parse_args()

    if args.N < 0:
        raise SystemExit("N must be a non-negative integer.")

    total = sum_to_n(args.N)
    print(f"Sum 1..{args.N} = {total}")

if __name__ == "__main__":
    main()
