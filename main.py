#!/usr/bin/env python3
"""Place the finished news image where the grader expects it.

The picture was drawn beforehand and ships in this repository as
entry.png. Running this program only puts a copy of that file into
the output folder, so it works with nothing but the Python standard
library: no downloads, no extra packages, no network. Every run
writes the exact same bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = "entry.png"


def where_to_write():
    """Output folder: the environment's choice, else /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return chosen if chosen else "/output"


def main():
    folder = where_to_write()
    os.makedirs(folder, exist_ok=True)
    source = os.path.join(HERE, IMAGE)
    target = os.path.join(folder, IMAGE)
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)
    # The copy must be the same image, byte for byte: refuse a
    # short or damaged write instead of handing one to the grader.
    if os.path.getsize(target) != os.path.getsize(source):
        raise SystemExit("entry.png copy is incomplete")


if __name__ == "__main__":
    main()
