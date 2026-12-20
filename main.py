#!/usr/bin/env python3
"""Sum of squares of even integers.

Reads space-separated integers from stdin (one line per the brief, but
extra whitespace/newlines are tolerated) and writes the sum of the
squares of the even integers as a single decimal number. Odd integers
are ignored. Empty input prints 0.
"""
import sys


def main() -> None:
    data = sys.stdin.buffer.read()
    if not data.strip():
        sys.stdout.write("0\n")
        return
    total = 0
    for token in data.split():
        n = int(token)
        if n % 2 == 0:
            total += n * n
    sys.stdout.write(f"{total}\n")


if __name__ == "__main__":
    main()
