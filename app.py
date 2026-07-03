from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import datetime
import time

class TimeAPIHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ('/', '/api/time'):
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')  # Enable CORS for all clients
            self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'X-Requested-With, Content-Type')
            self.end_headers()
            
            now_local = datetime.datetime.now()
            now_utc = datetime.datetime.now(datetime.timezone.utc)
            response = {
                "timestamp": time.time(),
                "local_time": now_local.isoformat(),
                "utc_time": now_utc.isoformat(),
                "timezone": str(now_local.astimezone().tzinfo),
                "status": "success"
            }
            self.wfile.write(json.dumps(response).encode('utf-8'))
        else:
            self.send_response(404)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(b'{"detail": "Not Found"}')

    def do_OPTIONS(self):
        # Handle CORS preflight requests
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'X-Requested-With, Content-Type')
        self.end_headers()

def run(port=8000):
    server_address = ('0.0.0.0', port)
    httpd = HTTPServer(server_address, TimeAPIHandler)
    print(f"Time API server is running on http://localhost:{port}...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        httpd.server_close()

if __name__ == '__main__':
    run()
