from typing import List
import argparse

#!/usr/bin/env python3
"""
A simple Python file.

Usage:
    python test.py            # prints greeting and example results
    python test.py --name Bob # prints personalized greeting
    python test.py --fib 10   # prints first 10 Fibonacci numbers
"""



def greet(name: str = "World") -> str:
    return f"Hello, {name}!"


def fibonacci(n: int) -> List[int]:
    if n <= 0:
        return []
    seq = [0]
    if n == 1:
        return seq
    seq.append(1)
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple demo script")
    parser.add_argument("--name", "-n", type=str, help="Name to greet")
    parser.add_argument("--fib", "-f", type=int, help="Generate first N Fibonacci numbers")
    args = parser.parse_args()

    name = args.name or "World"
    print(greet(name))

    if args.fib is not None:
        n = max(0, args.fib)
        print(f"Fibonacci({n}):", fibonacci(n))
    else:
        # show a short example
        print("Fibonacci(8):", fibonacci(8))


if __name__ == "__main__":
    main()