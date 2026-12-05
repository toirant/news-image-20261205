#!/usr/bin/env python3
"""news-image-20261205 entry: copy the poster to /output/entry.png.

The poster (entry.png, 1024x1024, drawn in this session by
draw_poster.py) sums up the world news of Saturday 5 December 2026:
Papua unrest (62 killed), the Sarov nuclear-centre blast, the Kyiv
strikes, Lagarde's election as WEF chair, Bolton's sentencing, plus
an "also today" strip (RBI rate hike, Kim's return from China,
Bitcoin's slide, Ebola cases).

This program is deterministic and offline: it copies one fixed file
and prints the gate limits it was checked against, so both grader
runs write identical bytes. It never deletes the output directory
(the grader mounts it); it only creates it if missing.

Run it like the grader does:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(path):
    """Width and height from a PNG IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def gate_notes(path):
    """One line per gate limit the picture is past; none when inside."""
    notes = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        notes.append(
            "picture cap: entry.png is {:,} bytes (max {:,})".format(
                size, MAX_BYTES
            )
        )
    dims = png_size(path)
    if dims is None:
        notes.append("picture: entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        notes.append(
            "picture cap: entry.png is {}x{} pixels (max {}x{})".format(
                dims[0], dims[1], MAX_WIDTH, MAX_HEIGHT
            )
        )
    return notes


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    # The two grader runs must write the same bytes: refuse to report
    # success if the copy ever differs from the shipped poster.
    if sha256(SOURCE) != sha256(dest):
        print("error: copied entry.png differs from the shipped file",
              file=sys.stderr)
        sys.exit(1)
    for line in gate_notes(dest):
        print(line, file=sys.stderr)
    size = os.path.getsize(dest)
    dims = png_size(dest)
    print("wrote {} ({} bytes, {}x{} pixels)".format(dest, size, *dims))


if __name__ == "__main__":
    main()
