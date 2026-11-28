#!/usr/bin/env python3
"""Sum up 27 November 2026 world news in one image.

Deterministic, no network: copies the pre-made entry.png
(a 1024x1024 front-page infographic summarising 27 Nov 2026)
to /output/entry.png.
"""
import os
import shutil
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")
def main():
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)
    os.chmod(DST_DIR, 0o755)
if __name__ == "__main__":
    main()
