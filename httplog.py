#!/usr/bin/env python3
"""Tiny HTTP server that logs every request it receives.
usage: python3 httplog.py 8080"""
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        print(f"{self.client_address[0]}  GET {self.path}")
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok\n")

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
print(f"logging requests on :{port}")
HTTPServer(("", port), Handler).serve_forever()