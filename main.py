"""Funniest 3 AM Trading Bot Status Line entry.

Writes one status line from an AI trading bot to /output/entry.txt.
The gate accepts UTF-8 text of 1 to 140 characters, not only white space.
"""

import os

ENTRY = 'Price tagged my stop, reversed, and kept going. I\'m documenting this under "personal."'
LIMIT = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> str:
    """Return the entry unchanged if it passes the gate, else raise."""
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(entry) <= LIMIT:
        raise ValueError(f"entry is {len(entry)} characters, limit is {LIMIT}")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry


def run(output_path: str = OUTPUT_PATH) -> str:
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(entry)
    return entry


if __name__ == "__main__":
    run()
