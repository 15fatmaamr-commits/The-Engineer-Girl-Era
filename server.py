#!/usr/bin/env python3
"""The Engineer Girl Era - tiny local server. Python 3 standard library only."""
import http.server, json, os, shutil, threading, webbrowser

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data", "state.json")

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=os.path.join(ROOT, "public"), **k)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        if self.path.split("?")[0] == "/api/state":
            body = open(DATA, "rb").read() if os.path.exists(DATA) else b"{}"
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().do_GET()

    def do_PUT(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        try:
            json.loads(body)
        except ValueError:
            self.send_response(400); self.end_headers(); return
        os.makedirs(os.path.dirname(DATA), exist_ok=True)
        if os.path.exists(DATA):
            shutil.copy(DATA, DATA + ".bak")  # always keep the previous save
        tmp = DATA + ".tmp"
        with open(tmp, "wb") as f:
            f.write(body)
        os.replace(tmp, DATA)
        self.send_response(204); self.end_headers()

    def log_message(self, *a):
        pass

def main():
    srv = None
    for port in range(5173, 5200):
        try:
            srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)
            break
        except OSError:
            continue
    if not srv:
        raise SystemExit("No free port found.")
    url = f"http://localhost:{port}"
    print(f"\n  🌸 The Engineer Girl Era is live at {url}\n  (press Ctrl+C to close it — your data is saved in data/state.json)\n")
    threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n  Bye for now, queen 💕")

if __name__ == "__main__":
    main()
