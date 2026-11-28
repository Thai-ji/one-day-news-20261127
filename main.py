"""Emit this competition's world-news front page as /output/entry.png.

entry.png (the 27 November 2026 world-news summary image, 1024x1024) is kept
byte-for-byte inside this repository. The grading sandbox has no network, so
the entrypoint simply copies the stored PNG into the writable output
directory; the produced bytes are identical on every run.
"""
import os
import shutil

# Resolve entry.png relative to this file, not the process working directory:
# the grader runs from a directory other than the repo root.
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(OUT_DIR, "entry.png"))


if __name__ == "__main__":
    main()
