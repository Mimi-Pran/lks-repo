import os
import webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = os.getenv("HOST", "127.0.0.1")  # di Docker diisi 0.0.0.0
PORT = 8000
FOLDER = Path(__file__).resolve().parent  # folder tempat server.py berada

handler = partial(SimpleHTTPRequestHandler, directory=str(FOLDER))

with ThreadingHTTPServer((HOST, PORT), handler) as server:
    url = f"http://127.0.0.1:{PORT}/index.html"
    print(f"Server berjalan di {url}")
    print("Tekan Ctrl+C untuk berhenti.")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer dihentikan.")