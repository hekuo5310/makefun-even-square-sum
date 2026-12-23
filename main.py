#!/usr/bin/env python3
"""Even squares, summed exactly.

The list can hold hundreds of thousands of integers, some far
past 64 bits, so the whole job is one pass of Python big-int
arithmetic over the split tokens: keep the even ones, square
them, add them up. No float ever touches a value, so nothing
rounds. Input is the single .in file the grader mounts (or
MAKEFUN_INPUT_DIR locally); the answer lands in the matching
.out file.
"""
import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        tokens = fh.read().split()
    total = 0
    for token in tokens:
        value = int(token)
        if value % 2 == 0:
            total += value * value
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(str(total) + "\n")


if __name__ == "__main__":
    main()
