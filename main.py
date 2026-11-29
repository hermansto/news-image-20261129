"""news-image-20261129: copy the pre-rendered entry.png to the output dir.

Stdlib only. Verifies the PNG (signature, per-chunk CRC, IHDR dimensions,
bit depth and colour type, at least one IDAT chunk, IEND terminator with no
trailing bytes, size limit, sha256) and then copies it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.png, re-reading the destination to confirm the
copy. Writes only to that directory; never deletes the output directory
itself (it may be a mount point in the grader).
"""

import hashlib
import os
import struct
import sys
import zlib

EXPECTED_SHA256 = "9a9cdbd9d156883a831080e7628d32e00c5e2f4c16bc95c7ad04846fa583dde5"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
# This entry is an 8-bit RGB/RGBA image as rendered by the local draw tool.
ALLOWED_COLOUR_TYPES = (2, 6)


def fail(message):
    print(f"main.py: ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def verify_png(data):
    if len(data) > MAX_BYTES:
        fail(f"entry.png is {len(data)} bytes, over the {MAX_BYTES} limit")
    if not data.startswith(PNG_SIGNATURE):
        fail("entry.png does not start with the PNG signature")
    pos = len(PNG_SIGNATURE)
    saw_ihdr = False
    saw_idat = False
    saw_iend = False
    idat_bytes = 0
    width = height = None
    first = True
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            fail(f"chunk {ctype!r} is truncated")
        if first and ctype != b"IHDR":
            fail(f"first chunk is {ctype!r}, expected IHDR")
        first = False
        chunk_data = data[pos + 8:pos + 8 + length]
        stored_crc = struct.unpack(">I", data[pos + 8 + length:end])[0]
        actual_crc = zlib.crc32(ctype + chunk_data) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            fail(f"chunk {ctype!r} CRC mismatch")
        if ctype == b"IHDR":
            if saw_ihdr:
                fail("duplicate IHDR chunk")
            saw_ihdr = True
            width, height = struct.unpack(">II", chunk_data[:8])
            bit_depth = chunk_data[8]
            colour_type = chunk_data[9]
            if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
                fail(f"dimensions {width}x{height}, expected "
                     f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}")
            if bit_depth != 8:
                fail(f"IHDR bit depth {bit_depth}, expected 8")
            if colour_type not in ALLOWED_COLOUR_TYPES:
                fail(f"IHDR colour type {colour_type}, expected 2 or 6")
        elif ctype == b"IDAT":
            saw_idat = True
            idat_bytes += length
        elif ctype == b"IEND":
            saw_iend = True
            if end != len(data):
                fail("trailing bytes after IEND")
            break
        pos = end
    if not saw_ihdr:
        fail("missing IHDR chunk")
    if not saw_idat or idat_bytes == 0:
        fail("missing or empty IDAT chunk")
    if not saw_iend:
        fail("missing IEND chunk")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")
    with open(src, "rb") as fh:
        data = fh.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        fail(f"entry.png sha256 {digest} does not match expected "
             f"{EXPECTED_SHA256}")
    width, height = verify_png(data)
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)
    with open(dest, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).hexdigest() != digest:
        fail("destination copy sha256 mismatch after write")
    print(f"main.py: wrote {dest} ({width}x{height}, "
          f"{len(data)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
