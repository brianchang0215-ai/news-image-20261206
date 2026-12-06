#!/usr/bin/env python3
"""Decode the bundled picture and place it where the harness looks for it."""

import base64
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
_BUNDLED = os.path.join(_HERE, "entry.png.b64")
_TARGET = "/output/entry.png"
_MAGIC = bytes((0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A))


def _load_payload():
    with open(_BUNDLED, "r", encoding="ascii") as handle:
        encoded = handle.read().strip()
    payload = base64.b64decode(encoded, validate=True)
    if not payload:
        raise ValueError("the bundled payload is empty")
    if not payload.startswith(_MAGIC):
        raise ValueError("the bundled payload is not a PNG image")
    return payload


def run():
    payload = _load_payload()
    os.makedirs(os.path.dirname(_TARGET), exist_ok=True)
    with open(_TARGET, "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    run()
