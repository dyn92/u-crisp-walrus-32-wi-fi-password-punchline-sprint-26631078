#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes one single-line joke about Wi-Fi passwords to /output/entry.txt.
The gate accepts UTF-8 text of 1 to 140 characters, so the line is
validated before it is written.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140

# The joke: the setup is a router whose factory password was never
# changed; the turn reframes that neglect as a family motto.
LINE = (
    "Our Wi-Fi password has been 'changeme' for six years "
    "\u2014 at this point it's not a default setting, it's a family motto."
)


def gate_errors(text):
    """Return a list of gate violations for text (empty list = passes).

    Each rule of the bounty gate maps to one named problem so a failing
    entry says exactly which rule it broke instead of a bare False.
    """
    problems = []
    if not text or not text.strip():
        problems.append("entry is empty or whitespace-only")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"entry must be 1..{MAX_CHARS} characters, got {len(text)}")
    return problems


def validate(text):
    """Return True when text passes the entry gate."""
    return not gate_errors(text)


def write_entry(text, path):
    """Write text to path, creating the parent directory if needed.

    Returns the number of characters written.
    """
    out_dir = os.path.dirname(path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return len(text)


def main():
    problems = gate_errors(LINE)
    if problems:
        raise SystemExit("entry line fails the gate: " + "; ".join(problems))
    written = write_entry(LINE, OUTPUT_PATH)
    print(f"wrote {written} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
