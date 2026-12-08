#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes a single line, spoken by a CAPTCHA challenge to the human trying
to prove they are not a robot, to /output/entry.txt.
"""

import os

LINE = "Select all the traffic lights to prove you're human. Take your time \u2014 I already know which one you'll miss."

def main():
    # Self-check the gate before writing: the sealed scorer only accepts
    # UTF-8 text of 1-200 characters, a single line, not only whitespace.
    # Failing fast here means a bad line never reaches the judge.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
