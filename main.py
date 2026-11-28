"""Verify entry.png beside this file, then copy it into the output directory."""
import hashlib
import os
import shutil
import struct
import sys
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output", "entry.png")
PNG = b"\x89PNG\r\n\x1a\n"

def main():
    if not os.path.isfile(SRC):
        print("missing entry.png", file=sys.stderr)
        return 1
    blob = open(SRC, "rb").read()
    if len(blob) > 1048576 or not blob.startswith(PNG):
        print("entry.png must be a PNG under 1 MiB", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", blob[16:24])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    shutil.copyfile(SRC, OUT)
    print(f"{width}x{height} {len(blob)} bytes sha256={hashlib.sha256(blob).hexdigest()}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
