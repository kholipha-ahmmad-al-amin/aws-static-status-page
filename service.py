from http.server import BaseHTTPRequestHandler, HTTPServer
import json
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        payload = {"project": 'aws-static-status-page', "status": "healthy", "workflow": 'Update service statuses and publish a static status page artifact.'}
        data = json.dumps(payload).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(data)
HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
