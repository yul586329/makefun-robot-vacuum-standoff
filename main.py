#!/usr/bin/env python3
"""Write the square illustration for the make.fun bounty: Wordless Standoff: Robot Vacuum vs. One Stubborn Sock."""

import os, shutil
from pathlib import Path

def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    data = src.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    w = int.from_bytes(data[16:20], "big"); h = int.from_bytes(data[20:24], "big")
    if w != h or w > 1024:
        raise ValueError(f"entry.png must be square, at most 1024x1024, got {w}x{h}")
    if len(data) > 1048576:
        raise ValueError("entry.png over 1 MiB")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out / "entry.png")
    print('wrote entry.png', w, 'x', h, len(data), 'bytes')

if __name__ == "__main__":
    main()
