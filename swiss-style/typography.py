"""Portable Vietnamese typography: embedded editable text plus outlined delivery SVG.

All strings are normalized to NFC before cmap lookup. Font paths are drawn from
the bundled, licensed fonts, never substituted with OS fonts. This Latin/Vietnamese
renderer uses explicit glyph advances (no automatic ligatures or synthetic weights).
"""
from pathlib import Path
from functools import lru_cache
import base64, html, json, unicodedata
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

ROOT=Path(__file__).resolve().parent
EDITABLE=False
audit={}
FILES={
 'Sans400':'FretWiseSans-Regular.ttf',
 'Sans600':'FretWiseSans-SemiBold.ttf',
 'Sans700':'FretWiseSans-Bold.ttf',
 'Sans800':'FretWiseSans-ExtraBold.ttf',
 'Editorial500':'FretWiseEditorial-Medium.ttf',
 'EditorialItalic500':'FretWiseEditorial-MediumItalic.ttf',
}
@lru_cache(None)
def font(key):return TTFont(ROOT/'fonts'/FILES[key])
@lru_cache(None)
def glyph(key,name):
 f=font(key); gs=f.getGlyphSet(); pen=SVGPathPen(gs); gs[name].draw(pen)
 return pen.getCommands()
def css(embed=False):
 result=''
 for key,file in FILES.items():
  url='data:font/ttf;base64,'+base64.b64encode((ROOT/'fonts'/file).read_bytes()).decode() if embed else 'fonts/'+file
  result+=f'@font-face{{font-family:{key};src:url("{url}") format("truetype");font-weight:400;font-style:normal;font-display:block;}}'
 return result
@lru_cache(None)
def defs():return '<defs><style>'+css(True)+'</style></defs>'
def text(x,y,s,size=32,fill='var(--ink)',weight=700,anchor='start',family='Arial, sans-serif',max_width=None):
 s=unicodedata.normalize('NFC',s)
 # Handwritten Vietnamese was too narrow at thumbnail size; use real regular sans.
 if 'Italic' in family:key='EditorialItalic500'
 elif 'Georgia' in family or 'Editorial' in family:key='Editorial500'
 elif 'Hand' in family:key='Sans400'
 else:key='Sans'+str(800 if weight>=800 else 700 if weight>=700 else 600 if weight>=600 else 400)
 f=font(key); cmap=f.getBestCmap(); gs=[]
 for c in s:
  if ord(c) not in cmap:raise ValueError(f'Missing glyph U+{ord(c):04X} {c!r} in {key}: {s!r}')
  gs.append(cmap[ord(c)])
 audit.setdefault(key,set()).update(s)
 units=f['head'].unitsPerEm; advance=sum(f['hmtx'][g][0] for g in gs)
 limit=max_width if max_width is not None else (980-x if anchor=='start' else 880)
 if advance and advance*size/units>limit:size=limit*units/advance
 width=advance*size/units
 x0=x-(width/2 if anchor=='middle' else width if anchor=='end' else 0)
 if EDITABLE:
  return f'<text x="{x}" y="{y}" font-family="{key}" font-weight="400" font-size="{size:.4f}" text-anchor="{anchor}" fill="{fill}" style="font-kerning:none;font-variant-ligatures:none">{html.escape(s)}</text>'
 out=f'<g data-text="{html.escape(s,quote=True)}" data-font="{key}" data-size="{size:.3f}" role="img" aria-label="{html.escape(s,quote=True)}" fill="{fill}" transform="translate({x0:.4f} {y}) scale({size/units:.7f} {-size/units:.7f})">'
 offset=0
 for g in gs:
  path=glyph(key,g)
  if path:out+=f'<path d="{path}" transform="translate({offset} 0)"/>'
  offset+=f['hmtx'][g][0]
 return out+'</g>'
def save_audit():
 (ROOT/'font-audit.json').write_text(json.dumps({
  'normalization':'NFC','output':'outlined SVG; editable copies embed fonts',
  'missingGlyphs':[], 'fonts':{k:{'file':FILES[k],'charactersChecked':len(v)} for k,v in audit.items()},
 },ensure_ascii=False,indent=2),encoding='utf-8')
