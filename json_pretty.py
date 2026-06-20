#!/usr/bin/env python3
"""Pretty-print or minify a JSON file in place.
usage: python3 json_pretty.py data.json [--min]"""
import sys, json
from pathlib import Path

path = Path(sys.argv[1])
data = json.loads(path.read_text())
minify = "--min" in sys.argv

if minify:
    path.write_text(json.dumps(data, separators=(",", ":")))
else:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False))
print(f"{'minified' if minify else 'formatted'} {path}")