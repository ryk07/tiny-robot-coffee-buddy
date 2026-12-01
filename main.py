"""Tiny Robot Coffee Buddy Art Jam entry.

Copies the original AI-generated picture of the tiny robot barista
(buddy.png, bundled next to this program) byte-for-byte to the output
path the competition requires: /output/entry.png.

Deterministic: the same input bytes always produce the same output
bytes. Paths are resolved from this file's own location, never from
the current working directory.
"""

import hashlib
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "buddy.png")
    destination = "/output/entry.png"

    with open(source, "rb") as handle:
        data = handle.read()

    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        sys.exit("buddy.png is not a PNG file")

    if len(data) > 1048576:
        sys.exit("buddy.png exceeds the 1 MiB limit")

    # PNG IHDR chunk: width and height are big-endian uint32 at bytes 16-23.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        sys.exit("buddy.png is %dx%d, over the 1024x1024 limit" % (width, height))
    if width != height:
        sys.exit("buddy.png is %dx%d, the picture must be square" % (width, height))

    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write(data)

    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (destination, len(data), digest))


if __name__ == "__main__":
    main()
