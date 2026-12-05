#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one sentence — the excuse a developer blurts out in the first
second after deleting the production database — to stdout and to
$MAKEFUN_OUTPUT_DIR/entry.txt (the file the judge reads).
"""
import os
import sys

LINE = "I didn't delete production, I just promoted the empty database to production."


def main() -> int:
    line = LINE.strip()
    if not line or len(line) > 140 or "\n" in line or "\r" in line:
        print("entry line invalid: must be one line of 1-140 characters",
              file=sys.stderr)
        return 1
    if line.count(".") != 1 or not line.endswith("."):
        print("entry line invalid: must be exactly one sentence",
              file=sys.stderr)
        return 1
    # REVISION: a second sentence can also hide behind "!" or "?" — the
    # brief wants exactly one sentence, so reject any of those anywhere,
    # and reject doubled spaces the eye would read as a sentence break.
    if "!" in line or "?" in line or "  " in line:
        print("entry line invalid: must be exactly one sentence",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
