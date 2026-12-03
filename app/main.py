import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from prometheus_client import Counter, start_http_server

REQUESTS = Counter("demo_requests_total", "HTTP requests served")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/healthz":
            REQUESTS.inc()
        body = f"Hello from {os.getenv('APP_ENV', 'local')}\n".encode()
        self.send_response(200)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


start_http_server(9100)
ThreadingHTTPServer(("", 8080), Handler).serve_forever()
