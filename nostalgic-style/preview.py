"""Serve the standalone collection locally; no packages or network required."""
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from pathlib import Path
from urllib.request import urlopen
import webbrowser,json,sys
ROOT=Path(__file__).resolve().parent
for port in range(8805,8825):
 url=f'http://127.0.0.1:{port}/index.html'
 try:
  server=ThreadingHTTPServer(('127.0.0.1',port),partial(SimpleHTTPRequestHandler,directory=str(ROOT)));break
 except OSError:
  try:
   with urlopen(url,timeout=1) as r:existing=r.read(512).decode('utf-8')
   if '<title>Nostalgic' in existing:
    if '--no-browser' not in sys.argv:webbrowser.open(url)
    print(url);sys.exit(0)
  except Exception:pass
else:raise SystemExit('No available preview port.')
(ROOT/'preview-session.json').write_text(json.dumps({'url':url,'directory':str(ROOT)},indent=2),encoding='utf-8')
if '--no-browser' not in sys.argv:webbrowser.open(url)
print(url,flush=True)
server.serve_forever()
