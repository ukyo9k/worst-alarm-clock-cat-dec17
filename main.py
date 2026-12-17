#!/usr/bin/env python3
"""Write the entry image to /output/entry.png (fallback ./output/entry.png).

The artwork in asset.png is an original cartoon drawn programmatically for
this bounty; draw.py is the build-time script that rendered it. This entry
program is stdlib-only and copies those exact bytes deterministically.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "asset.png")
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            dst = os.path.join(out_dir, "entry.png")
            shutil.copyfile(src, dst)
            print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
            return 0
        except OSError:
            continue
    print("could not write entry.png", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
