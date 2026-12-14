# SPDX-License-Identifier: MIT
"""Write one tiny invented holiday to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 140 characters that is
not only white space, so the entry is checked before it is written.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "Second-Chair Day: pull up an extra chair, put the best biscuit "
    "beside it, and text someone you miss: 'Seat's saved if you're passing.'"
)


def guard(text: str) -> str:
    """Return text unchanged if it passes the gate, else raise."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    text.encode("utf-8")  # raises if the text cannot be UTF-8
    return text


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> None:
    text = guard(ENTRY)
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
