#!/usr/bin/env python3
"""Print the local IP and port so you can reach a dev server from your phone.
usage: python3 serve_qr.py 8000"""
import sys, socket

port = sys.argv[1] if len(sys.argv) > 1 else "8000"
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect(("8.8.8.8", 80))           # does not send data, just finds the route
ip = s.getsockname()[0]
s.close()
print(f"reachable at: http://{ip}:{port}")