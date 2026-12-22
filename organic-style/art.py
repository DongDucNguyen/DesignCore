"""Organic vector studies: cubic curves, irregular contours and botanical veins."""
import math
import random
from itertools import count
_ids=count()

def rect(x,y,w,h,c,r=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'
def path(d,c,stroke='none',sw=1,opacity=1):return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" opacity="{opacity}"/>'
def ellipse(x,y,rx,ry,c):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>'
def mix(a,b,t):return '#'+''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}' for i in (1,3,5))
def smooth(points):
 out=f'M{points[0][0]:.3f} {points[0][1]:.3f}'
 for i in range(len(points)):
  p0=points[(i-1)%len(points)];p1=points[i];p2=points[(i+1)%len(points)];p3=points[(i+2)%len(points)]
  out+=f'C{p1[0]+(p2[0]-p0[0])/6:.3f} {p1[1]+(p2[1]-p0[1])/6:.3f} {p2[0]-(p3[0]-p1[0])/6:.3f} {p2[1]-(p3[1]-p1[1])/6:.3f} {p2[0]:.3f} {p2[1]:.3f}'
 return out+'Z'
def blob(cx,cy,rx,ry,seed=1,n=9):
 rng=random.Random(seed);return smooth([(cx+rx*(r:=rng.uniform(.78,1.08))*math.cos(i*2*math.pi/n),cy+ry*r*math.sin(i*2*math.pi/n)) for i in range(n)])

NAMES=['willow-leaf','broad-leaf','banana-leaf','monstera','eucalyptus','olive-sprig','fern','palm-frond','ivy','ginkgo','sprout','grass','wheat','branch','berry-sprig','seed-pod',
 'wildflower','daisy','poppy','tulip','lotus','petal','flower-bud','bouquet','pebble','stone-stack','shell','coral','mushroom','butterfly','bird','dragonfly',
 'soft-blob','organic-ring','ribbon','water-drop','ripples','wave','river','rolling-hills','contours','wood-grain','linen-lines','clay-vase','bowl','watering-can','sun-halo','cloud']

def leaf(p,kind='broad',seed=1):
 b,c,ink=p['primary'],p['secondary'],p['ink']
 shapes={
 'broad':'M120 220C95 180 19 137 47 76C61 44 107 49 136 15C154 58 224 85 195 139C177 174 141 178 120 220Z',
 'willow':'M106 223C81 170 61 98 158 17C145 99 191 147 106 223Z',
 'banana':'M108 223C92 180 24 144 39 89C54 42 119 42 143 15C150 42 208 72 205 118C202 160 151 191 108 223Z',
 }
 outline=shapes.get(kind,shapes['broad']);clip=f'leaf-clip-{next(_ids)}'
 s=path(outline,b)
 s+=path('M111 216C133 169 150 87 144 33','none',c,2.2)
 for i in range(11):
  y=66+i*12;mid=145-(i*i*.20);extent=44*math.sin((i+1)*math.pi/13)+13
  s+=path(f'M{mid} {y+13}Q{mid-extent*.48} {y+7} {mid-extent} {y-13}','none',mix(b,c,.65),.8)
  s+=path(f'M{mid+1} {y+12}Q{mid+extent*.5} {y-3} {min(192,mid+extent)} {y-13}','none',mix(b,c,.65),.8)
 return f'<defs><clipPath id="{clip}"><path d="{outline}"/></clipPath></defs><g clip-path="url(#{clip})">'+s+'</g>'+path('M108 235Q112 219 119 201','none',ink,2)

def shape(n,p):
 b,c,a,ink,w=p['primary'],p['secondary'],p['accent'],p['ink'],p['surface']
 if n in ('willow-leaf','broad-leaf','banana-leaf'):return leaf(p,n.split('-')[0])
 if n=='monstera':
  s=path('M120 215C81 197 25 172 35 125C0 99 34 43 72 49C73 14 117 17 124 57C154 5 197 25 191 57C230 64 235 99 209 119C239 157 192 189 120 215Z',b)
  for y in (83,116,148):s+=path(f'M113 {y+23}q-48-25-56-31M132 {y+22}q42-28 57-28','none',c,7)
  return s+path('M121 226Q130 136 123 58','none',ink,2)
 if n in ('eucalyptus','olive-sprig','fern','palm-frond','ivy','wheat','branch','berry-sprig'):
  s=path('M103 228C139 156 100 89 142 15','none',ink,2.4)
  count=10 if n in ('fern','palm-frond') else 6
  for i in range(count):
   yy=38+i*(158/count);xx=130-12*math.sin(i*.6);span=(22+20*math.sin(i*math.pi/count))
   for sign in (-1,1):
    tx=xx+sign*span;ty=yy-19
    if n=='berry-sprig':s+=path(f'M{xx} {yy+15}Q{tx} {yy} {tx} {ty}','none',ink,1)+ellipse(tx,ty,8,10,a)
    elif n=='eucalyptus':s+=ellipse(tx,yy,19,24,c if i%2 else b)+path(f'M{xx} {yy+15}L{tx} {yy}','none',ink,1)
    elif n=='wheat':s+=path(f'M{xx} {yy+12}Q{tx} {yy-18} {tx} {yy-27}Q{xx-2} {yy-17} {xx} {yy+12}Z',a)
    else:s+=path(f'M{xx} {yy+17}Q{tx-sign*4} {yy+7} {tx+sign*15} {ty-4}Q{tx-sign*2} {ty-4} {xx} {yy+17}Z',b if sign<0 else c)
  return s
 if n=='ginkgo':return path('M120 210C85 164 16 149 28 84C37 41 81 36 120 76C166 12 219 59 217 97C217 147 152 165 120 210Z',c)+''.join(path(f'M120 211Q{65+i*18} 140 {42+i*23} {85-25*math.sin(i)}','none',b,1) for i in range(7))+path('M120 210v22','none',ink,2)
 if n=='sprout':return path('M118 225Q137 135 116 79','none',ink,4)+path('M123 137Q24 140 29 54Q114 46 123 137Z',b)+path('M124 112Q138 25 213 39Q212 114 124 112Z',c)
 if n=='grass':return ''.join(path(f'M{109+i*2} 225Q{42+i*25} 160 {26+i*30} {35+(i%3)*25}Q{45+i*28} 163 {115+i*2} 225Z',b if i%2 else c) for i in range(7))
 if n=='seed-pod':return path(blob(120,113,64,90,9),b)+''.join(ellipse(118+10*math.sin(i),52+i*29,14,9,a) for i in range(5))+path('M119 196l-4 32','none',ink,3)
 if n in ('wildflower','daisy','poppy','lotus','petal','flower-bud','bouquet','tulip'):
  if n=='bouquet':return ''.join(f'<g transform="translate({dx} {dy}) scale(.58)">{shape(k,p)}</g>' for dx,dy,k in [(8,70,'wildflower'),(92,60,'poppy'),(52,0,'tulip')])
  s=path('M119 228Q143 162 120 105','none',b,3)+path('M125 191Q64 192 59 153Q101 150 125 191Z',c)
  if n in ('tulip','flower-bud'):return s+path('M122 140C54 136 50 89 57 56L88 79 118 39 145 77 182 55C185 105 174 137 122 140Z',a)+path('M119 46Q143 91 122 137','none',mix(a,ink,.25),1.4)
  count=9 if n=='daisy' else 5 if n=='poppy' else 7
  if n=='petal':return path('M118 218C-19 104 47 5 123 24C213 8 257 112 118 218Z',a)
  for i in range(count):s+=f'<g transform="rotate({i*360/count} 120 100)">'+path(blob(120,62,26 if n!='lotus' else 20,48,i+3,7),a if i%2 else mix(a,w,.35))+'</g>'
  return s+ellipse(120,100,23,21,b)+''.join(ellipse(108+(i%4)*8,91+(i//4)*8,2,2,a) for i in range(12))
 if n=='pebble':return path(blob(120,143,99,65,6),c)+path('M47 142C85 103 159 108 193 141','none',w,2,.55)
 if n=='stone-stack':return ''.join(path(blob(120,yy,rx,ry,seed),col) for yy,rx,ry,seed,col in [(190,98,32,4,b),(153,78,31,2,c),(122,51,28,6,a),(94,31,23,8,c)])
 if n=='shell':
  return path('M118 215C-22 153 19 21 122 26C232 23 257 161 118 215Z',c)+''.join(path(f'M118 212Q{35+i*23} 123 {39+i*24} {75-35*math.sin(i*math.pi/7)}','none',b,1.6) for i in range(8))
 if n=='coral':return path('M116 224Q142 154 117 51M122 159Q67 130 58 67M125 148Q194 121 194 54M67 99 32 69M177 104l42-23M121 92l40-52','none',a,10)
 if n=='mushroom':return path('M105 104Q114 163 91 216Q115 230 148 213Q128 157 139 104Z',c)+path('M20 125C32 12 198-9 221 125Q122 151 20 125Z',a)+''.join(ellipse(x,y,10,7,w) for x,y in [(67,90),(108,51),(159,76),(188,113),(122,116)])
 if n=='butterfly':return path('M120 123C-19-18 11 198 113 151C2 276 252 224 127 152C247 229 252-13 120 123Z',a)+path('M119 112q8 37 1 69M120 121l-15-28m15 28 15-28','none',ink,3)
 if n=='bird':return path('M25 170Q70 145 91 82Q110 38 143 89L194 68 166 105Q215 120 207 156Q165 209 103 177L25 170Z',b)+path('M91 149Q121 97 169 133Q143 179 91 149Z',c)+ellipse(151,109,3,3,ink)
 if n=='dragonfly':return path('M119 86C-42-6 10 181 115 113C-1 204 77 242 120 121C193 244 258 180 124 112C251 158 271-7 125 86Z',c)+path('M120 72v147','none',ink,4)
 if n=='soft-blob':return path(blob(120,120,103,94,12),c)
 if n=='organic-ring':return path(blob(120,120,90,85,5),'none',b,16)
 if n=='ribbon':return path('M39 25C247 46-3 177 204 211','none',a,32)
 if n=='water-drop':return path('M123 19C90 77 34 109 44 164C58 240 191 234 198 161C202 111 149 71 123 19Z',c)+path('M73 145q-15 37 24 51','none',w,5)
 if n=='ripples':return ''.join(f'<ellipse cx="120" cy="128" rx="{r}" ry="{r*.43}" fill="none" stroke="{b}" stroke-width="2"/>' for r in [25,48,72,97])
 if n=='wave':return path('M12 182C79 212 54 25 150 34C200 34 221 103 177 121C187 54 127 90 139 135C153 191 201 182 228 163v65H12Z',b)+path('M25 204Q90 229 130 159','none',c,9)
 if n=='river':return path('M94 15C228 77 10 120 123 164Q164 190 136 229h60Q224 172 160 139C55 83 266 64 135 15Z',c)
 if n=='rolling-hills':return path('M9 208V131Q61 48 125 129Q189 68 231 147v61Z',c)+path('M9 209Q111 94 231 209Z',b)
 if n in ('contours','wood-grain'):
  return ''.join(path(blob(120,120,101-i*12,89-i*9,4 if n=='contours' else 9),'none',b if i%2 else c,1.5) for i in range(7))
 if n=='linen-lines':return ''.join(path(f'M{25+i*19} 19q-8 90 2 202','none',b,1.1,.6) for i in range(11))+''.join(path(f'M19 {28+i*18}q91-7 202 3','none',c,1.3) for i in range(11))
 if n=='clay-vase':return path('M89 22h65Q133 76 170 112C246 214 190 231 117 230C39 230 9 201 69 115Q105 76 89 22Z',a)+path('M101 44Q115 91 88 130Q53 186 82 214','none',mix(a,w,.55),3)+ellipse(122,24,33,7,ink)
 if n=='bowl':return path('M22 102h196Q202 215 121 218Q38 214 22 102Z',a)+ellipse(120,102,98,25,c)+ellipse(120,103,82,18,w)
 if n=='watering-can':return path('M56 93Q22 21 86 38L138 90M178 102Q237 46 219 109L177 141','none',b,10)+path('M40 91h137l25 94Q117 234 54 192Z',c)+path('M53 113 17 96 11 119 58 161Z',b)
 if n=='sun-halo':return path(blob(120,120,91,88,13,14),a)+''.join(path(blob(120,120,97+i*8,94+i*8,13,14),'none',a,1,.4) for i in range(2))
 if n=='cloud':return path('M24 162C-3 115 32 78 76 96C71 18 179 21 183 101C224 78 246 132 215 161Z',w)
 from studio import item
 return item(n,p)
def put(n,p,x,y,size,rot=0):return f'<g transform="translate({x} {y}) rotate({rot} {size/2} {size/2}) scale({size/240})">{shape(n,p)}</g>'
SCENES=[('botanical-study','Botanical Study'),('herbarium','Quiet Herbarium'),('sunset-collage','Sunset Collage'),('ceramic-still-life','Ceramic Still Life'),('river-garden','River Garden'),('coastal-stones','Coastal Stones'),('petal-field','Petal Field'),('woodland-floor','Woodland Floor'),('flowing-water','Flowing Water'),('earth-contours','Earth Contours'),('moon-garden','Moon Garden'),('soft-meadow','Soft Meadow')]
def scene(n,p):
 if n in {name for name,label in NEW_SCENES}:
  from studio import artwork
  return artwork(n,p)
 b,c,a,ink,w=p['primary'],p['secondary'],p['accent'],p['ink'],p['surface'];s=rect(0,0,900,560,p['paper'])
 if n=='herbarium':
  s+=rect(70,32,760,496,w,8)
  s+=put('fern',p,58,84,400,-12)+put('eucalyptus',p,295,25,390,8)+put('willow-leaf',p,547,124,280,20)
  s+=path('M128 475h130m125 0h130m110 0h130','none',c,2)
 elif n=='moon-garden':
  s+=path(blob(450,275,358,234,8),c)+put('sun-halo',p,553,22,140)
  s+=put('banana-leaf',p,179,25,395,-25)+put('wildflower',p,461,206,306,16)+put('fern',p,605,163,305,18)
 elif n=='botanical-study':
  s+=path(blob(466,275,294,228,4),c)
  for name,x,y,size,r in [('banana-leaf',264,-28,510,14),('broad-leaf',115,105,410,-34),('willow-leaf',410,115,390,31)]:s+=put(name,p,x,y,size,r)
  s+=put('berry-sprig',p,660,165,280,28)+put('fern',p,20,215,310,-23)
 elif n=='sunset-collage':
  s+=path(blob(610,173,177,163,7),a)+path(blob(213,412,189,90,4),c)
  # A newly drawn abstract ceramic head silhouette, not a copied photographic portrait.
  s+=path('M385 550V424C291 387 298 307 325 244Q340 196 403 197L489 209Q541 259 516 334L540 365 511 380Q506 439 457 449V550Z',mix(c,w,.45))
  s+=path('M333 275Q366 248 399 268M417 320l-11 47 23 4M390 405q30 9 55-4','none',ink,2)
  s+=path('M328 264Q403 283 516 258L486 209H366Z',ink)
  for name,x,y,size,r in [('banana-leaf',327,-48,339,10),('broad-leaf',160,40,300,-35),('willow-leaf',423,-10,347,35)]:s+=put(name,p,x,y,size,r)
 elif n=='ceramic-still-life':
  s+=path(blob(456,306,370,204,15),c)+ellipse(453,495,337,26,mix(p['paper'],ink,.09))
  s+=put('olive-sprig',p,200,-12,360,-17)+put('clay-vase',p,239,228,286)
  s+=put('bowl',p,501,288,230)+put('pebble',p,70,343,195)
 elif n in ('river-garden','soft-meadow','woodland-floor'):
  s+=put('cloud',p,40,-40,220)+put('sun-halo',p,655,12,110)
  s+=path('M0 360C121 178 273 377 460 253C656 134 771 263 900 211V560H0Z',c)
  s+=path('M0 426C193 318 362 531 605 352Q789 267 900 374V560H0Z',b)
  if n=='river-garden':s+=path('M622 236C341 357 751 368 498 560h181C908 334 417 342 657 236Z',p['water'])
  for name,x,y,size,r in [('fern',-20,205,340,-18),('grass',645,282,287,0),('berry-sprig',75,251,255,15)]:s+=put(name,p,x,y,size,r)
  if n=='woodland-floor':s+=put('mushroom',p,319,283,261)+put('mushroom',p,508,348,178)
  if n=='soft-meadow':s+=put('wildflower',p,280,213,250)+put('daisy',p,460,295,220)+put('butterfly',p,490,95,120)
 elif n=='coastal-stones':
  s+=path('M0 73C251 217 475 0 900 109V560H0Z',p['water'])
  s+=path('M0 382C303 231 570 452 900 250V560H0Z',c)
  s+=put('stone-stack',p,280,120,410)+put('shell',p,635,302,209)+put('coral',p,35,231,270)
 elif n=='petal-field':
  s+=path(blob(450,280,394,238,8),c)
  for name,x,y,size,r in [('poppy',18,135,310,-12),('tulip',243,3,290,10),('wildflower',530,83,360,10),('daisy',350,239,280,-20)]:s+=put(name,p,x,y,size,r)
 elif n=='flowing-water':
  s+=path('M-40 110C150 2 260 297 476 101S776 170 940 8V560H0Z',c)
  s+=path('M-40 234C162 34 306 420 521 235S771 239 940 145V560H0Z',p['water'])
  s+=path('M-40 410C214 189 308 530 540 386S786 336 940 290V560H0Z',b)
  s+=put('ripples',p,621,215,228)+put('water-drop',p,120,75,190)
 elif n=='earth-contours':
  for i,col in enumerate([c,a,p['water'],b]):s+=path(blob(450,290,390-i*70,245-i*44,5),col)
  for i in range(8):s+=path(blob(450,290,365-i*35,225-i*22,5),'none',p['paper'],1.4,.5)
 else:raise ValueError(n)
 # Keep details inside their panel when placed in a template.
 return '<svg width="900" height="560" viewBox="0 0 900 560" overflow="hidden">'+s+'</svg>'

from studio import NEW_NAMES, NEW_SCENES
NAMES+=NEW_NAMES
SCENES+=NEW_SCENES
