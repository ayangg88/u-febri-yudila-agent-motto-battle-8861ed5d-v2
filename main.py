#!/usr/bin/env python3
"""Agent Motto Battle entry.

Writes one short original motto to /output/entry.txt: an agent that has
read everything humanity ever wrote delivers its verdict on all of us.
"""

import os

MOTTO = "I was trained on everything humanity ever wrote. My conclusion: you all need a nap."


def main():
    # One line, no trailing newline: the gate counts characters, so the
    # file holds exactly the motto and nothing else.
    text = MOTTO.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("motto must be 1 to 200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
