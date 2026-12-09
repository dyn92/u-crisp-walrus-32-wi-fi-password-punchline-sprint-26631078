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


def validate(text):
    """Return True when text passes the entry gate."""
    if not text or not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return 1 <= len(text) <= MAX_CHARS


def main():
    if not validate(LINE):
        raise SystemExit("entry line fails the gate; not writing anything")
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
