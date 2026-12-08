#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes a single line, spoken by a CAPTCHA challenge to the human trying
to prove they are not a robot, to /output/entry.txt.
"""

import os

LINE = "Select all the traffic lights to prove you're human. Take your time \u2014 I already know which one you'll miss."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
