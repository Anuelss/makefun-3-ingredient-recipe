#!/usr/bin/env python3
"""Entry for make.fun: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (at most 160 characters) to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
Pure Python standard library only.
"""

import os
import sys

LINE = (
    "Sear cabbage wedges cut-side down in foaming browned butter, "
    "untouched 8 minutes, then lemon juice: charred-sweet, nutty, "
    "bright — a steakhouse side."
)


def main() -> int:
    if not 1 <= len(LINE) <= 160:
        print(f"entry line is {len(LINE)} characters, must be 1-160", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("entry must be one non-blank line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Read the file back and verify it holds exactly the entry line,
    # so a truncated or re-encoded write fails loudly instead of
    # silently submitting a broken entry.
    with open(path, "rb") as handle:
        written = handle.read()
    expected = (LINE + "\n").encode("utf-8")
    if written != expected:
        print("read-back mismatch: entry.txt does not match the entry line", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
