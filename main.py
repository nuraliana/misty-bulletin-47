#!/usr/bin/env python3
"""Entry program for "The World in One Page - 5 December 2026".

Copies the pre-rendered entry.png (drawn by draw.py with PIL) into the
directory named by MAKEFUN_OUTPUT_DIR, then verifies the copy: it must
start with the PNG magic bytes and be byte-identical to the source.

Standard library only. No network access.
"""

import hashlib
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        data = f.read()

    if data[:8] != PNG_MAGIC:
        print("entry.png does not start with the PNG magic bytes",
              file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)

    with open(dst, "rb") as f:
        copied = f.read()

    if copied != data:
        print("copied entry.png is not byte-identical to the source",
              file=sys.stderr)
        return 1

    print("wrote %s (%d bytes, sha256 %s)"
          % (dst, len(copied), hashlib.sha256(copied).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
