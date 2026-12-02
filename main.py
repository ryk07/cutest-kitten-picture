"""Cutest Kitten Picture Showdown — entry program.

Writes the single AI-generated kitten picture shipped in this repository
(kitten.png) to /output/entry.png, byte for byte, deterministically.

The picture: a tiny ginger tabby kitten caught mid-pounce, reaching up with
one small paw toward a large soap bubble that reflects the kitten's own face
back at it — huge amber eyes, warm golden morning light, soft knitted
blanket bokeh behind. One hero kitten, one fresh idea, readable at a glance.

Standard library only. Paths resolve from this file, never from the working
directory, so the program behaves identically wherever the grader runs it.
"""

import hashlib
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "kitten.png")
    out_dir = "/output"
    target = os.path.join(out_dir, "entry.png")

    with open(source, "rb") as fh:
        data = fh.read()

    # Sanity: a whole PNG, inside the competition gate (<= 1 MiB, <= 1024 px).
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("kitten.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > 1_048_576:
        print("kitten.png exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    # IHDR follows the 8-byte signature: 4-byte length, "IHDR", then width
    # and height as big-endian uint32s. Refuse anything over 1024x1024.
    if len(data) < 33 or data[12:16] != b"IHDR":
        print("kitten.png has no IHDR chunk", file=sys.stderr)
        return 1
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        print(f"kitten.png is {width}x{height}, over the 1024x1024 gate",
              file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(target, "wb") as fh:
        fh.write(data)

    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {target} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
