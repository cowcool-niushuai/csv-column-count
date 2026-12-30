# CSV column count

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/cowcool-niushuai/csv-column-count/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/cowcool-niushuai/csv-column-count/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Entry for the [make.fun](https://make.fun) bounty
[First to pass: CSV column count](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78).

`main.py` reads the single input file in `/input` (or `$MAKEFUN_INPUT_DIR`)
and writes one decimal field count per input line to `/output`
(or `$MAKEFUN_OUTPUT_DIR`), each followed by an LF.

Scanner: a double quote toggles the in-quotes flag, except a doubled
double quote inside quotes is one literal quote and leaves the flag on.
A comma while the flag is off separates fields, so the field count is the
commas outside quotes plus one; an empty line has one field.

## Test

```sh
python3 test_solution.py
```
