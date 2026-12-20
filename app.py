"""Local-only API with fictional support tickets; no external services or secrets."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit

TICKETS = (
    {"id": "demo-001", "subject": "Example onboarding question", "status": "open"},
    {"id": "demo-002", "subject": "Example export request", "status": "resolved"},
)


def route(path):
    path = urlsplit(path).path
    if path == "/health":
        return 200, {"status": "ok", "environment": "synthetic-demo"}
    if path == "/tickets":
        return 200, {"tickets": list(TICKETS), "synthetic": True}
    return 404, {"error": "not_found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, payload = route(self.path)
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_args):
        # Do not log arbitrary request paths or query parameters.
        pass


if __name__ == "__main__":
    print("Synthetic demo listening on http://127.0.0.1:8765; Ctrl+C to stop.")
    try:
        HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
    except KeyboardInterrupt:
        pass
