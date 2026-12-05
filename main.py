#!/usr/bin/env python3
"""Check the breakfast photo, then hand it over untouched.

The photograph is the entry itself. All this script does is prove the
file is a sound PNG of the expected shape and size, and then copy it
byte for byte into the folder the grader looks at. Nothing in the
picture is decoded, re-encoded, or altered in any way.
"""

import binascii
import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_TOTAL_BYTES = 1_048_576
MAX_SIDE_PIXELS = 1024
SOURCE_NAME = "entry.png"


def die(message):
    """Report a problem and stop without writing anything."""
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def check_signature(blob):
    if len(blob) < len(PNG_SIGNATURE):
        die("file is shorter than the PNG signature")
    if blob[: len(PNG_SIGNATURE)] != PNG_SIGNATURE:
        die("file does not start with the PNG signature")


def check_chunks(blob):
    """Walk every chunk, checking CRCs and the required chunk order.

    Returns the (width, height) read from the IHDR chunk.
    """
    pos = len(PNG_SIGNATURE)
    first = True
    width = height = None
    saw_image_data = False

    while True:
        if pos + 8 > len(blob):
            die("ran out of bytes while reading a chunk header")
        (length,) = struct.unpack(">I", blob[pos : pos + 4])
        chunk_type = blob[pos + 4 : pos + 8]
        data_start = pos + 8
        data_end = data_start + length
        if data_end + 4 > len(blob):
            die("chunk %r claims more bytes than the file holds" % chunk_type)
        stored_crc = struct.unpack(">I", blob[data_end : data_end + 4])[0]
        actual_crc = binascii.crc32(chunk_type + blob[data_start:data_end])
        actual_crc &= 0xFFFFFFFF
        if stored_crc != actual_crc:
            die("CRC mismatch in chunk %r" % chunk_type)

        if first:
            if chunk_type != b"IHDR":
                die("first chunk is not IHDR")
            if length != 13:
                die("IHDR chunk has an unexpected length")
            (width, height) = struct.unpack(
                ">II", blob[data_start : data_start + 8]
            )
            if width > MAX_SIDE_PIXELS or height > MAX_SIDE_PIXELS:
                die(
                    "image is %dx%d, larger than the %dpx limit"
                    % (width, height, MAX_SIDE_PIXELS)
                )
            first = False

        if chunk_type == b"IDAT":
            saw_image_data = True

        pos = data_end + 4

        if chunk_type == b"IEND":
            if pos != len(blob):
                die("bytes found after the IEND chunk")
            break

    if not saw_image_data:
        die("no IDAT chunk found, so there is no image data")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    try:
        with open(source, "rb") as handle:
            blob = handle.read()
    except OSError as exc:
        die("cannot read %s: %s" % (SOURCE_NAME, exc))

    if len(blob) > MAX_TOTAL_BYTES:
        die("file is %d bytes, over the 1 MiB limit" % len(blob))
    check_signature(blob)
    width, height = check_chunks(blob)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        destination = os.path.join(out_dir, SOURCE_NAME)
        with open(destination, "wb") as handle:
            handle.write(blob)
    except OSError as exc:
        die("cannot write output: %s" % exc)

    print(
        "ok: entry.png %dx%d, %d bytes copied to %s"
        % (width, height, len(blob), destination)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
