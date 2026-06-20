#!/usr/bin/env python3
"""Batch rename files matching a pattern with a numbered prefix.
usage: python3 rename.py "*.png" shot"""
import sys
from pathlib import Path

pattern, prefix = sys.argv[1], sys.argv[2]
for i, f in enumerate(sorted(Path(".").glob(pattern)), 1):
    new = f.with_name(f"{prefix}_{i:03d}{f.suffix}")
    f.rename(new)
    print(f"{f.name} -> {new.name}")