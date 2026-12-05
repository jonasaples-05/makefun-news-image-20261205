#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

Deterministic and offline: it validates the bundled entry.png that
sits next to this file (PNG format, 1024x1024, under the 1 MiB limit)
and copies it. No network access, no randomness, so two runs write
identical bytes.

The bundled image is a newspaper front page for Saturday,
5 December 2026, drawn by render.py in this repository with Pillow:
six verified stories from that day's world news.
"""
import argparse
import hashlib
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def validate_png(path: str) -> int:
    """Check the bundled image is a 1024x1024 PNG under the 1 MiB limit.

    Returns the file size in bytes. Exits with a clear message when
    the file is missing, is not a PNG, has the wrong dimensions, or
    is too large. Also verifies the PNG chunk structure: every chunk
    must carry a correct CRC, and the file must end with an IEND
    chunk, so a truncated or corrupted image is rejected instead of
    being copied to the output.
    """
    if not os.path.isfile(path):
        raise SystemExit(f"missing entry image: {path}")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry image too large: {size} bytes (limit {MAX_BYTES})")
    with open(path, "rb") as f:
        data = f.read()
    if data[:8] != PNG_MAGIC or data[12:16] != b"IHDR":
        raise SystemExit("entry image is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(f"entry image is {width}x{height}, expected 1024x1024")
    if not _chunks_ok(data):
        raise SystemExit("entry image has a bad PNG chunk (CRC or missing IEND)")
    return size


def _chunks_ok(data: bytes) -> bool:
    """Walk the PNG chunks, checking each CRC and the final IEND."""
    pos = 8
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        chunk_type = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            return False
        stored_crc = struct.unpack(">I", data[pos + 8 + length:end])[0]
        if zlib.crc32(chunk_type + data[pos + 8:pos + 8 + length]) != stored_crc:
            return False
        if chunk_type == b"IEND":
            return end == len(data)
        pos = end
    return False


def sha256_of(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def png_info(path: str) -> dict:
    """Read the IHDR fields of a PNG: dimensions, bit depth, colour type."""
    with open(path, "rb") as f:
        header = f.read(33)
    width, height, bit_depth, colour_type = struct.unpack(">IIBB", header[16:26])
    colour_names = {0: "grayscale", 2: "truecolour", 3: "indexed",
                    4: "grayscale+alpha", 6: "truecolour+alpha"}
    return {"width": width, "height": height, "bit_depth": bit_depth,
            "colour_type": colour_names.get(colour_type, f"unknown({colour_type})")}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=DST,
                        help="where to write the entry image (default: %(default)s)")
    parser.add_argument("--verify-only", action="store_true",
                        help="only check the existing output matches the source, do not rewrite it")
    parser.add_argument("--info", action="store_true",
                        help="print the entry image's dimensions, colour type, size and sha256, then exit")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    size = validate_png(SRC)
    if args.info:
        info = png_info(SRC)
        print(f"entry {SRC}: {info['width']}x{info['height']}, "
              f"{info['bit_depth']}-bit {info['colour_type']}, "
              f"{size} bytes, sha256={sha256_of(SRC)}")
        return
    if args.verify_only:
        if not os.path.isfile(args.output):
            raise SystemExit(f"no output to verify: {args.output}")
        if sha256_of(args.output) != sha256_of(SRC):
            raise SystemExit(f"output does not match source: {args.output}")
        print(f"verified {args.output} sha256={sha256_of(SRC)} ({size} bytes)")
        return
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    shutil.copyfile(SRC, args.output)
    if sha256_of(args.output) != sha256_of(SRC):
        raise SystemExit(f"copy failed: {args.output} differs from source")
    print(f"wrote {args.output} sha256={sha256_of(SRC)} ({size} bytes)")


if __name__ == "__main__":
    sys.exit(main())
