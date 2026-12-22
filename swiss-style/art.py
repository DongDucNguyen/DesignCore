"""Original geometric studies on a 240-unit modular grid."""
import math
NAMES=['disc','ring','concentric','orbit','quarter-circle','semicircle','split-disc','offset-discs','diagonal-bars','parallel-lines','vertical-bars','cross-grid','dot-matrix','halftone','checkerboard','modular-grid','step-blocks','staircase','nested-squares','offset-squares','triangle','triangle-grid','chevrons','arrow','cross','corner-brackets','rule-stack','baseline-grid','radial-lines','fan','wave-lines','sine-wave','ratio-blocks','column-chart','diagonal-field','registration']
def rect(x,y,w,h,f):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>'
def path(d,f='none',s='none',w=2):return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def circle(x,y,r,f,s='none',w=2):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def group(s,x=0,y=0,z=1,a=0):return f'<g transform="translate({x} {y}) scale({z}) rotate({a} 120 120)">{s}</g>'
def shape(n,p):
 i,a,b,m=[p[k] for k in ['ink','accent','blue','muted']]
 if n=='disc':return circle(120,120,100,a)
 if n=='ring':return circle(120,120,82,'none',i,28)
 if n=='concentric':return ''.join(circle(120,120,r,'none',a if j%3==0 else i,4) for j,r in enumerate(range(18,106,12)))
 if n=='orbit':return circle(120,120,79,'none',i,2)+circle(120,120,44,'none',i,2)+circle(179,67,22,a)+circle(87,150,10,b)+circle(120,120,5,i)
 if n=='quarter-circle':return path('M20 20H220A200 200 0 0 1 20 220Z',a)
 if n=='semicircle':return path('M20 180A100 100 0 0 1 220 180Z',b)
 if n=='split-disc':return path('M120 20A100 100 0 0 0 120 220Z',a)+path('M120 20A100 100 0 0 1 120 220Z',i)
 if n=='offset-discs':return circle(94,94,74,a)+circle(146,146,74,b)+path('M81 166A74 74 0 0 1 166 81 74 74 0 0 1 81 166Z',i)
 if n=='diagonal-bars':return ''.join(path(f'M20 {56+k*40}L{56+k*40} 20',s=a if k==2 else i,w=16) for k in range(5))
 if n=='parallel-lines':return ''.join(path(f'M20 {y}H220',s=i,w=2) for y in range(20,221,10))
 if n=='vertical-bars':return ''.join(rect(20+k*29,20,8+k*2,200,a if k==4 else i) for k in range(7))
 if n=='cross-grid':return ''.join(path(f'M{x-8} {y}h16m-8-8v16',s=a if x==120 else i,w=2) for x in [40,80,120,160,200] for y in [40,80,120,160,200])
 if n=='dot-matrix':return ''.join(circle(x,y,7,a if y==120 else i) for x in range(30,221,30) for y in range(30,221,30))
 if n=='halftone':return ''.join(circle(30+j*30,30+k*30,2+(j+k)*.65,i) for j in range(7) for k in range(7))
 if n=='checkerboard':return ''.join(rect(20+j*40,20+k*40,40,40,a if (j+k)%2==0 else m) for j in range(5) for k in range(5))
 if n=='modular-grid':return ''.join(rect(20+j*52,20+k*52,44,44,[i,a,m,b][(j+k)%4]) for j in range(4) for k in range(4))
 if n=='step-blocks':return ''.join(rect(20+j*40,180-j*40,40,40+j*40,a if j%2==0 else i) for j in range(5))
 if n=='staircase':return path('M20 220V180h40v-40h40v-40h40V60h40V20h40',s=i,w=10)
 if n=='nested-squares':return ''.join(path(f'M{q} {q}H{240-q}V{240-q}H{q}Z',s=a if q==60 else i,w=3) for q in range(20,110,15))
 if n=='offset-squares':return rect(20,20,140,140,a)+rect(80,80,140,140,b)+rect(80,80,80,80,i)
 if n=='triangle':return path('M120 20L220 220H20Z',a)
 if n=='triangle-grid':return ''.join(path(f'M{20+j*50} {20+k*50}l42 42h-42Z',a if j==k else i) for j in range(4) for k in range(4))
 if n=='chevrons':return ''.join(path(f'M{25+j*65} 40l60 80-60 80',s=a if j==1 else i,w=14) for j in range(3))
 if n=='arrow':return path('M20 105H159L105 51 127 29 220 120 127 211 105 189 159 135H20Z',i)
 if n=='cross':return rect(87,20,66,200,a)+rect(20,87,200,66,a)
 if n=='corner-brackets':return path('M20 90V20h70m60 0h70v70m0 60v70h-70m-60 0H20v-70',s=i,w=6)
 if n=='rule-stack':return ''.join(rect(20,30+j*34,200,2+j*2,a if j==4 else i) for j in range(6))
 if n=='baseline-grid':return ''.join(path(f'M20 {y}H220',s=m,w=1) for y in range(20,221,20))+''.join(path(f'M{x} 20V220',s=i,w=1) for x in range(20,221,50))
 if n=='radial-lines':return ''.join(path(f'M120 120L{120+100*math.cos(j*math.pi/16)} {120+100*math.sin(j*math.pi/16)}',s=i,w=2) for j in range(32))
 if n=='fan':return ''.join(path(f'M20 220L{20+j*20} 20',s=a if j%3==0 else i,w=2) for j in range(11))
 if n=='wave-lines':return ''.join(path(f'M20 {40+j*20}Q70 {j*20} 120 {40+j*20}T220 {40+j*20}',s=i,w=2) for j in range(9))
 if n=='sine-wave':return path('M20 120C40-10 80-10 100 120S160 250 180 120Q200 30 220 120',s=a,w=10)
 if n=='ratio-blocks':return rect(20,20,120,200,i)+rect(148,20,72,120,a)+rect(148,148,72,72,b)
 if n=='column-chart':return ''.join(rect(20+j*43,220-h,31,h,a if j==3 else i) for j,h in enumerate([60,110,90,200,150]))
 if n=='diagonal-field':return path('M20 20H220V220Z',a)+path('M20 20V220H220Z',b)+path('M20 20L220 220',s=i,w=4)
 return circle(120,120,72,'none',i,2)+circle(120,120,36,'none',i,2)+path('M120 10V230M10 120H230',s=a,w=2)
def put(n,p,x,y,size=240,a=0):return group(shape(n,p),x,y,size/240,a)
SCENES=[('type-grid','Type / Grid'),('radial-rhythm','Radial Rhythm'),('diagonal-system','Diagonal System'),('modular-index','Modular Index'),('signal-blue','Signal Blue'),('editorial-ratio','Editorial Ratio')]
def scene(n,p):
 i,a,b,m=[p[k] for k in ['ink','accent','blue','muted']]
 if n=='type-grid':return rect(30,30,260,540,a)+rect(310,30,560,100,i)+put('cross-grid',p,310,180,400)+rect(740,180,130,390,b)
 if n=='radial-rhythm':return ''.join(circle(420,300,r,'none',a if j%4==0 else i,8) for j,r in enumerate(range(35,280,21)))+circle(739,120,62,b)+path('M50 535H850',s=i,w=2)
 if n=='diagonal-system':return ''.join(path(f'M{40+k*110} 550l300-500',s=a if k==3 else i,w=38) for k in range(5))+rect(700,385,140,165,b)
 if n=='modular-index':return ''.join(rect(30+j*214,30+k*180,194,160,[a,i,b,m][(j+2*k)%4]) for k in range(3) for j in range(4))
 if n=='signal-blue':return rect(30,30,840,540,b)+circle(300,300,210,p['cream'])+path('M300 90A210 210 0 0 1 300 510Z',i)+''.join(path(f'M550 {y}h270',s=p['cream'],w=3) for y in range(80,540,23))
 return rect(30,30,500,540,i)+rect(550,30,320,320,a)+put('parallel-lines',p,550,370,200)+rect(770,370,100,200,b)
