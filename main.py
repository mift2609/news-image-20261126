#!/usr/bin/env python3
"""Copy the pre-rendered 26 November 2026 news poster to the output dir.

The poster (entry.png, 1024x1024, shipped beside this file) was rendered
once with Pillow + DejaVu fonts. This program uses only the Python standard
library, so it runs in the bare grader image with no third-party packages.

It copies entry.png to $MAKEFUN_OUTPUT_DIR/entry.png (default /output),
then verifies the copy: same byte size, same SHA-256 digest, at most 1 MiB,
and the shipped file is a real 1024x1024 PNG (checked from its IHDR chunk).

Run:  python3 -P -s main.py
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
SOURCE_NAME = "entry.png"
DEST_NAME = "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def png_dimensions(path):
    """Return (width, height) from the PNG IHDR chunk, or None if invalid."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        return None
    length, chunk_type = struct.unpack(">I4s", header[8:16])
    if chunk_type != b"IHDR" or length != 13:
        return None
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dest = os.path.join(out_dir, DEST_NAME)

    if not os.path.isfile(source):
        print(f"error: source image not found: {source}", file=sys.stderr)
        return 1

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        print(f"error: source image is {size} bytes, over the 1 MiB limit",
              file=sys.stderr)
        return 1

    dims = png_dimensions(source)
    if dims is None:
        print("error: source image is not a valid PNG", file=sys.stderr)
        return 1
    if dims != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(f"error: source image is {dims[0]}x{dims[1]}, "
              f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}", file=sys.stderr)
        return 1

    digest = sha256_of(source)

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, dest)

    copied_size = os.path.getsize(dest)
    copied_digest = sha256_of(dest)
    if copied_size != size or copied_digest != digest:
        print("error: verification failed - copied file differs from source",
              file=sys.stderr)
        return 1

    print(f"wrote {dest} ({copied_size} bytes, "
          f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, sha256 {copied_digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
