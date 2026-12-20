# Even-Square Sum

Entry for the make.fun competition "First-to-Pass Even-Square Sum"
(`u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c`).

## Problem

Read one line of space-separated integers from stdin and write the sum
of the squares of the even integers as a single decimal number. Odd
integers are ignored. Lists can hold hundreds of thousands of numbers.

## Approach

`main.py` (Python 3, standard library only) reads all of stdin as bytes,
splits on arbitrary whitespace, parses each token with `int()` (arbitrary
precision, so huge integers and negatives are handled exactly), adds
`n * n` for even `n` (parity via `n & 1`, parsing via `map(int, ...)`),
and prints the total. Empty input prints `0`.
Reading and splitting in bulk keeps it fast for hundreds of thousands
of integers, and the program is deterministic (same input, same output).

## Edge cases

- Empty input (or only whitespace) prints `0`; so does an all-odd list.
- Negative evens count the same as positives (`-2` adds `4`); `0` is
  even but adds `0`.
- Extra spaces, tabs, and newlines between numbers are tolerated even
  though the brief specifies a single line.
- Integers may be arbitrarily large: parsing and squaring use Python's
  arbitrary-precision `int`, so there is no overflow.

## Usage

```sh
echo "1 2 3 4" | python3 main.py   # 20
echo "-2 -3 0 6" | python3 main.py # 40
printf "" | python3 main.py        # 0
```

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/mytlyy0745/even-square-sum-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/mytlyy0745/even-square-sum-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
