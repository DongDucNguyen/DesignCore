"""Organic art direction v2: botanical assemblies, material details and poster layouts."""
import math,random
from itertools import count
from art import put,shape,path,rect,ellipse,blob,mix
import typography as ty

_id=count()
NEW_NAMES=['fan-palm','split-leaf','fern-rosette','olive-wreath','floral-wreath','reed-bundle','citrus-branch','acorn-branch',
 'hydrangea','anemone','dandelion','pampas','succulent','cactus','moth','dragonfly-study',
 'amphora','woven-basket','ceramic-jug','linen-swatch','wood-slice','shell-spiral','torn-paper','pressed-frame']
NEW_SCENES=[('botanical-canopy','Botanical Canopy'),('artisan-table','Artisan Table'),('tidal-sanctuary','Tidal Sanctuary'),('garden-wreath','Garden Wreath'),('terra-atlas','Terra Atlas'),('living-portrait','Living Portrait')]

def grain(w,h,p,seed=15,n=180):
 r=random.Random(seed)
 return '<g opacity=".10">'+''.join(ellipse(round(r.uniform(0,w),1),round(r.uniform(0,h),1),r.choice([.45,.7,1]),r.choice([.5,.8,1.5]),p['ink']) for _ in range(n))+'</g>'
def shade(body,outline,light,dark):
 ident=f'studio-grad-{next(_id)}'
 return f'<defs><linearGradient id="{ident}" x1="0" y1="0" x2="1" y2=".5"><stop stop-color="{light}"/><stop offset="1" stop-color="{dark}"/></linearGradient></defs>'+path(outline,f'url(#{ident})')+body
def dots(cx,cy,r,n,p):
 return ''.join(ellipse(cx+r*math.cos(i*2.4)*math.sqrt((i+1)/n),cy+r*math.sin(i*2.4)*math.sqrt((i+1)/n),1.5,1.5,p['accent']) for i in range(n))
def item(n,p):
 b,c,a,k,w=p['primary'],p['secondary'],p['accent'],p['ink'],p['surface']
 if n=='fan-palm':
  s=path('M118 228Q120 157 120 98','none',k,2)
  for i in range(15):
   ang=(-155+i*9.5)*math.pi/180;xx=120+106*math.cos(ang);yy=174+146*math.sin(ang)
   s+=path(f'M120 177Q{xx-12} {yy+20} {xx} {yy}Q{xx+8} {yy+23} 120 177Z',b if i%2 else c)
   s+=path(f'M120 177L{xx} {yy}','none',mix(b,k,.22),.7)
  return s
 if n=='split-leaf':return put('monstera',p,4,0,232)+path('M118 210Q158 179 198 166','none',k,1.2)
 if n=='fern-rosette':return ''.join(f'<g transform="rotate({i*45} 120 120)">{put("fern",p,84,4,130)}</g>' for i in range(8))
 if n in ('olive-wreath','floral-wreath'):
  s=path('M63 217C-33 90 61-8 147 26C253 60 259 180 170 220','none',k,1.6)
  for i in range(9):
   t=(205+i*33)*math.pi/180;x=120+81*math.cos(t);y=120+83*math.sin(t)
   s+=put('olive-sprig' if n=='olive-wreath' else 'wildflower',p,x-36,y-36,72,i*33+40)
  return s
 if n in ('reed-bundle','pampas'):
  s=''
  for i in range(7):
   x=45+i*24;top=30+(i%3)*14
   s+=path(f'M115 230Q{x} 153 {x} {top}','none',k,1.5)
   for j in range(14):
    y=top+j*6;s+=path(f'M{x} {y+14}Q{x-20} {y-11} {x-12} {y-15}M{x} {y+14}Q{x+23} {y-7} {x+15} {y-14}','none',a if n=='pampas' else b,1.2)
  return s
 if n in ('citrus-branch','acorn-branch'):
  s=put('olive-sprig',p,0,0,240,-14)
  for x,y,r in [(65,128,28),(159,72,24),(156,173,23)]:
   s+=ellipse(x,y,r,r*1.12,a)+path(f'M{x-6} {y-r-4}q-11-15 3-21','none',k,1.5)
   if n=='acorn-branch':s+=path(f'M{x-r-3} {y-5}q{r} {-r-19} {2*r+6} 0Z',b)
   else:s+=path(f'M{x-r*.55} {y-r*.5}q-12 17-3 31','none',w,1.4,.7)
  return s
 if n=='hydrangea':
  s=path('M120 230Q140 157 118 91','none',b,3)+put('broad-leaf',p,20,106,112,-40)
  for i in range(37):
   t=i*2.4;r=65*math.sqrt(i/37);x=120+r*math.cos(t);y=88+r*math.sin(t)
   col=mix(a,w,(i%5)*.13)
   s+=path(blob(x,y,16,14,i+1,5),col)+ellipse(x,y,2.3,2.3,k)
  return s
 if n=='anemone':
  s=path('M120 228Q136 168 120 100','none',b,2)
  for i in range(10):s+=f'<g transform="rotate({i*36} 120 100)">'+path(blob(120,61,24,44,i+1,8),mix(a,w,(i%3)*.22))+'</g>'
  return s+ellipse(120,100,27,25,k)+dots(120,100,24,70,p)
 if n=='dandelion':
  s=path('M119 230Q143 170 120 88','none',b,2)
  for i in range(38):
   t=i*2.4;r=66+8*math.sin(i);x=120+r*math.cos(t);y=90+r*math.sin(t)
   s+=path(f'M120 90L{x} {y}','none',c,.6)+ellipse(x,y,3,3,a)
  return s+ellipse(120,90,12,10,b)
 if n=='succulent':
  s=''
  for ring in range(3):
   for i in range(9):
    s+=f'<g transform="rotate({i*40+ring*14} 120 120)">'+path(f'M120 130C{40+ring*15} {90+ring*8} {90+ring*4} {15+ring*22} 120 {18+ring*23}C{151-ring*4} {31+ring*20} {195-ring*16} {98+ring*7} 120 130Z',mix(b,c,ring*.25))+'</g>'
  return s
 if n=='cactus':
  s=path('M90 214V91C90 40 155 38 155 91V214Z',b)+path('M96 164H63Q30 161 30 133V98h24v32q0 8 37 6M151 139h24q25 0 25-25V85h-25v29h-24','none',b,19)
  return s+''.join(path(f'M{x} 213V87','none',c,1.3) for x in (105,119,136))+put('wildflower',p,84,6,69)
 if n=='moth':
  s=path('M120 120C67 9-6 35 23 133Q-4 211 111 155Q130 232 139 153Q247 214 214 130C252 22 173 12 120 120Z',a)
  for side in (-1,1):
   for i in range(3):s+=path(f'M120 125Q{120+side*(40+i*12)} {52+i*13} {120+side*(79-i*12)} {87+i*18}','none',b,2)
   s+=ellipse(120+side*59,110,16,19,c)+ellipse(120+side*59,110,7,9,k)
  return s+path('M120 97v88M120 98l-14-20m14 20 14-20','none',k,4)
 if n=='dragonfly-study':
  s=put('dragonfly',p,0,0,240)
  for i in range(6):s+=path(f'M120 104Q{30+i*9} {42+i*7} {37+i*7} {92+i*5}M120 104Q{210-i*9} {42+i*7} {203-i*7} {92+i*5}','none',b,.7)
  return s
 if n in ('amphora','ceramic-jug'):
  outline='M93 25h54l-5 57C232 108 226 223 124 226C23 229 14 113 98 82Z'
  handles=path('M94 88C-8 35 10 174 65 161M150 88C247 43 234 170 180 166','none',a,11)
  if n=='ceramic-jug':outline='M71 31Q114 51 153 29L149 91Q216 134 185 210Q123 241 55 211Q22 163 79 89Z'
  s=handles+shade('',outline,mix(a,w,.25),mix(a,k,.23))
  s+=ellipse(122,27,30,6,k)
  for i in range(12):s+=path(f'M{72+i*8} 113Q{55+i*11} 174 {83+i*7} 214','none',mix(a,w,.4),.6,.55)
  return s
 if n=='woven-basket':
  s=path('M51 99Q38 1 120 9Q202 3 189 99','none',a,9)+path('M21 91H219L192 219Q119 239 48 219Z',a)+ellipse(120,92,99,18,c)
  for yy in range(115,219,12):s+=path(f'M{24+(yy-91)*.2} {yy}Q120 {yy+18} {216-(yy-91)*.2} {yy}','none',k,.8,.45)
  for xx in range(40,211,13):s+=path(f'M{xx} 109L{60+(xx-40)*.7} 223','none',w,1,.5)
  return s
 if n=='linen-swatch':
  s=path('M24 31Q70 23 119 33L218 21 209 211Q154 224 110 213L19 222Z',c)
  for i in range(21):s+=path(f'M{24+i*9} 27q-4 95 0 190','none',b,.7,.5)+path(f'M21 {29+i*9}q97 4 194-2','none',w,.8,.75)
  return s
 if n=='wood-slice':
  s=path(blob(120,120,102,91,4),a)
  for i in range(13):s+=path(blob(120,120,95-i*6,83-i*5,4),'none',k,.8,.35)
  return s+path('M196 159l-22-14 7 24M39 75l27 11-16-23','none',k,1.5,.5)
 if n=='shell-spiral':
  s=path(blob(121,127,93,87,6),c);pts=[]
  for i in range(240):
   t=i*.09;r=92*(1-i/255);pts.append((120+r*math.cos(t),120+r*.8*math.sin(t)))
  s+=path('M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in pts),'none',b,2)
  return s
 if n=='torn-paper':return path('M23 23l14 5 18-5 16 7 18-7 20 5 22-5 18 7 20-7 20 5 28-4-5 198-20-7-19 8-20-7-23 6-18-6-19 6-20-5-23 5Z',w)+grain(220,220,p,n=70)
 if n=='pressed-frame':return rect(18,14,204,212,c,3)+rect(26,22,188,196,w,2)+put('eucalyptus',p,41,23,158,-9)+path('M62 199h115','none',b,1)
 raise ValueError(n)

def q(n,p,x,y,size,rot=0):return f'<g transform="translate({x} {y}) rotate({rot} {size/2} {size/2}) scale({size/240})">{item(n,p)}</g>'

def artwork(n,p):
 b,c,a,k,w=p['primary'],p['secondary'],p['accent'],p['ink'],p['surface'];s=''
 if n=='botanical-canopy':
  s+=path(blob(460,369,342,342,6),c)+ellipse(560,274,218,218,mix(a,w,.4))
  for name,x,y,size,r in [('fan-palm',24,81,490,-28),('fern-rosette',355,198,490,13),('split-leaf',355,21,430,16)]:s+=q(name,p,x,y,size,r)
  s+=put('banana-leaf',p,160,-20,580,-9)+put('willow-leaf',p,463,210,390,40)
  s+=q('citrus-branch',p,5,351,338,-18)+q('moth',p,651,66,125,15)
  s+=q('hydrangea',p,484,423,280,20)
 elif n=='artisan-table':
  s+=path(blob(450,327,369,294,11),c)+q('linen-swatch',p,87,341,477,-14)
  s+=ellipse(481,654,348,30,mix(p['paper'],k,.13))
  s+=q('pampas',p,172,-30,492,-13)+q('amphora',p,224,310,379)
  s+=q('woven-basket',p,559,359,255,10)+q('citrus-branch',p,567,182,242,27)
  s+=q('wood-slice',p,25,462,248,-11)+put('bowl',p,444,504,234)+put('pebble',p,740,518,130)
 elif n=='tidal-sanctuary':
  s+=path('M0 195C260 26 441 308 900 73V760H0Z',c)+path('M0 383C289 163 515 513 900 247V760H0Z',p['water'])
  s+=path('M0 543C329 385 591 648 900 401V760H0Z',b)
  for i in range(10):s+=path(f'M0 {392+i*13}C289 {172+i*13} 515 {522+i*13} 900 {256+i*13}','none',w,1.2,.45)
  s+=q('shell-spiral',p,503,400,260,16)+put('coral',p,39,281,339,-19)+put('stone-stack',p,278,340,328)
  s+=q('reed-bundle',p,669,155,298,18)+q('dragonfly-study',p,251,103,159,-20)
 elif n=='garden-wreath':
  s+=path(blob(453,372,335,328,9),c)
  for i in range(12):
   t=i*math.pi/6;x=450+273*math.cos(t);y=370+266*math.sin(t)
   s+=put('olive-sprig',p,x-125,y-125,250,i*30+40)
  for name,x,y,size,r in [('hydrangea',41,152,258,-24),('anemone',117,426,246,-27),('anemone',532,11,236,20),('hydrangea',602,315,255,30),('pampas',276,20,180,4)]:s+=q(name,p,x,y,size,r)
  s+=q('moth',p,339,265,202,6)
 elif n=='terra-atlas':
  for i,col in enumerate([c,a,p['water'],b]):s+=path(blob(470,355,403-i*68,335-i*55,4),col)
  for i in range(20):s+=path(blob(470,355,386-i*15,320-i*13,4),'none',w,.8,.55)
  s+=q('wood-slice',p,16,442,239,-22)+q('reed-bundle',p,620,59,278,24)
  s+=q('pressed-frame',p,55,76,215,-12)+put('pebble',p,657,491,197)
 elif n=='living-portrait':
  s+=ellipse(607,241,203,216,a)+path(blob(229,559,206,147,9),c)
  face='M348 724V567C258 524 267 403 294 322C313 256 414 234 487 283C547 319 549 399 520 442L553 483 518 506Q500 565 449 572V724Z'
  s+=shade('',face,mix(w,a,.17),mix(c,a,.28))
  s+=path('M295 328Q331 267 389 285L379 552Q302 523 296 445Z',mix(c,w,.25))
  s+=path('M307 376Q343 352 376 376M425 381q35-25 67-2M409 397l-14 66 22 5M369 515q40 15 83-2','none',k,2.1)
  s+=ellipse(348,379,6,4,k)+ellipse(458,382,6,4,k)+path('M512 403q47-18 39 37-14 43-32 22','none',mix(k,a,.7),2)
  s+=path('M299 322Q404 350 521 329L498 286 337 265Z',k)
  s+=q('fan-palm',p,111,0,350,-30)+put('banana-leaf',p,257,-70,436,-5)+q('split-leaf',p,405,-21,365,26)
  s+=q('citrus-branch',p,109,195,241,-40)+q('moth',p,637,477,132,16)+q('anemone',p,574,117,171,24)
 else:raise ValueError(n)
 return '<svg width="900" height="760" viewBox="0 0 900 760" overflow="hidden">'+s+'</svg>'

def txt(x,y,s,size,p,weight=700,anchor='start',width=900,serif=False,color=None):return ty.text(x,y,s,size,color or p['ink'],weight,anchor,family='Editorial' if serif else 'Sans',max_width=width)
def knowledge(p,kind,x,y,width=920,fill=None):
 ink=p['ink'];s=rect(x,y,width,407,fill or p['surface'],4)
 pairs={'hook':[('01 / THAY CÂU CŨ','I very like it.'),('02 / NÓI TỰ NHIÊN','I really like it.')],'lesson':[('01 / DANH TỪ','I like music.'),('02 / V-ING','I like reading.')],'quiz':[('A / BẠN CHỌN CÂU NÀY?','I very like it.'),('B / HAY LÀ CÂU NÀY?','I really like it.')]}
 for i,(label,phrase) in enumerate(pairs[kind]):
  yy=y+49+i*182;s+=txt(x+30,yy,label,20,p,600,width=width-60)
  if kind=='hook' and i==1:s+=rect(x+23,yy+22,width-46,99,p['secondary'],3)
  s+=txt(x+37,yy+95,phrase,61,p,800,width=width-74)
  if kind=='hook' and i==0:s+=path(f'M{x+35} {yy+71}q215-7 440 6','none',p['primary'],4)
  if i==0:s+=path(f'M{x+30} {yy+135}h{width-60}','none',p['secondary'],1)
 return s

def poster(st,p,kind):
 n=st['id'];ink=p['ink'];paper=p['paper'];s=rect(0,0,1080,1920,paper)+grain(1080,1920,p,n=500)
 title={'hook':['Đổi một từ,','hay cả câu.'],'lesson':['Học một ý,','nhớ thật lâu.'],'quiz':['Bạn đã nhớ?','Thử lại nhé.']}[kind]
 artname=dict(botanical='botanical-canopy',earthen='artisan-table',coastal='tidal-sanctuary',floral='garden-wreath',contour='terra-atlas',collage='living-portrait')[n]
 def art(x,y,scale=1):return f'<g transform="translate({x} {y}) scale({scale})">{artwork(artname,p)}</g>'
 if n=='botanical':
  s=rect(0,0,1080,1920,ink)+grain(1080,1920,dict(p,ink=paper),n=550)
  s+=txt(80,112,'THE BOTANICAL EDITION',22,p,color=paper)+txt(1000,112,'01 / VOL. 02',20,p,400,'end',300,color=paper)
  s+=txt(80,281,title[0],105,p,500,serif=True,color=paper)+txt(80,410,title[1],110,p,500,serif=True,color=paper)
  s+=path('M193 1175V817a347 347 0 0 1 694 0v358Z',p['secondary'])
  s+=art(80,480,1.02)
  s+=txt(80,1268,'FIELD NOTES / ENGLISH IN BLOOM',22,p,color=paper)
  s+=knowledge(p,kind,80,1300,920)
  s+=txt(80,1790,'Mỗi ngày, một cách nói hay hơn.',30,p,400,serif=True,color=paper)
 elif n=='earthen':
  s+=rect(734,0,346,1920,p['secondary'])
  s+=txt(80,114,'STUDIO / EARTH & CLAY',22,p)+txt(80,278,title[0],91,p,500,serif=True,width=790)+txt(80,390,title[1],98,p,500,serif=True,width=790)
  s+=txt(84,461,'LESSONS SHAPED BY EVERYDAY LIFE',21,p,600,width=770)
  s+=art(72,500,1.04)
  s+=rect(80,1300,920,407,mix(paper,p['surface'],.8))
  s+=knowledge(p,kind,80,1300,920)
  s+=txt(80,1800,'THINK. TRY. REMEMBER.',25,p,700)
 elif n=='coastal':
  s+=path('M615 0C421 363 1025 392 1080 729V0Z',p['secondary'])
  s+=txt(80,114,'TIDAL NOTES / ENGLISH CLUB',22,p)+txt(80,290,title[0],94,p,800)+txt(80,411,title[1],101,p,800)
  s+=art(0,426,1.2)
  s+=path('M0 1337C333 1267 725 1388 1080 1279v641H0Z',p['primary'])
  s+=knowledge(p,kind,124,1341,832)
  s+=txt(540,1811,'Một nhịp chậm. Một điều nhớ lâu.',30,p,400,'middle',900,True,color=p['surface'])
 elif n=='floral':
  s+=rect(42,42,996,1836,p['surface'],24)+path('M65 66H1014V1853H65Z','none',p['secondary'],2)
  s+=art(40,465,1.11)
  s+=txt(540,138,'THE GARDEN JOURNAL',23,p,600,'middle')
  s+=txt(540,283,title[0],91,p,500,'middle',905,True)+txt(540,398,title[1],97,p,500,'middle',905,True)
  s+=ellipse(540,875,187,138,p['surface'])+txt(540,853,'GROW',45,p,500,'middle',300,True)+txt(540,912,'A LITTLE',31,p,500,'middle',300,True)+txt(540,954,'EVERY DAY',18,p,600,'middle',300)
  s+=knowledge(p,kind,131,1330,818,p['paper'])
  s+=txt(540,1801,'BLOOM AT YOUR OWN PACE',23,p,600,'middle')
 elif n=='contour':
  s+=path('M48 146h984M48 1770h984','none',p['ink'],1)
  s+=txt(60,111,'TERRA / A STUDY IN LAYERS',23,p)+txt(80,292,title[0],87,p,800)+txt(80,405,title[1],96,p,800)
  s+=art(114,422,1.03)
  s+=rect(80,1100,115,78,paper,4)+txt(97,1162,'01',62,p,500,width=90,serif=True)
  s+=txt(241,1152,'OBSERVE / UNDERSTAND / PRACTICE',19,p,600,width=690)
  s+=knowledge(p,kind,80,1204,920,p['surface'])
  s+=path('M80 1660h920','none',p['secondary'],2)+txt(80,1721,'Từng lớp nhỏ tạo nên điều bạn hiểu.',29,p,400,serif=True)
 elif n=='collage':
  s+=rect(0,0,1080,530,p['secondary'])+path(blob(1014,580,282,332,6),p['accent'])
  s+=txt(80,109,'NEW WORDS / NEW PERSPECTIVES',22,p)+txt(80,271,title[0],96,p,800)+txt(80,390,title[1],101,p,800)
  s+=art(75,445,1.03)
  s+=txt(85,1265,'A LITTLE CHANGE CAN GROW INTO SOMETHING NEW.',18,p,600)
  s+=knowledge(p,kind,80,1304,920)
  s+=txt(80,1797,'MAKE ROOM FOR A NEW IDEA.',25,p,700)
 s+=txt(80,1870,st['name'].upper(),16,p,600,color=paper if n=='botanical' else (p['surface'] if n=='coastal' else ink))
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{s}</svg>'
