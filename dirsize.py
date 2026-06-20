#!/usr/bin/env python3
"""Show total size of each subfolder, largest first.
usage: python3 dirsize.py ~/projects"""
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
sizes = {}
for d in [p for p in root.iterdir() if p.is_dir()]:
    sizes[d.name] = sum(f.stat().st_size for f in d.rglob("*") if f.is_file())

for name, size in sorted(sizes.items(), key=lambda x: -x[1]):
    print(f"{size/1048576:8.1f} MB  {name}")