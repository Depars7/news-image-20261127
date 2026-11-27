"""Copy the approved 27 November 2026 news broadsheet image to the entry output.

Run as ``python3 main.py`` (or ``python3 main.py --out output/entry.jpg``).
Deterministic: repeated runs produce a byte-identical output file.
Paths are resolved against this script's own directory, so the program
works from any working directory.
"""

import argparse
import os
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_IMAGE = os.path.join(BASE_DIR, "news-27nov-top1-style.jpg")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        default=os.path.join(BASE_DIR, "output", "entry.jpg"),
        help="Destination path for the entry image (default: output/entry.jpg)",
    )
    args = parser.parse_args()

    out = args.out
    if not os.path.isabs(out):
        out = os.path.join(BASE_DIR, out)
    out_dir = os.path.dirname(out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC_IMAGE, out)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
