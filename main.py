#!/usr/bin/env python3
"""Turn the base64 picture bundled with this entry back into a PNG file."""

from pathlib import Path
import base64
import sys

# The encoded picture sits next to this file; the harness reads the
# decoded result from a fixed location.
SOURCE = Path(__file__).resolve().parent / "entry.png.b64"
DESTINATION = Path("/output/entry.png")

# A PNG file always begins with these eight bytes.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def decode_picture():
    """Read the bundled text, decode it, and confirm it is really a PNG."""
    text = SOURCE.read_text(encoding="ascii").strip()
    picture = base64.b64decode(text, validate=True)
    if not picture.startswith(PNG_SIGNATURE):
        raise ValueError("bundled data does not start with a PNG signature")
    return picture


def main():
    picture = decode_picture()
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(picture)
    return 0


if __name__ == "__main__":
    sys.exit(main())
