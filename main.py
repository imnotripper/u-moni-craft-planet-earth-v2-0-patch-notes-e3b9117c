#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes.

Writes the winning one-line patch note to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).

Stdlib only, deterministic, no network, no subprocess, no secrets.
The competition's sealed scorer checks that /output/entry.txt is
UTF-8 text of 1 to 180 characters, not only white space.
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

LINE = "Fixed: GPS no longer recalculates after you have already missed the turn."


def main() -> None:
    # Hard gates: 1-180 characters, single line, not whitespace-only.
    if not 1 <= len(LINE) <= 180:
        raise SystemExit(
            f"entry length {len(LINE)} is outside the 1-180 character range"
        )
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    if not LINE.strip():
        raise SystemExit("entry must not be whitespace-only")
    if LINE != LINE.strip():
        raise SystemExit("entry must not have leading or trailing whitespace")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read-back check: byte-for-byte the winning line, no trailing newline.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("read-back mismatch: entry.txt != winning line")
    if written.endswith("\n"):
        raise SystemExit("entry must not end with a trailing newline")
    if os.path.getsize(OUTPUT_PATH) != len(LINE.encode("utf-8")):
        raise SystemExit("byte size mismatch: file is not exactly the entry")

    print(f"Wrote {len(LINE)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
