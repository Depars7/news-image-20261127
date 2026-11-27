"""Copy the approved 27 November 2026 news broadsheet image to the entry output.

Output contract (from the kit's competition.yaml / starter): the grading
harness mounts the repository READ-ONLY at /bot and only the directory
named by the MAKEFUN_OUTPUT_DIR environment variable (default /output)
is writable. The program therefore writes the image to
``<MAKEFUN_OUTPUT_DIR>/entry.png``. The file is named entry.png even
though its bytes are the JPEG broadsheet, because that is the name the
gate expects. Run as ``python3 main.py`` (or override the destination
with ``python3 main.py --out <path>``). Deterministic: repeated runs
produce a byte-identical output file. Paths are resolved against this
script's own directory, so the program works from any working directory.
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
        default=os.path.join(
            os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png"
        ),
        help="Destination path for the entry image "
        "(default: $MAKEFUN_OUTPUT_DIR/entry.png, /output/entry.png). "
        "A relative --out is resolved against this script's directory.",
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
