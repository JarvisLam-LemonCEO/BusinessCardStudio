#!/usr/bin/env python3
"""Local CardStudio publishing server; no dependencies. Not a production server."""
import argparse, functools, ipaddress, json, os, re, socket, tempfile
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
ROOT = Path(__file__).resolve().parent
CARDS = ROOT / 'cards'
MAX_BYTES = 32 * 1024 * 1024

def lan_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(('192.0.2.1', 9))
            return s.getsockname()[0]
    except OSError:
        return None

class Handler(SimpleHTTPRequestHandler):
    def list_directory(self, path):
        self.send_error(403, 'Directory listing disabled')
    def allowed_read(self):
        if ipaddress.ip_address(self.client_address[0]).is_loopback: return True
        return bool(re.fullmatch(r'/cards/card-[a-z0-9]{8,64}\.html', urlsplit(self.path).path))
    def do_HEAD(self):
        if not self.allowed_read(): self.send_error(403, 'Only published cards are accessible over LAN'); return
        super().do_HEAD()
    def do_GET(self):
        if not self.allowed_read(): self.send_error(403, 'Only published cards are accessible over LAN'); return
        if urlsplit(self.path).path == '/api/status':
            host, port = self.server.server_address[:2]
            ip = lan_ip() if host == '0.0.0.0' else None
            payload = json.dumps({'cardstudio': True, 'lanBase': f'http://{ip}:{port}/cards/' if ip else None}).encode()
            self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Cache-Control','no-store'); self.send_header('Content-Length',str(len(payload))); self.end_headers(); self.wfile.write(payload)
            return
        super().do_GET()
    def end_headers(self):
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Referrer-Policy','no-referrer')
        if self.path.startswith('/cards/'):
            self.send_header('Cache-Control','no-cache')
        super().end_headers()
    def do_POST(self):
        # Only the editor on the server computer may write. Reject cross-origin requests.
        origin = self.headers.get('Origin','')
        host = self.headers.get('Host','')
        if not ipaddress.ip_address(self.client_address[0]).is_loopback or origin != 'http://'+host or urlsplit('http://'+host).hostname not in ('localhost','127.0.0.1','::1'):
            self.send_error(403,'Publish from localhost only'); return
        match = re.fullmatch(r'/api/publish/(card-[a-z0-9]{8,64}\.html)',self.path)
        if not match:
            self.send_error(404); return
        try: length = int(self.headers.get('Content-Length','0'))
        except ValueError: length = 0
        if not 0 < length <= MAX_BYTES:
            self.send_error(413,'Card exceeds 32 MB'); return
        if self.headers.get_content_type() != 'text/html':
            self.send_error(415); return
        data = self.rfile.read(length)
        if not data.startswith(b'<!doctype html>') or len(data)!=length:
            self.send_error(400); return
        CARDS.mkdir(exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=CARDS, delete=False) as f:
            f.write(data); temp=f.name
        os.replace(temp,CARDS/match.group(1))
        self.send_response(201); self.send_header('Content-Length','0'); self.end_headers()

if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--lan', action='store_true',help='Allow other devices on your trusted local network to view cards'); p.add_argument('--port',type=int,default=8000); args=p.parse_args()
    host='0.0.0.0' if args.lan else '127.0.0.1'
    with ThreadingHTTPServer((host,args.port),functools.partial(Handler,directory=str(ROOT))) as server:
        print(f'Editor: http://localhost:{args.port}',flush=True)
        if args.lan: print(f'Wi-Fi cards folder: http://{lan_ip() or "YOUR-LAN-IP"}:{args.port}/cards/',flush=True)
        print('Press Ctrl+C to stop. Only localhost may publish.',flush=True)
        try: server.serve_forever()
        except KeyboardInterrupt: pass
