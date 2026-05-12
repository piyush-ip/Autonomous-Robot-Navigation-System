import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from index import DEFAULT_OBSTACLE_PROBABILITY, build_probability_results, build_results


HOST = "127.0.0.1"
DEFAULT_PORT = 8000
MAX_PORT = 8010


class ReusableThreadingHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = True


class RequestHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send_json(204, {})

    def do_GET(self):
        if self.path == "/api/results":
            self._send_json(200, build_results())
            return

        parsed_url = urlparse(self.path)
        if parsed_url.path == "/api/simulate":
            query = parse_qs(parsed_url.query)
            obstacle_probability = float(
                query.get("obstacle_probability", [DEFAULT_OBSTACLE_PROBABILITY])[0]
            )
            self._send_json(200, build_probability_results(obstacle_probability))
            return

        if self.path == "/api/health":
            self._send_json(200, {"status": "ok"})
            return

        self._send_json(404, {"error": "Not found"})

    def log_message(self, format, *args):
        return


def create_server():
    configured_port = os.environ.get("NAV_SERVER_PORT")
    if configured_port:
        port = int(configured_port)
        return ReusableThreadingHTTPServer((HOST, port), RequestHandler), port

    for port in range(DEFAULT_PORT, MAX_PORT + 1):
        try:
            return ReusableThreadingHTTPServer((HOST, port), RequestHandler), port
        except OSError:
            continue

    raise OSError(
        f"No free port found in range {DEFAULT_PORT}-{MAX_PORT}. "
        "Set NAV_SERVER_PORT to use a different port."
    )


def main():
    server, port = create_server()
    print(f"Backend running at http://{HOST}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
