"""Local-only HTTP server; Python standard library, no dependencies."""
import argparse
import json
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import webbrowser

ROOT = Path(__file__).resolve().parent
DEFAULT = ROOT.parent / '.work' / 'default-layout.json'
FACTORY = ROOT / 'factory-layout.json'

class Handler(BaseHTTPRequestHandler):
    def respond(self, data, mime='application/json', status=200):
        self.send_response(status)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        paths = {'/': ('index.html','text/html; charset=utf-8'), '/catalog.json': ('catalog.json','application/json'), '/factory': ('factory-layout.json','application/json')}
        if self.path == '/default':
            self.respond((DEFAULT if DEFAULT.exists() else FACTORY).read_bytes())
        elif self.path in paths:
            name,mime=paths[self.path]; self.respond((ROOT/name).read_bytes(),mime)
        else: self.respond(b'Not found','text/plain',404)
    def do_POST(self):
        if self.path != '/default':
            self.respond(b'Not found','text/plain',404); return
        try:
            size=int(self.headers.get('Content-Length',0))
            if not 0 < size <= 2_000_000: raise ValueError('Invalid size')
            layout=json.loads(self.rfile.read(size))
            if not isinstance(layout,dict) or not isinstance(layout.get('items'),list): raise ValueError('Invalid layout')
            DEFAULT.parent.mkdir(parents=True, exist_ok=True); tmp=DEFAULT.with_suffix('.tmp'); tmp.write_text(json.dumps(layout,ensure_ascii=False,indent=2),encoding='utf-8'); tmp.replace(DEFAULT)
            self.respond(b'{"ok":true}')
        except (ValueError,TypeError,OSError) as exc:
            self.respond(json.dumps({'error':str(exc)}).encode(),status=400)

def main():
    p=argparse.ArgumentParser(); p.add_argument('--port',type=int,default=8765); p.add_argument('--no-browser',action='store_true'); a=p.parse_args()
    try:
        server = ThreadingHTTPServer(('127.0.0.1',a.port),Handler)
    except OSError as exc:
        if a.port != 8765: raise
        print(f'Default port unavailable ({exc}); using a free port.', flush=True)
        server = ThreadingHTTPServer(('127.0.0.1',0),Handler)
    with server:
        url=f'http://127.0.0.1:{server.server_port}/'
        print(f'Hallenplaner 6.7.1\nProject: {ROOT.parent}\nLayout: {DEFAULT if DEFAULT.exists() else FACTORY}\n{url}',flush=True)
        if not a.no_browser: webbrowser.open(url)
        try: server.serve_forever()
        except KeyboardInterrupt: pass

if __name__=='__main__': main()
