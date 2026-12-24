#!/usr/bin/env python3
"""Backup reindeer naming line, rewritten by hand on 2026-12-24.

Greg's introduction is written to entry.txt inside
$MAKEFUN_OUTPUT_DIR (or /output in the grader), with the
line length-checked before the write.
"""
import os
import sys

INTRO = (
    "Meet Greg, the backup reindeer: no glow, no song, just a "
    "thermos, a map he refuses to fold, and 200 years of being "
    "'on call'."
)
CAP = 160


def check(intro):
    if not intro.strip():
        return "introduction is empty"
    if len(intro) > CAP:
        return f"introduction is {len(intro)} chars, cap {CAP}"
    return None


def deliver(intro):
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, "entry.txt")
    encoded = (intro + "\n").encode("utf-8")
    with open(destination, "wb") as stream:
        stream.write(encoded)
    os.chmod(destination, 0o644)
    with open(destination, "rb") as stream:
        if stream.read() != encoded:
            return "delivered introduction failed readback"
    print(f"delivered Greg in {len(intro)} characters")
    return None


def main():
    fault = check(INTRO) or deliver(INTRO)
    if fault:
        print(fault, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
