#!/usr/bin/env python3
"""Sum of squares of even integers.

Reads space-separated integers from stdin (one line per the brief, but
extra whitespace/newlines are tolerated) and writes the sum of the
squares of the even integers as a single decimal number. Odd integers
are ignored. Empty input prints 0.
"""
import sys


def even_square_sum(data: bytes) -> int:
    """Return the sum of squares of the even integers in ``data``.

    ``data`` is whitespace-separated decimal integers (possibly empty,
    possibly negative or arbitrarily large). Zero is even but adds 0;
    odd integers are ignored, so empty / all-odd input returns 0.
    Kept separate from I/O so the logic can be unit-tested directly.
    """
    total = 0
    for token in data.split():
        n = int(token)
        if n % 2 == 0:
            total += n * n
    return total


def main() -> None:
    sys.stdout.write(f"{even_square_sum(sys.stdin.buffer.read())}\n")


if __name__ == "__main__":
    main()
