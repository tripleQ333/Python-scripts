#!/usr/bin/env python3
"""Sort files in a folder into subfolders by extension.
usage: python3 organize.py ~/Downloads"""
import sys, shutil
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
for f in root.iterdir():
    if f.is_file():
        bucket = root / (f.suffix.lstrip(".").lower() or "noext")
        bucket.mkdir(exist_ok=True)
        shutil.move(str(f), bucket / f.name)
        print(f"{f.name} -> {bucket.name}/")