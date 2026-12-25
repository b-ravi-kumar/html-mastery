#!/usr/bin/env python3
import http.server, socketserver, webbrowser, os
PORT = 8081
os.chdir(os.path.dirname(os.path.abspath(__file__)))
with socketserver.TCPServer(("127.0.0.1", PORT), http.server.SimpleHTTPRequestHandler) as httpd:
    url = f"http://localhost:{PORT}/index.html"
    print(f"HTML Mastery running offline at {url} — Press Ctrl+C to stop.")
    webbrowser.open(url)
    try: httpd.serve_forever()
    except KeyboardInterrupt: print("\nStopped.")
