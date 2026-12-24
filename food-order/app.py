import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

MENU = {"pizza": 200, "burger": 120}   # prices stay on the server

def total(item, qty):
    if item not in MENU:               # allow only known items
        raise ValueError("unknown item")
    if not 1 <= qty <= 20:             # block negative or huge orders
        raise ValueError("bad quantity")
    return MENU[item] * qty

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):                  # runs on each browser request
        query = parse_qs(urlparse(self.path).query)
        try:
            amount = total(query["item"][0], int(query["qty"][0]))
            self.reply(200, {"total": amount})
        except (KeyError, ValueError): # don't expose internal errors
            self.reply(400, {"error": "invalid order"})

    def reply(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

if __name__ == "__main__":             # 127.0.0.1 = only your computer
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
