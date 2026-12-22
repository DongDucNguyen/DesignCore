"""Original flat geometric illustrations, composed from repeatable 2D modules."""
import math
NAMES=['circle','square','triangle','arch','semicircle','quarter-circle','ring','target','bars','grid','checker','stripes','chevrons','zigzag','burst','waves',
 'mountain','snow-peak','pine','fern','round-tree','leaf','flower','sun','moon','cloud','rain','river','hills','house','balloon','birds',
 'book','pencil','ruler','lightbulb','speech','check','cross','arrow','clock','envelope','window','stairs','flag','bridge','boat','butterfly']
def rect(x,y,w,h,c,r=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'
def circle(x,y,r,c):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def path(d,c,stroke='none',sw=1):return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
def line(x1,y1,x2,y2,c,w=3):return path(f'M{x1} {y1}L{x2} {y2}','none',c,w)
def shape(name,p):
 b,a,c,ink,light=p['primary'],p['accent'],p['secondary'],p['ink'],p['surface']
 if name=='circle':return circle(120,120,94,b)
 if name=='square':return rect(28,28,184,184,b)
 if name=='triangle':return path('M120 22 224 214H16Z',b)
 if name=='arch':return path('M30 216V110a90 90 0 0 1 180 0v106Z',b)+path('M80 216V110a40 40 0 0 1 80 0v106Z',light)
 if name=='semicircle':return path('M22 120a98 98 0 0 1 196 0Z',b)+rect(22,141,196,22,c)
 if name=='quarter-circle':return path('M24 216V24a192 192 0 0 1 192 192Z',b)
 if name=='ring':return f'<circle cx="120" cy="120" r="76" fill="none" stroke="{b}" stroke-width="42"/>'
 if name=='target':return ''.join(circle(120,120,r,col) for r,col in [(98,b),(76,light),(54,b),(32,light),(11,a)])
 if name=='bars':return ''.join(rect(28+i*49,196-h,31,h,[b,c,a,b][i]) for i,h in enumerate([62,106,148,180]))
 if name=='grid':return ''.join(rect(23+i*68,23+j*68,57,57,b if (i+j)%2==0 else c) for i in range(3) for j in range(3))
 if name=='checker':return ''.join(rect(20+i*40,20+j*40,40,40,b if (i+j)%2==0 else light) for i in range(5) for j in range(5))
 if name=='stripes':return ''.join(rect(26+i*28,25,12,190,b) for i in range(7))
 if name=='chevrons':return ''.join(path(f'M{22+i*65} 45l55 75-55 75v-42l24-33-24-33Z',b if i!=1 else c) for i in range(3))
 if name=='zigzag':return path('M20 175 65 65 108 175 153 65 198 175 221 119','none',b,14)
 if name=='burst':
  pts=[(120+(100 if i%2==0 else 65)*math.cos(i*math.pi/12),120+(100 if i%2==0 else 65)*math.sin(i*math.pi/12)) for i in range(24)]
  return path('M'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)+'Z',a)
 if name=='waves':return ''.join(path(f'M15 {55+i*44}q26-30 52 0t52 0t52 0t52 0','none',b if i%2==0 else c,9) for i in range(4))
 if name in ('mountain','snow-peak'):
  s=path('M12 215 121 24 228 215Z',b)+path('M121 24 228 215H143Z',c)
  return s+(path('M121 24 76 102l25-13 20 15 19-10 25 12Z',light) if name=='snow-peak' else '')
 if name=='pine':return rect(113,160,14,65,ink)+''.join(path(f'M120 {20+i*42} {42-i*8} {112+i*42}H{198+i*8}Z',b if i%2==0 else c) for i in range(3))
 if name=='fern':return line(120,22,120,226,ink,5)+''.join(line(120,53+i*20,120+side*(25+i*5),35+i*20,b if side==-1 else c,5) for i in range(8) for side in [-1,1])
 if name=='round-tree':return rect(113,130,14,96,ink)+circle(120,90,73,b)+path('M120 17a73 73 0 0 1 0 146Z',c)
 if name=='leaf':return path('M120 15Q240 96 120 223Q0 96 120 15Z',b)+line(120,42,120,218,ink,4)+''.join(line(120,85+i*30,65+i*7,60+i*30,ink,2) for i in range(4))
 if name=='flower':return ''.join(circle(120+62*math.cos(i*math.pi/3),120+62*math.sin(i*math.pi/3),39,b if i%2==0 else c) for i in range(6))+circle(120,120,38,a)
 if name=='sun':return circle(120,120,62,a)+''.join(line(120+80*math.cos(i*math.pi/6),120+80*math.sin(i*math.pi/6),120+103*math.cos(i*math.pi/6),120+103*math.sin(i*math.pi/6),a,5) for i in range(12))
 if name=='moon':return path('M165 27a98 98 0 1 0 50 151A102 102 0 0 1 165 27Z',a)
 if name=='cloud':return rect(23,118,195,48,light)+circle(62,118,39,light)+circle(115,96,58,light)+circle(176,119,42,light)
 if name=='rain':return shape('cloud',p)+''.join(line(x,183,x-12,211,b,7) for x in (62,112,162,204))
 if name=='river':return path('M140 18C19 70 229 91 100 148Q57 172 70 225H165Q126 181 167 156C288 88 50 75 175 18Z',c)
 if name=='hills':return path('M5 217V165Q60 12 140 133Q195 61 235 145V217Z',c)+path('M5 217Q109 60 235 217Z',b)
 if name=='house':return rect(49,101,142,112,light)+path('M25 110 120 24 216 110Z',b)+rect(106,150,31,63,ink)+rect(64,127,25,28,c)+rect(153,127,25,28,c)
 if name=='balloon':return path('M120 19C-1 19 21 144 91 176h58C219 144 241 19 120 19Z',b)+path('M120 19C58 20 70 134 105 176h30C172 134 183 20 120 19Z',c)+line(91,176,100,202,ink,2)+line(149,176,140,202,ink,2)+rect(99,200,43,25,a)
 if name=='birds':return path('M23 109q25-41 50 0q25-41 50 0M118 63q18-28 36 0q18-28 36 0M126 173q18-28 36 0q18-28 36 0','none',ink,5)
 if name=='book':return path('M120 55Q65 22 22 45v156q50-19 98 14 48-33 98-14V45q-43-23-98 10Z',light,b,5)+line(120,56,120,210,b,4)+''.join(line(40,82+i*30,98,97+i*30,c,4) for i in range(3))+''.join(line(142,97+i*30,200,82+i*30,c,4) for i in range(3))
 if name=='pencil':return f'<g transform="rotate(35 120 120)">'+rect(98,40,44,143,b)+rect(98,17,44,23,c)+path('M98 183h44l-22 44Z',a)+path('M111 211h18l-9 16Z',ink)+'</g>'
 if name=='ruler':return rect(22,76,196,83,c)+''.join(line(40+i*20,76,40+i*20,105 if i%2 else 124,ink,3) for i in range(9))
 if name=='lightbulb':return circle(120,90,66,a)+path('M73 124h94l-16 58H89Z',a)+rect(88,181,64,25,b)+rect(101,206,38,15,ink)+path('M104 177v-57l-16-19m48 76v-57l16-19','none',light,4)
 if name=='speech':return path('M22 35h196v137H97l-48 44v-44H22Z',b)+''.join(circle(x,102,10,light) for x in (70,120,170))
 if name=='check':return circle(120,120,97,c)+path('M62 123 104 165 180 77','none',ink,14)
 if name=='cross':return circle(120,120,97,c)+path('M77 77l86 86M163 77l-86 86','none',ink,13)
 if name=='arrow':return path('M19 95h124V47l80 73-80 73v-48H19Z',b)
 if name=='clock':return circle(120,120,96,c)+circle(120,120,81,light)+path('M120 55v65l44 28','none',ink,7)+''.join(circle(120+68*math.cos(i*math.pi/6),120+68*math.sin(i*math.pi/6),3,b) for i in range(12))
 if name=='envelope':return rect(20,52,200,140,c)+path('M20 52 120 135 220 52Z',b)+path('M20 192 102 126m36 0 82 66','none',light,3)
 if name=='window':return rect(25,25,190,190,b)+rect(39,39,162,162,c)+line(120,39,120,201,light,8)+line(39,120,201,120,light,8)
 if name=='stairs':return path('M20 220v-50h50v-50h50V70h50V20h50v200Z',b)
 if name=='flag':return rect(43,22,8,205,ink)+path('M51 28h161l-38 46 38 46H51Z',b)
 if name=='bridge':return path('M18 120h204v85h-35v-30a30 30 0 0 0-60 0v30h-15v-30a30 30 0 0 0-60 0v30H18Z',b)+line(18,100,222,100,ink,5)+''.join(line(x,100,x,120,ink,3) for x in range(20,224,29))
 if name=='boat':return path('M20 160h200l-39 49H55Z',b)+path('M113 20v125H28Z',c)+path('M127 48v97h79Z',a)+line(120,21,120,164,ink,4)
 if name=='butterfly':return path('M120 123C-41-49-18 221 120 123C-7 278 236 237 120 123C288 264 280-52 120 123Z',b)+circle(65,81,27,c)+circle(179,81,27,c)+line(120,75,120,192,ink,7)+path('M120 80 102 48m18 32 18-32','none',ink,3)
 raise ValueError(name)
def put(n,p,x,y,size,rot=0):return f'<g transform="translate({x} {y}) rotate({rot} {size/2} {size/2}) scale({size/240})">{shape(n,p)}</g>'

SCENES=[('forest-valley','Forest Valley'),('mountain-village','Mountain Village'),('lake-house','Lake House'),('balloon-journey','Balloon Journey'),('botanical-garden','Botanical Garden'),('coastal-sail','Coastal Sail'),('modular-blocks','Modular Blocks'),('orbital-balance','Orbital Balance'),('rhythm-grid','Rhythm Grid'),('woven-lines','Woven Lines'),('radial-study','Radial Study'),('night-peaks','Night Peaks')]
def scene(name,p):
 b,c,a,ink,bg,white=p['primary'],p['secondary'],p['accent'],p['ink'],p['paper'],p['surface']
 s=rect(0,0,900,560,bg)
 if name in ('forest-valley','mountain-village','lake-house','balloon-journey','night-peaks','coastal-sail'):
  s+=put('moon' if name=='night-peaks' else 'sun',p,405 if name=='balloon-journey' else 595,20,135)
  s+=put('cloud',p,50,7,200)+put('cloud',p,340,35,135)
  for x,y,size in [(-70,95,400),(190,120,370),(495,100,440)]:s+=put('snow-peak',p,x,y,size)
  s+=path('M0 394Q170 219 420 380Q660 227 900 365V560H0Z',c)
  if name in ('lake-house','coastal-sail'):s+=path('M0 443Q470 329 900 444V560H0Z',p['water'])
  else:s+=path('M625 327Q381 386 591 436Q709 473 460 560h220Q867 482 688 428Q507 385 649 327Z',p['water'])
  if name in ('mountain-village','lake-house'):
   s+=put('house',p,290,249,165)+put('house',p,426,282,110)
  if name=='balloon-journey':s+=put('balloon',p,616,0,205)
  if name=='coastal-sail':s+=put('boat',p,356,343,190)
  for x,y,size,n in [(5,315,140,'pine'),(96,350,100,'pine'),(178,311,160,'fern'),(750,305,170,'pine'),(680,370,135,'fern'),(835,380,130,'pine')]:s+=put(n,p,x,y,size)
  s+=path('M0 518Q120 440 276 560H0Z',b)+put('birds',p,210,57,110)
 elif name=='botanical-garden':
  s+=rect(20,20,860,520,c)
  for x,y,size in [(48,40,240),(325,140,290),(660,10,180)]:s+=put('leaf',p,x,y,size,(-15 if x<100 else 22))
  s+=put('flower',p,110,285,220)+put('flower',p,613,263,240)+put('butterfly',p,387,20,145)
  s+=path('M0 552Q450 420 900 552v8H0Z',b)
 elif name=='modular-blocks':
  s+=rect(32,32,340,496,ink)+circle(202,180,112,a)+rect(90,323,224,144,c)
  s+=put('arch',p,400,20,290)+put('quarter-circle',p,657,267,235)
  s+=rect(406,328,225,199,c)+put('stripes',p,423,340,190)
  s+=circle(782,126,81,b)+path('M690 235h180L780 79Z',a)
 elif name=='orbital-balance':
  for r in (80,151,222):s+=f'<circle cx="450" cy="280" r="{r}" fill="none" stroke="{b}" stroke-width="2"/>'
  s+=circle(450,280,64,b)+circle(259,167,35,a)+circle(575,365,31,c)+circle(450,58,14,ink)
  s+=line(102,280,798,280,c,2)+line(450,18,450,542,c,2)
  s+=put('triangle',p,680,350,125,-15)+put('quarter-circle',p,30,25,150)
 elif name=='rhythm-grid':
  for j in range(2):
   for i in range(4):
    x=22+i*220;y=61+j*220
    s+=rect(x,y,200,200,c if (i+j)%2 else white)
    n=['circle','arch','triangle','stripes','quarter-circle','target','bars','checker'][j*4+i]
    s+=put(n,p,x+6,y+6,188)
 elif name=='woven-lines':
  for i in range(16):s+=line(40+i*34,30,40+i*34,530,b,7)
  for j in range(13):s+=line(360,40+j*39,860,40+j*39,a if j%4==0 else c,7)
  s+=circle(220,280,80,b)+circle(220,280,50,bg)
  s+=rect(625,180,110,200,ink)
 elif name=='radial-study':
  for i in range(12):
   ang=i*30;s+=f'<g transform="rotate({ang} 450 280)">'+rect(431,55,38,135,b if i%2 else c)+'</g>'
  s+=circle(450,280,74,a)+circle(450,280,33,ink)
 else:raise ValueError(name)
 return '<svg x="0" y="0" width="900" height="560" viewBox="0 0 900 560" overflow="hidden">'+s+'</svg>'
