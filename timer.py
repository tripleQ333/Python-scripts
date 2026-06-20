#!/usr/bin/env python3
"""Simple countdown timer that beeps when done.
usage: python3 timer.py 25m  (supports s, m, h)"""
import sys, time

arg = sys.argv[1]
unit = {"s": 1, "m": 60, "h": 3600}[arg[-1]]
total = int(arg[:-1]) * unit

for left in range(total, 0, -1):
    print(f"\r{left//60:02d}:{left%60:02d} remaining", end="", flush=True)
    time.sleep(1)
print("\a\ndone")          # \a rings the terminal bell