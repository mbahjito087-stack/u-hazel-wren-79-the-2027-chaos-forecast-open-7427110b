"""2027 Chaos Forecast entry for make.fun (program/v1).

Writes exactly one line to /output/entry.txt: a single original forecast,
at most 140 characters, of how chaotic the 2027 economic crisis will be.
"""

import os

ENTRY_TEXT = (
    "In March 2027 a Jakarta barista will charge Rp41,000 for a coffee, "
    "apologise while handing it over, and your salary will still say 2024."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_ok(text):
    """Check the sealed scorer's gate: UTF-8 text, 1 to 140 characters,
    not only whitespace, and a single line (no newline characters).
    Also rejects double spaces, which would waste the 140-char budget
    and read as a typo to the judge."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 140):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if "  " in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def verify_written(path, expected):
    """Read the file back and confirm it holds exactly the entry text."""
    with open(path, encoding="utf-8", newline="") as f:
        actual = f.read()
    if actual != expected:
        raise SystemExit("read-back mismatch: entry.txt differs from ENTRY_TEXT")
    return True


def main():
    if not gate_ok(ENTRY_TEXT):
        raise SystemExit("entry text fails the gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    verify_written(OUTPUT_PATH, ENTRY_TEXT)


if __name__ == "__main__":
    main()
