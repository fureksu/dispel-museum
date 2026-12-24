#!/usr/bin/env python3
"""Local preview server with caching disabled.

Usage: serve.py [PORT] [HOST]   (defaults: 8768 127.0.0.1; use your Wi-Fi IP as HOST to open the site on a phone)
"""
import http.server,os,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control','no-store, max-age=0');super().end_headers()
http.server.ThreadingHTTPServer((sys.argv[2] if len(sys.argv)>2 else '127.0.0.1',int(sys.argv[1]) if len(sys.argv)>1 else 8768),H).serve_forever()
