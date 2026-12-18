
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, demo_data
from .web import PAGE
PORT=15140
class H(BaseHTTPRequestHandler):
    def _send(self,code,body,ctype="application/json"):
        b=body.encode() if isinstance(body,str) else body
        self.send_response(code);self.send_header("Content-Type",ctype);self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
    def do_GET(self):
        if self.path=="/": self._send(200,PAGE,"text/html; charset=utf-8")
        elif self.path=="/api/health": self._send(200,json.dumps({"ok":True,"agente":"ara1514","porta":PORT}))
        elif self.path=="/api/demo": self._send(200,json.dumps(analyze(demo_data()),ensure_ascii=False))
        else: self._send(404,json.dumps({"error":"not found"}))
    def do_POST(self):
        if self.path!="/api/audit": return self._send(404,json.dumps({"error":"not found"}))
        try:
            n=int(self.headers.get("Content-Length") or 0); data=json.loads(self.rfile.read(n) or b"{}")
            self._send(200,json.dumps(analyze(data),ensure_ascii=False))
        except Exception as e: self._send(400,json.dumps({"error":str(e)}))
    def log_message(self,*args): pass
def serve(port=PORT):
    print(f"ARA 1514 at http://127.0.0.1:{port} (local only)")
    ThreadingHTTPServer(("127.0.0.1",port),H).serve_forever()
