#!/usr/bin/env python3
"""Copy the committed front page (entry.png) into the output directory.

Entry for the make.fun bounty news-image-20261127: Friday 27 November
2026 summed up in one image. The page was researched from the wires,
audited twice for date accuracy and drawn in code; this script is only
the delivery step. Standard library only, no network access, and two
runs write identical bytes.
"""

import os
import shutil
import struct
import sys

ENTRY_NAME = "entry.png"
EXPECTED_SIZE = (819, 1024)


def png_dimensions(path):
    """Read width and height from the PNG IHDR chunk, or None."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def output_dir():
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY_NAME)
    if not os.path.isfile(src):
        print(f"error: {ENTRY_NAME} not found beside main.py", file=sys.stderr)
        return 1
    dims = png_dimensions(src)
    if dims is None:
        print(f"error: {ENTRY_NAME} is not a readable PNG", file=sys.stderr)
        return 1
    if dims != EXPECTED_SIZE:
        print(f"error: {ENTRY_NAME} is {dims[0]}x{dims[1]}, expected "
              f"{EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, ENTRY_NAME)
    shutil.copyfile(src, dest)
    size = os.path.getsize(dest)
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
