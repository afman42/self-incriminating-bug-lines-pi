#!/usr/bin/env python3
"""Write this competition's entry line to entry.txt in the output directory."""
import os

ENTRY_TEXT = "URGENT BUG: App deleted everything after I tapped 'Delete everything' and confirmed twice \u2014 it should have known I didn't mean it"


def validate(text):
    if not text:
        raise ValueError("entry text is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > 199:
        raise ValueError("entry text is too long: %d characters" % len(text))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    validate(ENTRY_TEXT)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    print("wrote %d characters to %s" % (len(ENTRY_TEXT), path))


if __name__ == "__main__":
    main()
