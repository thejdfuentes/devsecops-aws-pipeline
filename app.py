from http.server import BaseHTTPRequestHandler, HTTPServer

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"DevSecOps Pipeline App Running")

HTTPServer(('0.0.0.0', 8000), handler).serve_forever()
#