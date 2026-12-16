"""Petit serveur qui affiche l'interface de chat et la relie a Ollama."""
import http.server
import json
import urllib.error
import urllib.request
from pathlib import Path

OLLAMA_URL = "http://localhost:11434"
CHAT_PAGE = Path(__file__).parent / "chat.html"


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(CHAT_PAGE.read_bytes())
            return
        if self.path == "/api/tags":
            self._proxy("GET", "/api/tags", None)
            return
        self.send_error(404)

    def do_POST(self):
        if self.path != "/api/chat":
            self.send_error(404)
            return
        length = int(self.headers.get("Content-Length", 0))
        self._proxy("POST", "/api/chat", self.rfile.read(length))

    def _proxy(self, method, path, body):
        request = urllib.request.Request(
            f"{OLLAMA_URL}{path}",
            data=body,
            headers={"Content-Type": "application/json"},
            method=method,
        )
        try:
            upstream = urllib.request.urlopen(request, timeout=600)
        except urllib.error.URLError as exc:
            payload = json.dumps(
                {"error": f"Ollama injoignable ({exc}). Lancez : ollama serve"}
            ).encode("utf-8")
            self.send_response(502)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(payload)
            return
        self.send_response(upstream.status)
        self.send_header(
            "Content-Type",
            upstream.headers.get("Content-Type", "application/x-ndjson"),
        )
        self.end_headers()
        try:
            while True:
                chunk = upstream.read(4096)
                if not chunk:
                    break
                self.wfile.write(chunk)
        finally:
            upstream.close()


if __name__ == "__main__":
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("Interface de chat : http://localhost:8000  (Ctrl+C pour arrêter)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServeur arrêté.")
