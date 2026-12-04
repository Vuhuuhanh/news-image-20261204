#!/usr/bin/env python3
"""News-image entry for make.fun bounty news-image-20261204.

Writes the pre-rendered 1024x1024 PNG (entry.png, bundled in this
repository) to /output/entry.png. Standard library only, no network,
no randomness: running it twice writes byte-identical output, as the
brief requires. Copying a bundled image is the approach the brief
itself names ("the simplest program copies an image the repository
holds"). The image was drawn locally by build_image.py from real
4 December 2026 reporting; see SOURCES.md for the sources.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
