"""The Office One-Liner Open — a single original one-liner about office life.

This program writes one original office-life joke to ``entry.txt`` inside
the output directory (``/output`` by default, or ``$MAKEFUN_OUTPUT_DIR``
when that variable is set).

The joke itself:

    I built a spreadsheet so beautiful I've stopped using it so the
    formatting doesn't get ruined.

Execution is fully deterministic and uses only the Python standard library:
each run produces the same fixed text with no trailing newline, so the
output bytes are identical on every run.
"""

import os
import sys

JOKE = (
    "I built a spreadsheet so beautiful I've stopped using it so the "
    "formatting doesn't get ruined."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
