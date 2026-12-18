import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, demo_worlds
from .web import PAGE


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1454", "porta": 14540})
        elif self.path == "/api/demo":
            self._json(200, analyze(demo_worlds()))
        elif self.path in ("/", "/index.html"):
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body)
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/atlas":
            self._json(404, {"error": "not found"}); return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, analyze(data["worlds"], data.get("region"),
                                    data.get("min_diameter_km", 0),
                                    data.get("sort", "diameter")))
        except Exception as e:
            self._json(400, {"error": str(e)})

    def log_message(self, *a):
        pass


def serve():
    print("ARA 1454 Dwarf Planets Atlas at http://127.0.0.1:14540")
    HTTPServer(("127.0.0.1", 14540), Handler).serve_forever()
