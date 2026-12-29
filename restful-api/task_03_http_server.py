#!/usr/bin/python3
"""A simple API built with http.server."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class SimpleAPIHandler(BaseHTTPRequestHandler):
    """Handle GET requests for the simple API."""

    def do_GET(self):
        """Send a response that depends on the requested path."""
        status = 200
        content_type = "text/plain"

        if self.path == "/":
            body = "Hello, this is a simple API!"
        elif self.path == "/data":
            content_type = "application/json"
            body = json.dumps({"name": "John", "age": 30, "city": "New York"})
        elif self.path == "/info":
            content_type = "application/json"
            body = json.dumps({
                "version": "1.0",
                "description": "A simple API built with http.server"
            })
        elif self.path == "/status":
            body = "OK"
        else:
            status = 404
            body = "Endpoint not found"

        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.end_headers()
        self.wfile.write(body.encode("utf-8"))


if __name__ == "__main__":
    server = HTTPServer(("", 8000), SimpleAPIHandler)
    print("Serving on port 8000...")
    server.serve_forever()
