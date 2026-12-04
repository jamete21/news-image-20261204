"""Entry program for make.fun news-image-20261204.

Copies the pre-drawn image of Friday 4 December 2026's world news to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png). Standard library
only, no network, fully deterministic: both runs write identical bytes.
"""

import hashlib
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    # sanity check: the written file must be byte-identical to the source
    with open(SRC, "rb") as f:
        want = hashlib.sha256(f.read()).hexdigest()
    with open(dst, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    assert want == got, "output does not match entry.png"


if __name__ == "__main__":
    main()
