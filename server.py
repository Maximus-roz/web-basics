from http.server import HTTPServer, BaseHTTPRequestHandler

HOST = "127.0.0.1"
PORT = 8000
HTML_FILE = "contacts.html"

class ContactsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            with open(HTML_FILE, "r", encoding="utf-8") as f:
                html = f.read()
        except FileNotFoundError:
            self.send_response(500)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"contacts.html not found")
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), ContactsHandler)
    print(f"Сервер запущен: http://{HOST}:{PORT}")
    server.serve_forever()