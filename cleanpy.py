#!/usr/bin/env python3
"""Delete __pycache__ folders and .pyc files under a project.
usage: python3 cleanpy.py ~/code"""
import sys, shutil
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
for p in root.rglob("__pycache__"):
    shutil.rmtree(p, ignore_errors=True)
    print(f"removed {p}")
for p in root.rglob("*.pyc"):
    p.unlink(missing_ok=True)
    print(f"removed {p}")