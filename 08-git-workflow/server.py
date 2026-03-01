"""A simple HTTP server module for git workflow practice.
Make changes to this file to practice git staging, hunks, and blame."""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json


class APIHandler(BaseHTTPRequestHandler):
    """Handle API requests."""

    routes = {}

    def do_GET(self):
        if self.path in self.routes:
            handler = self.routes[self.path]
            response = handler()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Not found"}).encode())

    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)
        data = json.loads(body) if body else {}

        self.send_response(201)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"received": data}).encode())


def health_check():
    return {"status": "healthy", "version": "1.0.0"}


def list_users():
    return {
        "users": [
            {"id": 1, "name": "Alice", "role": "admin"},
            {"id": 2, "name": "Bob", "role": "editor"},
            {"id": 3, "name": "Charlie", "role": "viewer"},
        ]
    }


def get_config():
    return {
        "debug": False,
        "log_level": "INFO",
        "max_connections": 100,
        "timeout": 30,
    }


APIHandler.routes = {
    "/health": health_check,
    "/users": list_users,
    "/config": get_config,
}


def run_server(port=8080):
    server = HTTPServer(("localhost", port), APIHandler)
    print(f"Server running on http://localhost:{port}")
    server.serve_forever()


if __name__ == "__main__":
    run_server()
