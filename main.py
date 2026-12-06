#!/usr/bin/env python3
"""Copy the bundled entry.png to the grader output directory.

Standard library only. No image work happens here: entry.png is a
finished front page drawn beforehand and shipped in this repository.
"""
import os
import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dst = out_dir / "entry.png"

    data = src.read_bytes()
    if not data.startswith(PNG_MAGIC):
        print("error: entry.png is not a PNG file", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("error: entry.png is %d bytes, over the 1 MiB limit" % len(data),
              file=sys.stderr)
        return 1

    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    if dst.read_bytes() != data:
        print("error: copied file differs from source", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
