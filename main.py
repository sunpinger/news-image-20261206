#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Entry program for make.fun's "news-image-20261206" bounty.

It writes ONE image -- the 6 December 2026 world-news infographic -- to
``/output/entry.png`` (or ``$MAKEFUN_OUTPUT_DIR/entry.png`` outside the grader).

The infographic is composed offline by ``render.py`` and shipped in this
repository as ``entry.png``.  This program copies those exact bytes to the
output directory; copying keeps the two grading runs byte-identical, which the
competition rules require.  Standard library only, no network.

    python3 main.py                       # writes /output/entry.png
    MAKEFUN_OUTPUT_DIR=out python3 main.py  # writes out/entry.png locally
"""

import os
import struct
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024          # gate: at most 1 MiB
MAX_DIM = 1024                   # gate: at most 1024x1024 pixels

HERE = Path(__file__).resolve().parent
SOURCE_IMAGE = HERE / "entry.png"


def _png_size(blob):
    """(width, height) from a PNG's IHDR, or None if it is not a PNG."""
    sig = b"\x89PNG\r\n\x1a\n"
    if len(blob) < 24 or blob[:8] != sig or blob[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def _jpeg_size(blob):
    """(width, height) from a JPEG's first frame header, or None."""
    if len(blob) < 3 or blob[0] != 0xFF or blob[1] != 0xD8 or blob[2] != 0xFF:
        return None
    at = 2
    n = len(blob)
    while at + 9 <= n:
        if blob[at] != 0xFF:
            return None
        marker = blob[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", blob[at + 5:at + 9])
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            at += 2 + struct.unpack(">H", blob[at + 2:at + 4])[0]
    return None


def picture_size(blob):
    """The image's (width, height), reading only its first bytes."""
    return _png_size(blob) or _jpeg_size(blob)


def refusals(blob, name="entry.png"):
    """Every gate limit this image is past, as human-readable lines."""
    problems = []
    if len(blob) > MAX_BYTES:
        problems.append("picture cap: %s is %d bytes (max %d)" % (name, len(blob), MAX_BYTES))
    size = picture_size(blob)
    if size is None:
        problems.append("picture: %s is neither a PNG nor a JPEG" % name)
        return problems
    width, height = size
    if width > MAX_DIM or height > MAX_DIM:
        problems.append(
            "picture cap: %s is %dx%d pixels (max %dx%d)"
            % (name, width, height, MAX_DIM, MAX_DIM)
        )
    return problems


def main(argv=None):
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    if not SOURCE_IMAGE.is_file():
        sys.stderr.write("main.py: missing source image %s\n" % SOURCE_IMAGE)
        return 1

    blob = SOURCE_IMAGE.read_bytes()
    (out_dir / "entry.png").write_bytes(blob)  # exact bytes, both runs identical

    size = picture_size(blob)
    facts = "%d bytes" % len(blob)
    if size is not None:
        facts += ", %dx%d pixels" % size
    sys.stderr.write("main.py: wrote entry.png (%s)\n" % facts)

    problems = refusals(blob)
    for line in problems:
        sys.stderr.write("main.py: %s\n" % line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
