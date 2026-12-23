#!/usr/bin/env python3
"""Even Squares, Exact Sum — entry for
u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.

Read the one line of integers and write the sum of the squares
of its even integers. The bounds are what make this interesting:
up to 500,000 integers, each up to 1,000 digits, so values sit
far past 64 bits and any float or fixed-width arithmetic would
silently round the answer. Python's big integers are exact, so
the whole program is one pass over the split tokens — keep the
even ones, square them, add them up — with no float ever
touching a value.

The grader mounts the case as a single .in file under /input
(MAKEFUN_INPUT_DIR locally) and expects the matching .out file
under /output (MAKEFUN_OUTPUT_DIR locally). Splitting on any
whitespace makes the reader indifferent to the exact layout and
to a missing final newline, both of which the brief allows.
"""
import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Exactly one .in file per run; sorting keeps the choice
    # deterministic even if a local directory holds more.
    name = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        tokens = fh.read().split()
    # Negative evens count too: (-4) % 2 == 0 in Python, and the
    # square is positive either way. No even integers means the
    # total simply stays 0, as the brief requires.
    total = 0
    for token in tokens:
        value = int(token)
        if value % 2 == 0:
            total += value * value
    # The answer is a plain decimal integer plus a line feed —
    # never negative, no sign, no leading zeros. Its at most
    # 2,006 digits stay well inside Python's int-to-text limit.
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(str(total) + "\n")


if __name__ == "__main__":
    main()
