#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes one text message from a thirsty houseplant to its owner
after a week without water, and prints it. Stdlib only, deterministic.
"""
import os

LINE = "Day seven without water. My leaves are filing for emancipation, and you just walked past me to water the succulent."

# The gate allows 1-140 characters, one line, at most 20 words.
assert 1 <= len(LINE) <= 140, "line out of gate"
assert "\n" not in LINE and len(LINE.split()) <= 20, "line out of gate"

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
