#!/usr/bin/env python3
"""Count CSV fields per line for the make.fun "CSV column count" bounty.

The program reads the single input file in the input directory
(/input/<id>.in, or $MAKEFUN_INPUT_DIR) and writes the answer to the
output directory (/output/<id>.out, or $MAKEFUN_OUTPUT_DIR): one decimal
field count per input line, each followed by an LF.

Scanner (from the brief): a double quote toggles the in-quotes flag,
except a double quote immediately followed by another double quote while
inside quotes consumes both as one literal quote and leaves the flag on.
A comma while the flag is off ends the current field. Field count is
therefore the number of commas outside quotes plus one, so an empty
line has one field.

Note that a doubled quote inside quotes toggles the flag twice with no
characters in between, which is the same as leaving it on. So the count
equals the commas in the pieces of the line that lie outside quotes when
the line is split at every double quote. Working on bytes keeps this
exact for any UTF-8 content (only the ASCII comma, quote and LF bytes
mean anything) and fast on the largest inputs.
"""

import os


def count_fields(line: bytes) -> int:
    if b'"' not in line:
        return line.count(b",") + 1
    fields = 1
    # Pieces at even indexes lie outside quotes.
    for piece in line.split(b'"')[::2]:
        fields += piece.count(b",")
    return fields


def solve(data: bytes) -> bytes:
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        lines.pop()  # the final LF ends the last line; no line follows it
    return b"\n".join(str(count_fields(line)).encode() for line in lines) + b"\n"


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    if not names:
        names = os.listdir(input_dir)
    name = sorted(names)[0]
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, out_name), "wb") as fh:
        fh.write(solve(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
