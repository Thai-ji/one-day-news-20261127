"""Write the 27 November 2026 world-news front page to /output/entry.png.

The image is drawn ahead of time by src/compose.py and stored in this
repository; at run time there is no network, so we copy its exact bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = "/output"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(OUT_DIR, "entry.png"))


if __name__ == "__main__":
    main()
