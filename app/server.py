import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from app.cities import add_city, get_city, list_cities, serialize


HOME_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>DevOps Playground</title>
  <style>
    body {
      margin: 0;
      font-family: Arial, sans-serif;
      background: #0f172a;
      color: #e2e8f0;
    }
    main {
      max-width: 760px;
      margin: 48px auto;
      padding: 24px;
    }
    .card {
      background: #111827;
      border: 1px solid #334155;
      border-radius: 16px;
      padding: 24px;
    }
    h1 {
      margin-top: 0;
      font-size: 2rem;
    }
    a {
      color: #38bdf8;
    }
    code {
      background: #1e293b;
      padding: 2px 6px;
      border-radius: 6px;
    }
    ul {
      line-height: 1.8;
    }
  </style>
</head>
<body>
  <main>
    <div class="card">
      <h1>DevOps Playground</h1>
      <p>This service is running locally and ready for hands-on DevOps practice.</p>
      <ul>
        <li>Health check: <a href="/healthz">/healthz</a></li>
        <li>Readiness check: <a href="/readyz">/readyz</a></li>
        <li>City API: <a href="/api/cities">/api/cities</a></li>
        <li>Local SonarQube: <a href="http://localhost:9000">http://localhost:9000</a></li>
      </ul>
      <p>Try a smoke test with <code>curl http://localhost:8000/api/cities</code>.</p>
    </div>
  </main>
</body>
</html>
"""


class CityHandler(BaseHTTPRequestHandler):
    server_version = "DevOpsPlayground/1.0"

    def _send_json(self, status: int, payload: object) -> None:
        body = serialize(payload)
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, status: int, html: str) -> None:
        body = html.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length == 0:
            return {}
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def log_message(self, fmt: str, *args) -> None:
        return

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/":
            self._send_html(HTTPStatus.OK, HOME_PAGE)
            return

        if path == "/healthz":
            self._send_json(HTTPStatus.OK, {"status": "ok"})
            return

        if path == "/readyz":
            self._send_json(HTTPStatus.OK, {"status": "ready"})
            return

        if path == "/api/cities":
            self._send_json(HTTPStatus.OK, {"items": list_cities()})
            return

        if path.startswith("/api/cities/"):
            slug = path.rsplit("/", 1)[-1]
            city = get_city(slug)
            if city is None:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "city not found"})
                return
            self._send_json(HTTPStatus.OK, city)
            return

        self._send_json(HTTPStatus.NOT_FOUND, {"error": "route not found"})

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/api/cities":
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "route not found"})
            return

        try:
            payload = self._read_json()
            city = add_city(payload)
        except json.JSONDecodeError:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": "invalid json"})
            return
        except ValueError as exc:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
            return

        self._send_json(HTTPStatus.CREATED, city)


def run() -> None:
    server = ThreadingHTTPServer(("0.0.0.0", 8000), CityHandler)
    print("city service listening on http://0.0.0.0:8000")
    server.serve_forever()


if __name__ == "__main__":
    run()
