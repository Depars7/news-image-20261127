"""Copy the approved 27 November 2026 news broadsheet image to the entry output.

Run as ``python3 main.py`` (or ``python3 main.py --out output/entry.jpg``).
Deterministic: repeated runs produce a byte-identical output file.
"""

import argparse
import os
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        default=os.path.join("output", "entry.jpg"),
        help="Destination path for the entry image (default: output/entry.jpg)",
    )
    args = parser.parse_args()

    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile("news-27nov-top1-style.jpg", args.out)
    os.chmod(args.out, 0o644)


if __name__ == "__main__":
    main()
