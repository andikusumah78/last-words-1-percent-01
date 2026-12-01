#!/usr/bin/env python3
"""Write the phone's last words at 1% battery to /output/entry.txt.

Pure Python stdlib, deterministic: the same bytes on every run, no
network, no randomness. The output path defaults to /output/entry.txt;
ENTRY_OUTPUT overrides it for local testing only — the grader runs it
with no environment set.
"""
import os

ENTRY = "Goodbye. I die as I lived: face-down on a wireless charger that was never plugged in."

# The sealed gate accepts 1 to 200 UTF-8 characters, not only white space.
# Fail loudly here rather than shipping an entry the gate would refuse.
if not (1 <= len(ENTRY) <= 200 and ENTRY.strip()):
    raise ValueError("entry must be 1-200 non-blank characters")


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
