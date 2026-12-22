"""Original vector objects for the Nostalgic print collection. No external images."""
import math, random

NAMES=['radio','cassette','vinyl','turntable','headphones','microphone','camera','instant-photo','film-strip','film-reel','television','ticket','coffee-cup','coffee-pot','coffee-beans','diner-sign','milkshake','menu-board','classic-car','scooter','suitcase','compass','postcard','envelope','typewriter','rotary-phone','desk-lamp','book-stack','clock','fountain-pen','sunburst','ornate-frame','ribbon','star-seal','floral-corner','print-texture']
def rect(x,y,w,h,f,r=0,stroke='none',sw=2):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{stroke}" stroke-width="{sw}"/>'
def path(d,f='none',s='none',w=2):return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def circle(x,y,r,f,s='none',w=2):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def ellipse(x,y,rx,ry,f,s='none',w=2):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def group(s,x=0,y=0,z=1,a=0):return f'<g transform="translate({x} {y}) scale({z}) rotate({a} 120 120)">{s}</g>'
def texture(w,h,p,seed=1):
 r=random.Random(seed)
 return '<g opacity=".14">'+''.join(circle(r.randrange(w),r.randrange(h),r.choice([.6,.9,1.3,1.8]),p['ink']) for _ in range(int(w*h/1800)))+'</g>'
def shape(n,p):
 i,c,a,b,t=[p[k] for k in ['ink','cream','accent','blue','muted']]
 if n=='radio':
  s=rect(20,55,200,150,a,18,i,4)+rect(30,66,180,126,c,12,i,3)+rect(43,82,96,92,t,6,i,3)
  s+=''.join(path(f'M{x} 88V168',s=i,w=2) for x in range(49,138,7))
  s+=rect(153,86,42,26,b,4,i)+circle(174,148,17,a,i,3)+circle(174,148,5,c)+path('M46 55L36 23M45 206v9m146-9v9',s=i,w=5)
  return s
 if n=='cassette':
  return rect(18,51,204,142,i,12)+rect(30,64,180,88,c,6)+rect(40,72,160,21,a)+rect(55,103,130,35,t,16,i)+circle(77,120,14,c,i,3)+circle(163,120,14,c,i,3)+path('M63 181l12-29h90l12 29Z',b,i,3)+''.join(circle(x,y,3,c) for x,y in [(28,62),(212,62),(28,182),(212,182)])
 if n=='vinyl':return circle(120,120,101,i)+''.join(circle(120,120,r,'none',c,0.8) for r in [48,57,64,72,79,87,94])+circle(120,120,38,a)+circle(120,120,12,c)+circle(120,120,4,i)+path('M43 88q13-33 42-41M45 100q9-22 20-35',s=c,w=3)
 if n=='turntable':return rect(15,40,210,166,a,12,i,4)+rect(24,50,192,143,c,5)+circle(98,120,61,i)+circle(98,120,49,'none',t,2)+circle(98,120,23,b)+circle(98,120,5,c)+circle(186,75,12,t,i,3)+path('M187 75v66l-32 23',s=i,w=7)+rect(141,155,22,10,i,3)+circle(187,178,5,a)
 if n=='headphones':return path('M40 136V99a80 80 0 0 1 160 0v37',s=i,w=21)+path('M40 110V96a80 80 0 0 1 160 0v14',s=a,w=10)+rect(24,112,42,76,b,17,i,4)+rect(174,112,42,76,b,17,i,4)+path('M190 188v19q0 20-26 18',s=i,w=4)
 if n=='microphone':return rect(82,26,76,123,t,38,i,4)+''.join(path(f'M90 {y}H150',s=i,w=4) for y in range(48,133,14))+path('M64 113v10a56 56 0 0 0 112 0v-10M120 179v31',s=i,w=6)+ellipse(120,216,56,9,a,i,3)
 if n=='camera':return rect(15,70,210,132,i,14)+rect(17,82,206,38,t,3)+rect(48,51,46,23,i,4)+rect(163,59,37,15,a,3)+circle(119,138,51,c,i,4)+circle(119,138,39,b,i,4)+circle(119,138,24,i)+ellipse(110,125,7,12,c)+rect(178,95,26,16,c,2)
 if n=='instant-photo':return group(rect(32,17,176,211,c,2,i,2)+rect(43,30,154,150,b)+circle(154,67,21,a)+path('M43 180v-35l46-61 43 49 23-25 42 72Z',t)+path('M58 199h81m-81 10h53',s=i,w=2),a=-6)
 if n=='film-strip':
  return rect(31,12,178,216,i)+''.join(rect(x,y,11,14,c,2) for x in [38,191] for y in range(20,222,24))+''.join(rect(60,y,120,54,b,2)+circle(149,y+14,9,c)+path(f'M60 {y+54}l35-34 30 25 18-15 37 24Z',a) for y in [23,92,161])
 if n=='film-reel':return circle(118,110,91,t,i,4)+''.join(circle(118+53*math.cos(q),110+53*math.sin(q),23,i) for q in [j*math.pi*2/5 for j in range(5)])+circle(118,110,13,c,i,3)+path('M145 196q50 32 75-4',s=i,w=13)+path('M147 196q50 30 71-4',s=c,w=2)
 if n=='television':return rect(13,59,214,151,a,18,i,4)+rect(28,74,148,111,b,26,i,4)+path('M50 98q47-23 96 0M42 165q55 25 108 0',s=c,w=2)+circle(201,97,10,c,i,3)+circle(201,130,8,c,i,3)+''.join(path(f'M191 {y}h19',s=i,w=2) for y in range(156,186,7))+path('M94 59L60 24m57 35 40-40M41 210l-9 14m164-14 9 14',s=i,w=5)
 if n=='ticket':return path('M18 67H222v27a18 18 0 0 0 0 36v43H18v-43a18 18 0 0 0 0-36Z',a,i,3)+rect(34,82,172,76,'none',3,c,2)+path('M169 71v95',s=c,w=3)+''.join(path(f'M{x} 100v40',s=i,w=2) for x in range(45,155,6))
 if n=='coffee-cup':return ellipse(109,199,91,15,t,i,3)+path('M169 90q60-12 47 42-9 25-46 12',s=i,w=10)+path('M36 90h143l-13 72q-7 30-57 30t-62-30Z',a,i,4)+ellipse(108,90,71,19,c,i,4)+ellipse(108,90,57,11,i)+path('M83 61q-16-17 0-34M113 62q-17-17 0-34M142 61q-16-17 0-34',s=i,w=4)+path('M57 120q5 39 16 45',s=c,w=4)
 if n=='coffee-pot':return path('M74 65h97l17 129q-52 22-121 0Z',t,i,4)+path('M73 86L27 65l19 62 27 16M177 84q67-12 44 76l-39 14',s=i,w=9)+ellipse(122,65,50,12,a,i,4)+circle(122,42,10,i)+path('M100 81v97m29-97v97m29-97v97',s=c,w=4)
 if n=='coffee-beans':return ''.join(group(ellipse(120,120,38,57,a,i,3)+path('M127 65q-34 29-10 58t-3 50',s=c,w=4),x,y,z,ang) for x,y,z,ang in [(0,0,.65,-30),(105,45,.5,30),(20,112,.48,65)])
 if n=='diner-sign':return path('M26 38h188l-12 35 12 35H26l12-35Z',a,i,3)+path('M56 109v100m128-100v100',s=i,w=8)+rect(42,125,156,54,c,8,i,3)+''.join(circle(x,53,3,c)+circle(x,94,3,c) for x in range(42,205,17))+path('M76 151h90m-24-13 24 13-24 13',s=b,w=8)
 if n=='milkshake':return path('M145 52l23-39 24 8',s=a,w=7)+path('M66 83h108l-19 112H85Z',b,i,4)+ellipse(120,85,54,12,c,i,3)+path('M67 76q-6-25 20-28 1-26 32-20 23-20 38 9 29 5 18 39Z',c,i,3)+circle(127,29,11,a)+path('M120 198v19m-28 1h56',s=i,w=5)+path('M95 111l8 65',s=c,w=4)
 if n=='menu-board':return rect(38,21,164,190,a,7,i,4)+rect(50,33,140,163,i,3)+path('M63 66h114M63 127h114M75 180h90',s=c,w=2)+''.join(path(f'M67 {y}h61m15 0h30',s=c,w=3) for y in [86,102,148,164])+path('M56 211l-12 17m140-17 12 17',s=i,w=6)
 if n=='classic-car':return path('M17 134l22-14 35-55h85l38 51 28 14v47H17Z',a,i,4)+path('M57 117l26-40h27v40Zm64 0V77h30l30 40Z',b,i,3)+rect(15,157,214,17,c,4,i,3)+circle(63,175,25,i)+circle(63,175,13,c)+circle(180,175,25,i)+circle(180,175,13,c)+path('M121 127v28m13-24h13',s=i,w=3)+circle(29,139,8,c)+circle(213,139,8,c)
 if n=='scooter':return circle(57,184,28,i)+circle(57,184,16,c)+circle(184,184,28,i)+circle(184,184,16,c)+path('M35 160q8-41 66-26l13 30h39l-15-83 16-24h25l-11 21 27 79q-30-13-43 25H81q-5-31-46-22Z',a,i,4)+rect(65,119,56,13,i,6)+circle(170,69,11,c,i,3)+path('M156 55l-12-28m0 0h-23',s=i,w=5)
 if n=='suitcase':return path('M88 64V44h64v20',s=i,w=10)+rect(24,63,192,143,a,13,i,4)+rect(48,65,19,139,t,3,i)+rect(172,65,19,139,t,3,i)+rect(81,89,57,43,c,2,i)+circle(151,155,25,b,c,3)+path('M91 102h36m-36 12h22',s=i,w=3)
 if n=='compass':return circle(120,120,94,c,i,4)+circle(120,120,80,'none',a,3)+''.join(path(f'M120 44v{12 if k%3==0 else 5}',s=i,w=2).replace('<path ',f'<path transform="rotate({k*15} 120 120)" ') for k in range(24))+path('M120 55l20 65-20 65-20-65Z',a,i,3)+path('M120 55v130l20-65Z',b)+circle(120,120,7,i)
 if n=='postcard':return rect(17,40,206,159,c,3,i,2)+path('M120 57v125m16-35h67m-67 14h59m-59 14h48',s=i,w=2)+rect(164,54,41,49,b,0,i)+circle(184,77,13,a)+circle(157,93,27,'none',i,2)+path('M29 178v-61l31-42 45 64v39Z',t)+circle(87,77,16,a)
 if n=='envelope':return rect(19,57,202,143,c,4,i,3)+path('M20 58l100 86L220 58M20 200l75-76m125 76-75-76',s=i,w=3)+circle(120,145,23,a,i,2)+circle(120,145,16,'none',c,1)
 if n=='typewriter':return rect(61,16,118,97,c,2,i,3)+path('M73 39h94M73 53h88M73 67h70',s=i,w=3)+rect(32,95,176,40,a,8,i,4)+path('M41 128h158l29 80H12Z',b,i,4)+''.join(circle(x,y,7,c,i,2) for y in [147,167,187] for x in range(43,204,23))+rect(68,202,105,9,i,4)
 if n=='rotary-phone':return path('M58 110h124l39 99H19Z',a,i,4)+circle(120,157,48,c,i,4)+circle(120,157,20,b,i,3)+''.join(circle(120+34*math.cos(q),157+34*math.sin(q),7,i) for q in [k*.7 for k in range(9)])+path('M31 104Q24 38 120 43q96-5 89 61l-38 6-7-30q-44-13-88 0l-7 30Z',i)+path('M210 106q24 25 4 49t5 41',s=i,w=4)
 if n=='desk-lamp':return ellipse(125,212,68,13,a,i,4)+path('M125 204l34-82-48-58',s=i,w=9)+circle(159,123,9,c,i,3)+path('M110 45q-62-31-86 34l111 44q23-65-25-78Z',b,i,4)+ellipse(79,101,59,12,c,i,3)+circle(83,110,10,a)
 if n=='book-stack':return ''.join(rect(x,y,w,35,col,5,i,3)+rect(x+12,y+5,w-19,24,c,2)+path(f'M{x+20} {y+13}h{w-35}m-{w-35} 8h{w-35}',s=t,w=2) for x,y,w,col in [(32,61,173,a),(18,105,192,b),(33,149,181,t)])
 if n=='clock':return circle(120,123,84,a,i,4)+circle(120,123,70,c,i,3)+''.join(path('M120 61v10',s=i,w=3).replace('<path ',f'<path transform="rotate({k*30} 120 123)" ') for k in range(12))+path('M120 78v45l40 17',s=i,w=6)+circle(120,123,7,a)+path('M56 192l-14 24m142-24 14 24M66 43q-39-30-51 15m159-15q39-30 51 15',s=i,w=7)
 if n=='fountain-pen':return group(path('M103 35h34v112l-17 51-17-51Z',a,i,3)+path('M103 147l17 51 17-51-17 12Z',t,i,2)+path('M120 162v29',s=i,w=2)+rect(101,19,38,31,i,6)+path('M145 27v64',s=i,w=4),a=39)
 if n=='sunburst':return ''.join(path(f'M120 120L{120+107*math.cos(k*math.pi/12):.2f} {120+107*math.sin(k*math.pi/12):.2f}L{120+107*math.cos((k+.5)*math.pi/12):.2f} {120+107*math.sin((k+.5)*math.pi/12):.2f}Z',a) for k in range(24))+circle(120,120,35,c)
 if n=='ornate-frame':return path('M55 25h130q0 30 30 30v130q-30 0-30 30H55q0-30-30-30V55q30 0 30-30Z',c,i,4)+path('M65 37h110q0 30 28 28v110q-28 0-28 28H65q0-28-28-28V65q28 0 28-28Z','none',a,3)
 if n=='ribbon':return path('M14 88h44v-17h124v17h44l-17 35 17 35h-49v-16H63v16H14l17-35Z',a,i,3)+path('M58 88v54l-16 16m140-70v54l17 16',s=i,w=3)
 if n=='star-seal':
  pts=[(120+(105 if k%2==0 else 91)*math.cos(k*math.pi/20),120+(105 if k%2==0 else 91)*math.sin(k*math.pi/20)) for k in range(40)]
  return path('M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+'Z',a,i,2)+circle(120,120,77,'none',c,3)+circle(120,120,65,'none',c,1)
 if n=='floral-corner':return path('M30 211Q28 82 198 34M40 177l61-74m-46 41 87-54',s=i,w=4)+''.join(group(path('M120 190Q29 85 118 39q80 49 2 151Z',col,i,2)+path('M120 54v122',s=c,w=3),x,y,z,ang) for x,y,z,ang,col in [(0,80,.43,-35,t),(38,34,.45,30,a),(98,-3,.43,53,b)])
 return texture(240,240,p)+''.join(path(f'M{q} 20l-7 200',s=t,w=1) for q in range(20,240,16))

def put(n,p,x,y,size=240,a=0):return group(shape(n,p),x,y,size/240,a)
SCENES=[('airwaves','Analog Airwaves'),('cafe-counter','Corner Café'),('weekend-drive','Weekend Drive'),('memory-desk','Memory Desk'),('picture-house','Picture House'),('printed-garden','Printed Garden')]
def scene(n,p):
 layouts={
 'airwaves':[('vinyl',465,35,345,0),('radio',30,100,450,-4),('cassette',325,315,310,8),('headphones',620,305,235,12)],
 'cafe-counter':[('menu-board',540,5,265,7),('coffee-pot',60,80,355,-7),('coffee-cup',335,200,365,0),('coffee-beans',665,350,170,12),('milkshake',650,165,225,0)],
 'weekend-drive':[('sunburst',350,0,500,0),('suitcase',45,90,310,-11),('classic-car',240,150,540,0),('compass',38,358,180,-18),('postcard',645,370,200,12)],
 'memory-desk':[('postcard',510,5,350,9),('book-stack',20,230,330,-5),('typewriter',200,95,440,0),('fountain-pen',620,295,260,0),('envelope',535,350,255,-10)],
 'picture-house':[('sunburst',220,0,500,0),('film-reel',20,35,340,-8),('camera',240,190,420,0),('film-strip',660,70,240,11),('ticket',50,370,300,-10)],
 'printed-garden':[('floral-corner',20,40,390,0),('ornate-frame',225,20,440,0),('clock',510,210,285,9),('book-stack',45,340,300,-9),('fountain-pen',610,20,220,0)]}
 return ''.join(put(k,p,x,y,z,a) for k,x,y,z,a in layouts[n])
