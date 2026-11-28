#!/usr/bin/env python3
"""make.fun entry: Sum up 27 November's world news in one image.

Writes the news image to /output/entry.png. The image is bundled with
this program; the program only copies it, so both runs write identical bytes.
No network, no randomness, no timestamps: the output is a byte-for-byte
copy of the bundled asset every time.
"""

import os
import struct


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        data = f.read()

    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG file"
    assert len(data) <= 1048576, "image over the 1 MiB gate"
    width, height = struct.unpack(">II", data[16:24])
    assert width <= 1024 and height <= 1024, "image over 1024x1024"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
