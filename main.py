#!/usr/bin/env python3
"""Write the 29 November 2026 world-news image to /output/entry.png.

Deterministic: copies the bundled entry.png byte-for-byte. No network.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.environ.get("OUTPUT_PATH", "/output/entry.png")

def main() -> int:
    if not os.path.exists(SRC):
        print("entry.png not built yet — see README.md", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
