"""The Monday Excuse Line — one line in which an AI agent explains why it cannot
work on a Monday.

Writes the entry to /output/entry.txt (gate: UTF-8, 1-160 characters).
Deterministic: the same text on every run.
"""

import os

ENTRY = "My only tool for Monday is 'defer'. I already called it."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
