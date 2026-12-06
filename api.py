import os, json
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("APP_PORT", "8000"))
ENV = os.environ.get("APP_ENV", "dev")
STUDENT = "Abdulatipov"

class Api(BaseHTTPRequestHandler):
    def do_GET(self):
        code = 200
        if self.path == "/health":
            data = {"status": "ok", "env": ENV, "student": STUDENT}
        elif self.path == "/errors":
            lines = open("logs/app.log", encoding="utf-8").readlines()
            data = {"errors": len([s for s in lines if "ERROR" in s])}
        elif self.path == "/appointments":
            data = [{"id": 1, "doctor": "Терапевт", "time": "10:00"}]
        else:
            code = 404
            data = {"error": "not found"}
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode())

print("API started on port", PORT, flush=True)
HTTPServer(("0.0.0.0", PORT), Api).serve_forever()
