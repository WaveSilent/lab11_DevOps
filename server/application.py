"""Simple HTTP server for DevOps laboratory."""

import http.server
import socketserver

PORT = 8000


class TestMe:
    """Class for demonstrating unit tests."""

    def take_five(self):
        """Return the number five."""
        return 5

    def port(self):
        """Return the server port."""
        return PORT


if __name__ == '__main__':
    Handler = http.server.SimpleHTTPRequestHandler

    with socketserver.TCPServer(("", PORT), Handler) as http:
        print("serving at port", PORT)
        http.serve_forever()
