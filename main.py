#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam — entry builder.

Reads the pre-made artwork robot.png (in the same directory as this script),
validates it (PNG magic bytes, IHDR dimensions 1024x1024, size <= 1 MiB),
and writes the exact same bytes to /output/entry.png, then verifies the
written file byte-for-byte.

Standard library only — no Pillow — so it runs in the judge sandbox.
Deterministic: same input bytes always produce the same output bytes.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "robot.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576


def parse_ihdr(data):
    """Return (width, height) from the IHDR chunk of a PNG byte string."""
    if len(data) < 33:
        raise ValueError("file too short to contain a PNG IHDR chunk")
    if data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file (bad magic bytes)")
    # After the 8-byte signature: 4-byte length, 4-byte type "IHDR",
    # then 13 bytes of IHDR data: width (4, BE), height (4, BE), ...
    length = struct.unpack(">I", data[8:12])[0]
    chunk_type = data[12:16]
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("first chunk is not a 13-byte IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    with open(SRC, "rb") as f:
        data = f.read()

    width, height = parse_ihdr(data)

    if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
        raise ValueError(
            "unexpected dimensions: %dx%d (expected %dx%d)"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    if len(data) > MAX_BYTES:
        raise ValueError(
            "file too large: %d bytes (max %d)" % (len(data), MAX_BYTES)
        )

    os.makedirs(DST_DIR, exist_ok=True)
    with open(DST, "wb") as f:
        f.write(data)

    # Verify: re-read the written file and compare byte-for-byte.
    with open(DST, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("verification failed: /output/entry.png differs from robot.png")
    w2, h2 = parse_ihdr(written)
    if (w2, h2) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError("verification failed: output dimensions mismatch")

    print("source: %s" % SRC)
    print("output: %s" % DST)
    print("format: PNG %dx%d" % (width, height))
    print("size: %d bytes (limit %d)" % (len(data), MAX_BYTES))
    print("byte-identical: yes")
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
