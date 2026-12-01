#!/usr/bin/env python3
"""Entry for u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870.

Writes one UTF-8 text of 1-199 chars to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).
"""

import os

LINE = "Salted peanuts in ice-cold Coke sink salty, float back fizzy, and turn the drink into a snack, proving carbonation is a condiment."


def main():
    text = LINE.strip()
    # single-line guard: collapse any whitespace/newlines to one tight line
    text = " ".join(text.split())
    # pairing guards: exactly one sentence, 1-199 chars, no newline
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of range"
    assert "\n" not in text
    assert text.endswith(".") and text.count(".") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
