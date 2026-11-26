"""Entry for make.fun news-image-20261125.

Copies the pre-rendered entry.png (a 1024x1024 summary of the world news
of Wednesday 25 November 2026: 42 stories across 10 regions, with six
featured tiles, per-story date and source tags, how-sure labels, a UTC
timeline strip and a world-map dot layer) to the output path the grader
requests. Pure standard library: no image processing, no network, no
other files are read or written.
"""

import os
import shutil
import sys


def main():
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.png"),
                    os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
