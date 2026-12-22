"""Open the gallery in a browser and serve only this directory on localhost."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from functools import partial
import json, sys, webbrowser
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
for port in range(8765, 8785):
    url = f'http://127.0.0.1:{port}/index.html'
    try:
        server = ThreadingHTTPServer(('127.0.0.1', port), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
        break
    except OSError:
        try:
            with urlopen(url, timeout=1) as response:
                existing = response.read(512).decode('utf-8', errors='replace')
            if '<title>Geometric — Shape Studies</title>' in existing:
                if '--no-browser' not in sys.argv:
                    webbrowser.open(url)
                print(url)
                sys.exit(0)
        except Exception:
            pass
else:
    raise SystemExit('No available preview port in 8765–8784.')
(ROOT / 'preview-session.json').write_text(json.dumps({'url': url, 'host': '127.0.0.1', 'directory': str(ROOT)}, indent=2), encoding='utf-8')
if '--no-browser' not in sys.argv:
    webbrowser.open(url)
print(url, flush=True)
try:
    server.serve_forever()
except KeyboardInterrupt:
    pass
finally:
    server.server_close()
