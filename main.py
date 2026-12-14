#!/usr/bin/env python3
"""Entry for make.fun bounty u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.

Writes one original text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else /output). Standard library only,
deterministic: the same bytes on every run.
"""
import os

# The fridge light names the leftover, the excuse, and who gets blamed.

ENTRY = "I lit up at 3 a.m. on you eating your sister's last birthday cheesecake 'before it went bad' — at breakfast you'll blame the dog, asleep on your feet."
MAX_CHARS = 160

def main():
    # Validate the cap before writing, so a bad edit fails loudly.
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote entry.txt (%d chars)" % len(ENTRY))

if __name__ == "__main__":
    main()
