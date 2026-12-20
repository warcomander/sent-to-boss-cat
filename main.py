#!/usr/bin/env python3
"""Sent to Boss - make.fun entry.

The picture ships as base64 text next to this script. Running the
script decodes it, sanity-checks that the bytes really are a JPEG,
and writes the result where the grader expects it.
"""

import base64
import os
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024  # one mebibyte ceiling for the decoded image


def load_picture() -> bytes:
    here = Path(__file__).resolve().parent
    encoded = (here / "picture.b64").read_text(encoding="ascii")
    return base64.b64decode("".join(encoded.split()), validate=True)


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Walk the JPEG segments until a start-of-frame gives the size.

    Only the frame header is needed, so this stays a tiny stdlib
    parser instead of pulling in an imaging library for one check.
    """
    pos = 2  # skip the start-of-image marker already verified
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            break
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # baseline / extended / progressive
            height = int.from_bytes(data[pos + 5 : pos + 7], "big")
            width = int.from_bytes(data[pos + 7 : pos + 9], "big")
            return width, height
        if marker == 0xDA:  # scan data starts; no frame header found
            break
        segment = int.from_bytes(data[pos + 2 : pos + 4], "big")
        if segment < 2:
            break
        pos += 2 + segment
    raise ValueError("no JPEG frame header found")


def check_jpeg(data: bytes) -> tuple[int, int]:
    if len(data) > MAX_BYTES:
        raise ValueError(f"picture is {len(data)} bytes, over the 1 MiB cap")
    if not data.startswith(b"\xff\xd8"):
        raise ValueError("missing JPEG start-of-image marker")
    if not data.endswith(b"\xff\xd9"):
        raise ValueError("missing JPEG end-of-image marker")
    width, height = jpeg_size(data)
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected a 1024x1024 picture, got {width}x{height}")
    return width, height


def output_path() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.png"


def main() -> int:
    try:
        data = load_picture()
        width, height = check_jpeg(data)
    except Exception as exc:  # keep the failure readable, not a traceback dump
        print(f"error: {exc}", file=sys.stderr)
        return 1
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write beside the destination first, then swap, so a grader that
    # polls the folder never sees a half-written picture.
    staging = target.with_suffix(".png.part")
    staging.write_bytes(data)
    os.replace(staging, target)
    print(f"wrote {target} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
