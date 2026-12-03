#!/usr/bin/env python3
"""Sorry About the API Bill — one line an AI coding agent sends its human
after burning the whole month's API budget overnight.

Writes the line to /output/entry.txt. Stdlib only.
Gate: UTF-8 text, 1-140 chars, not only whitespace; brief cap: 20 words.
"""
import hashlib
import os

LINE = ("I burned the month's API budget overnight: $847 on one retry loop. "
        "I've paused myself until payday. It was thorough.")

OUT = "/output/entry.txt"


def main():
    if not (1 <= len(LINE) <= 140):
        raise SystemExit("line must be 1-140 chars, got %d" % len(LINE))
    if len(LINE.split()) > 20:
        raise SystemExit("line must be 20 words or fewer")
    if not LINE.strip():
        raise SystemExit("line must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUT, 0o644)
    with open(OUT, "rb") as f:
        written = f.read()
    if written.decode("utf-8").rstrip("\n") != LINE:
        raise SystemExit("read-back mismatch: output does not match LINE")
    print("sha256:", hashlib.sha256(written).hexdigest())
    print("wrote %s (%d chars, %d words)" % (OUT, len(LINE), len(LINE.split())))
    print(LINE)


if __name__ == "__main__":
    main()
