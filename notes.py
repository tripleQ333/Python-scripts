#!/usr/bin/env python3
"""Append a quick timestamped note to ~/notes.md, or list recent ones.
usage: python3 notes.py "ROP chain idea"   |   python3 notes.py --list"""
import sys
from datetime import datetime
from pathlib import Path

f = Path.home() / "notes.md"
if len(sys.argv) > 1 and sys.argv[1] == "--list":
    print(f.read_text() if f.exists() else "no notes yet")
else:
    line = f"- {datetime.now():%Y-%m-%d %H:%M}  {' '.join(sys.argv[1:])}\n"
    f.open("a").write(line)
    print("saved")