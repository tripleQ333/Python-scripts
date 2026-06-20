#!/usr/bin/env python3
"""Find duplicate files by content hash.
usage: python3 dupes.py ~/Pictures"""
import sys, hashlib
from pathlib import Path
from collections import defaultdict

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
seen = defaultdict(list)
for f in root.rglob("*"):
    if f.is_file():
        h = hashlib.md5(f.read_bytes()).hexdigest()
        seen[h].append(f)

for files in seen.values():
    if len(files) > 1:
        print("duplicate set:")
        for f in files:
            print(f"  {f}")