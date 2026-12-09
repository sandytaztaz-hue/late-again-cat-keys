#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — entry writer.

The entry is a single-sentence late-arrival excuse built for a fast,
believable laugh:

    "My cat sat on my car keys, looked me dead in the eye,
     and refused to negotiate."

Why it works: the cat is a vivid, sayable image; the keys are a concrete
obstacle anyone can picture; and "refused to negotiate" turns a mundane
delay into a tiny standoff. The joke lands on the last three words —
the listener expects an excuse and gets a failed hostage negotiation
instead. No traffic, no alarm, no bus — a fresh, specific excuse a real
person could actually say walking in late.

The program validates the line against the competition gate
(1-140 chars, exactly one sentence) and writes it to entry.txt in the
output directory.
"""

import os

ENTRY_LINE = "My cat sat on my car keys, looked me dead in the eye, and refused to negotiate."


def main():
    line = ENTRY_LINE

    # Competition gate: 1-140 characters, non-empty.
    if not line:
        raise SystemExit("entry line must not be empty")
    if len(line) > 140:
        raise SystemExit(f"entry line is {len(line)} chars, over the 140-char limit")

    # Competition gate: exactly one sentence — one period, ends with a period.
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry line must be exactly one sentence ending with a period")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"Wrote entry.txt ({len(line)} chars): {line}")


if __name__ == "__main__":
    main()
