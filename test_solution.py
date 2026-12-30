#!/usr/bin/env python3
"""Tests for main.count_fields / main.solve, including an exhaustive
equivalence check against a literal implementation of the brief's scanner
for every short string over a small alphabet."""

import itertools

from main import count_fields, solve


def scanner(line: bytes) -> int:
    """The brief's scanner, taken to the letter."""
    fields = 1
    in_quotes = False
    i = 0
    while i < len(line):
        ch = line[i:i + 1]
        if ch == b'"':
            if in_quotes and line[i + 1:i + 2] == b'"':
                i += 2  # doubled quote: one literal quote, flag stays on
                continue
            in_quotes = not in_quotes
        elif ch == b"," and not in_quotes:
            fields += 1
        i += 1
    return fields


CASES = [
    (b"", 1),                       # empty line -> 1 field
    (b"a", 1),
    (b"a,b,c", 3),
    (b"a,", 2),                     # trailing comma -> empty last field
    (b",,", 3),
    (b'"a,b",c', 2),                # comma inside quotes
    (b'"a,b" ,c', 2),               # scanner answer (brief prints 3)
    (b'"a""b",c', 2),               # doubled quote inside quotes
    (b'""""', 1),
    (b'""', 1),
    (b'a"b,c"d,e', 2),              # quote opens mid-field
    (b'"unclosed,b', 1),            # unclosed quote to end of line
    ("中文,字段,三".encode(), 3),
    (b"a\x0bb,c", 2),               # vertical tab is part of the line
    (b"\xef\xbb\xbfa,b", 2),        # BOM means nothing
]

SOLVE_CASES = [
    (b"", b""),
    (b"a,b\n", b"2\n"),
    (b"a,b\n\n", b"2\n1\n"),        # last line empty
    (b"\n", b"1\n"),
    (b'"x,y",z\nlast,', b"2\n2\n"),  # no trailing LF tolerated
]


def main() -> int:
    failures = 0
    for line, expected in CASES:
        got = count_fields(line)
        if got != expected:
            failures += 1
            print(f"FAIL count_fields({line!r}) = {got}, expected {expected}")
    for data, expected in SOLVE_CASES:
        got = solve(data)
        if got != expected:
            failures += 1
            print(f"FAIL solve({data!r}) = {got!r}, expected {expected!r}")

    checked = 0
    for n in range(0, 9):
        for tup in itertools.product(b'a," ', repeat=n):
            line = bytes(tup)
            checked += 1
            if count_fields(line) != scanner(line):
                failures += 1
                print(f"FAIL equivalence on {line!r}")
    print(f"{len(CASES) + len(SOLVE_CASES)} cases + {checked} exhaustive "
          f"strings, {failures} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
