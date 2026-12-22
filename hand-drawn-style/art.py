"""Original hand-shaped vector paths. All artwork is drawn in this module."""
import math,random
NAMES=['reader','painter','gardener','walker','cyclist','barista','tote','gift','plant','mug','notebook','pencil','brush','palette','scissors','tape','envelope','camera','headphones','laptop','kite','balloon','bread','fruit','vase','lamp','book','glasses','teapot','sneaker','eyes','heart','star','sun','cloud','rainbow','speech','arrow','flower','leaf','squiggle','label']
def path(d,f='none',s='none',w=2):return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def rect(x,y,w,h,f,r=0,s='none',sw=2):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def circle(x,y,r,f,s='none',w=2):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def group(s,x=0,y=0,z=1,a=0):return f'<g transform="translate({x} {y}) scale({z}) rotate({a} 120 120)">{s}</g>'
def line(d,p,w=3):return path(d,s=p['ink'],w=w)
def sketch(d,col,p,w=3):
 return '<g transform="translate(2 -1)">'+path(d,col)+'</g>'+path(d,s=p['ink'],w=w)+'<g opacity=".25" transform="translate(-1.3 1)">'+path(d,s=p['ink'],w=.8)+'</g>'
def paper(w,h,p):
 r=random.Random(8)
 return '<g opacity=".12">'+''.join(path(f'M{x} {y}l{r.randint(1,4)} 1',s=p['ink'],w=.6) for x,y in [(r.randint(0,w),r.randint(0,h)) for _ in range(w*h//2000)])+'</g>'
def grid(w,h,p,step=65):
 return '<g opacity=".18">'+''.join(path(f'M{x} 0Q{x-8} {h/2} {x+4} {h}',s=p['blue'],w=2) for x in range(0,w,step))+''.join(path(f'M0 {y}Q{w/2} {y+9} {w} {y-2}',s=p['blue'],w=2) for y in range(0,h,step))+'</g>'
def shape(n,p):
 i,c,a,b,m,g=[p[k] for k in ['ink','cream','accent','blue','muted','green']]
 S=lambda d,f:sketch(d,f,p)
 L=lambda d,w=3:line(d,p,w)
 if n in NAMES[:6]:return person(n,p)
 if n=='tote':return S('M44 79Q117 86 193 77L201 211Q119 223 35 210Z',m)+L('M77 89Q68 20 103 28q30 7 23 60M127 87q-4-68 29-61 28 5 17 59')+group(shape('heart',p),75,104,.33,-8)+L('M47 102l-3 92m142-96 5 98',1.3)
 if n=='gift':return S('M34 99l173-4-1 113-167 4Z',a)+S('M28 80l183-4 3 33-186 4Z',b)+S('M103 80l26-1 4 131-27 1Z',c)+L('M116 78Q53 75 62 45q20-24 54 33 19-61 44-43 29 32-44 43M115 113l-1 75',2)
 if n=='plant':return S('M72 153q51 8 100-2l-15 64-65 2Z',a)+L('M120 165q-6-72 13-122M118 113l-37-27m43 48 40-34')+S('M130 74q-34-41 15-56 16 32-15 56Z',g)+S('M84 90Q34 96 42 49q40-5 42 41Z',m)+S('M148 112q-5-49 51-47-5 44-51 47Z',g)+L('M77 170q45 8 90-2m-77 18 6 23',1.5)
 if n=='mug':return S('M40 88q65-8 130-1l-5 97q-58 29-112 2Z',b)+L('M171 101q63-6 41 47-11 22-43 15',7)+S('M40 88q64-35 130-1-52 25-130 1Z',c)+L('M70 48q-14-17 3-31m32 36q-15-17 1-35m34 33q-14-15 2-29',2)+group(shape('star',p),72,106,.27,10)
 if n=='notebook':return S('M47 26l145 8-7 182-143-5Z',m)+S('M60 37l119 7-5 159-118-3Z',c)+L('M70 66l90 3m-90 22 85 3m-86 22 72 3m-73 23 84 3')+''.join(L(f'M39 {y}q-18 1-10 13l20 1',2) for y in range(48,204,27))+group(shape('star',p),122,150,.23,-7)
 if n=='pencil':return group(S('M99 36l35 2-2 144-20 39-17-41Z',m)+S('M99 36l1-15 34 2v15Z',a)+L('M107 45l-3 126m21-127-1 128M97 181l35 1m-20 39 5-12-11 1',2),a=29)
 if n=='brush':return group(S('M104 106l22 1 6 111-19 3Z',a)+S('M96 83l36-1-5 32-23-1Z',m)+S('M98 83Q78 35 127 18q-9 22 7 40l-2 25Z',b)+L('M105 76q-10-17 15-43m-19 59 27 1',1.5),a=23)
 if n=='palette':return S('M45 43q95-58 160 29 30 54-23 79-55 17-47 54-26 39-76-3Q-4 124 45 43Z',m)+circle(163,79,18,c,i,3)+circle(69,65,17,a)+circle(38,111,16,b)+circle(55,161,17,g)+circle(100,190,14,a)+L('M61 31q48-22 84 0',1.5)
 if n=='scissors':return S('M82 136L155 22q17 58-45 137Z',b)+S('M128 137L54 22q-17 58 45 137Z',c)+circle(102,136,8,a,i,2)+S('M76 143q-52-21-53 29-3 52 44 32 35-14 9-61Z',a)+S('M135 143q52-21 53 29 3 52-44 32-35-14-9-61Z',a)+L('M65 160q-27-6-25 22 6 22 23 6m82-28q27-6 25 22-6 22-23 6',4)
 if n=='tape':return S('M27 82l181-13-5 83-173 12 9-17-13-17 13-15-13-16Z',m)+''.join(path(f'M{x} 82l-13 68',s=c,w=8) for x in range(57,200,26))
 if n=='envelope':return S('M22 62l194-6 5 146-196 7Z',c)+L('M23 65l96 83 97-89M27 207l69-78m123 72-77-74')+group(shape('heart',p),91,121,.25)
 if n=='camera':return S('M26 77l42-2 12-25 63-1 15 25 54 3-1 122-188 3Z',b)+circle(118,137,48,c,i,3)+circle(118,137,33,a,i,3)+circle(118,137,17,i)+circle(108,125,7,c)+S('M169 91l25 1-1 17-25-1Z',m)+L('M38 97l-3 87',1.5)
 if n=='headphones':return L('M45 137V95Q44 19 121 25q79 4 75 76l-1 39',13)+path('M47 105q-7-69 72-71 69 2 68 70',s=a,w=9)+S('M29 123q22-15 38 0l2 67q-20 16-37-1Z',b)+S('M176 123q22-15 38 0l-1 67q-20 16-37-1Z',b)+L('M192 199q2 30-36 22',3)
 if n=='laptop':return S('M45 35l153 5-3 115-152 2Z',a)+S('M58 49l126 3-2 90-125 1Z',c)+S('M43 157l152-2 30 51-210 2Z',b)+L('M30 215l181-1M62 173h113m-121 13h133m-87 10h35',2)+group(shape('heart',p),92,68,.27)
 if n=='kite':return S('M111 18l89 76-67 90-83-72Z',m)+S('M111 18l22 166-83-72Z',b)+L('M50 112l150-18M134 183q-38 7-13 28t-23 19',2)+path('M122 209l-14-13 1 24Z',a)+path('M113 229l17-10-2 20Z',a)
 if n=='balloon':return S('M119 18q62-4 68 61 3 59-61 92l-13-1Q47 137 51 73q6-59 68-55Z',a)+S('M113 170l-7 16 27-1-7-14Z',a)+L('M119 187q-23 18 2 28t-9 18',2)+path('M73 63q8-23 27-26',s=c,w=5)
 if n=='bread':return S('M41 91q1-51 53-47 32-30 60-2 49-2 49 49l-9 109-149 4Z',m)+S('M57 94q-6-33 41-33 33-20 53 0 36-1 36 33l-9 91-116 3Z',c)+L('M85 78l-11 36m49-40-8 37m45-33-9 35',2)
 if n=='fruit':return S('M118 86q-33-44-73-13-49 50 17 130 29 20 55 4 47 28 76-24 38-64-2-104-31-26-73 7Z',a)+L('M119 86q-13-38 8-57',5)+S('M128 55q5-41 51-24-10 30-51 24Z',g)+path('M56 104q-15 29 6 55',s=c,w=5)
 if n=='vase':return S('M92 89l47-1-2 31q54 26 51 72-45 33-127 1-9-43 34-70Z',b)+L('M117 94q-14-61-42-76m42 77q11-40 55-68',3)+S('M77 47q-35 3-38-32 32-3 38 32Z',g)+S('M148 50q8-33 45-21-14 28-45 21Z',m)+L('M81 144q47 16 86-1m-97 25q58 16 110-2',2)
 if n=='lamp':return S('M79 26l83 5 39 99-161 3Z',m)+L('M121 134l-2 67',5)+S('M70 213q50-24 102-2l4 14-110 1Z',b)+L('M159 136l-1 25',2)+circle(158,165,5,a)+L('M84 42l-26 74m99-71 22 72',1.5)
 if n=='book':return S('M119 68Q75 31 20 48l5 139q56-15 95 24 38-36 99-24l-1-143q-58-9-99 24Z',c)+L('M120 69l1 141M35 74q41-7 69 17m-67 6q38-4 68 17m-68 6q38-4 68 17m35-44q29-23 62-15m-61 36q29-19 61-17m-61 36q29-19 60-15',2)+S('M171 49l17-4-1 77-11-8-8 9Z',a)
 if n=='glasses':return L('M18 92q33-10 83-2m40 0q43-9 80 0M99 100q21-15 43 1',5)+S('M22 94l76 1q7 67-36 68-39-2-40-69Z',b)+S('M142 94l76-1q-1 67-41 69-43-1-35-68Z',b)+path('M38 108l23 29m99-30 23 29',s=c,w=4)
 if n=='teapot':return S('M75 84q43-26 88 0 36 47 12 108-61 20-115-1-20-48 15-107Z',m)+S('M67 103L22 80q9 58 39 78Z',b)+L('M174 102q66-22 43 40-9 20-35 18',8)+S('M70 82q48-29 96-1Z',a)+circle(119,58,10,a,i,3)+group(shape('flower',p),91,118,.28)
 if n=='sneaker':return S('M36 69l54-6q-2 45 38 47l70 35q31 7 25 37l-201 7Z',b)+S('M23 177l199-6 2 29-201 6Z',c)+L('M87 102l37 18m-22-7 33 21m-18-13 31 19M34 189l176-5',2)+S('M160 141q26-23 46 9l8 17-50 3Z',a)
 if n=='eyes':return S('M77 32q-44-7-47 83-2 91 46 91 46-1 44-86 2-85-43-88Z',c)+S('M162 30q-43-3-44 86 0 89 43 89 49-5 48-87-2-84-47-88Z',c)+path('M77 68q-24 0-23 53 0 58 25 58 26-3 24-58-1-53-26-53Z',i)+path('M162 65q-23 0-24 57 1 56 26 55 25-1 24-57-2-56-26-55Z',i)+circle(86,92,9,c)+circle(171,91,9,c)
 if n=='heart':return S('M120 62Q71 0 30 51-23 76 90 165l30 24 31-25Q270 82 207 42 162 3 120 62Z',a)+path('M49 64q17-26 39-7',s=c,w=5)
 if n=='star':return S('M119 20l28 67 73 4-57 46 19 77-64-43-65 43 21-75-54-48 74-5Z',m)+L('M106 117l1 8m27-9v8m-28 17q15 14 30-1',3)
 if n=='sun':return S('M122 57q65 0 63 65 3 63-64 63-64 0-66-62 0-65 67-66Z',m)+''.join(path('M120 20l2 20',s=i,w=3).replace('<path ',f'<path transform="rotate({k*30} 120 120)" ') for k in range(12))+L('M98 111v9m44-9v9m-43 24q22 16 44-2',3)
 if n=='cloud':return S('M48 167q-51-2-28-49 9-17 30-15-3-65 57-60 40 3 43 49 52-20 66 23 27 50-28 54Z',c)+L('M95 125v8m43-8v8m-41 13q21 16 42-1',3)
 if n=='rainbow':return path('M33 197q-16-154 89-153 102-2 85 155',s=a,w=29)+path('M59 197q-12-125 64-125 73 0 58 126',s=m,w=22)+path('M84 197q-10-96 40-97 47-1 34 98',s=b,w=22)+L('M18 198Q2 23 122 29q124-7 100 169',2)
 if n=='speech':return S('M45 37q162-28 172 63 1 56-90 62l-54 46 9-49q-86-8-63-78 6-25 26-44Z',b)+L('M59 85l108-6m-106 31 84-4',3)
 if n=='arrow':return L('M25 184q-22-85 64-79 81 11 113-58m-53 11 57-18-3 62',7)
 if n=='flower':return S('M118 74Q78 0 59 43q-19 34 18 58-77-20-64 25 9 29 62 18-47 63-6 72 38 9 48-47 20 74 56 45 19-25-14-63 76 22 72-20-6-34-60-23 45-62 9-77-38-15-62 43Z',a)+circle(121,124,31,m,i,3)+L('M110 118v5m22-5v5m-23 14q12 7 23-2',2)
 if n=='leaf':return S('M39 203Q-4 74 194 22q38 150-155 181Z',g)+L('M41 200Q100 110 180 43M78 151l-8-53m39 12 44 5m-43-6-3-36',2)
 if n=='squiggle':return path('M22 55q83-44 81 15-7 37-53 45-48 27-12 58 35 13 70-39 49-75 79-23 11 30-26 56-19 33 58 38',s=a,w=7)
 return S('M38 44l32 10 31-17 31 14 32-11 24 18 22 23-10 32 13 27-22 25-5 27-39-3-27 17-30-17-36 8-19-25-19-25 14-27-8-27Z',c)+L('M64 90l107-4m-109 26 102 1m-89 25 68-1',2)

def person(n,p):
 i,c,a,b,m,g=[p[k] for k in ['ink','cream','accent','blue','muted','green']]
 S=lambda d,f:sketch(d,f,p,2.2)
 L=lambda d,w=2:line(d,p,w)
 skin={'reader':'#C98965','painter':'#E7B28B','gardener':'#946546','walker':'#DDA27C','cyclist':'#A67452','barista':'#74503D'}[n]
 if n=='cyclist':
  return circle(50,184,38,'none',i,3)+circle(188,184,38,'none',i,3)+L('M50 184l42-65 31 65H50m73 0 43-67 22 67M91 119h75m-13-18 13 16',3)+S('M113 95l32 28-29 49-18-4 18-42-31-17Z',b)+L('M116 172l-7 16h18',5)+S('M94 52q38-13 49 29l-31 34-35-20Z',a)+S('M121 67l31 33 29 6-2 9-38-6-35-28Z',skin)+S('M113 21q22-10 30 10 1 27-20 27-20-6-10-37Z',skin)+S('M108 31q-1-23 27-19l14 14Z',m)+circle(136,33,2,i)
 hair=S('M92 40q-10-39 30-32 33 3 27 38l-19 16-30-8Z',i)
 head=S('M99 26q15-14 35 1l2 29q-13 20-32 0Z',skin)+circle(112,40,1.8,i)+circle(129,39,1.8,i)+L('M117 51q5 3 9-1',1.3)
 torso=S('M89 74q31-17 62 0l12 69-82 2Z',{'reader':b,'painter':m,'gardener':g,'walker':a,'barista':c}[n])
 legs=S('M84 144l75-1-8 66-17 1-7-49-18 47-21-2Z',b if n!='reader' else a)+L('M88 209l-8 12h26m28-9 1 10h24',6)
 if n=='reader':
  return hair+head+torso+legs+S('M90 83l-25 41 29 20 9-11-19-14 23-24Z',skin)+S('M145 83l29 40-29 23-9-12 20-16-25-22Z',skin)+S('M80 104l40 10 38-14-9 53-28 11-33-13Z',c)+L('M120 115l1 49m-28-44 17 5m20-2 17-5m-52 16 14 4m21-2 14-5',1.5)
 if n=='painter':return hair+head+torso+legs+S('M90 82l-30 32 11 39 12-4-6-29 28-26Z',skin)+S('M143 80l32 21 25-32 10 8-29 42-47-26Z',skin)+group(shape('palette',p),42,128,.28,-10)+L('M202 77l11-40',5)+path('M211 41l5-12',s=a,w=7)+L('M104 85l-8 48m39-49 10 48',1.5)
 if n=='gardener':return S('M78 27q38-24 83-1l2 10-87 1Z',m)+head+torso+legs+S('M88 82l-28 43 26 20 9-11-17-12 27-29Z',skin)+S('M147 82l31 46-26 20-10-12 20-13-29-29Z',skin)+group(shape('plant',p),87,96,.31)+L('M104 76l-7 65m39-65 9 64m-43-19 35-1',1.5)
 if n=='walker':return hair+head+S('M86 74l-33-29-15-26-12 7 14 33 43 43Z',skin)+torso+S('M147 79l32 49-12 7-37-40Z',skin)+S('M84 143l75 1-16 37 22 24-13 12-38-31 9-29-21 28-29 33-16-12 29-37Z',b)+L('M58 208l-11 12 25 5m82-10 15 12 12-7',6)+group(shape('tote',p),149,124,.27)
 return hair+head+torso+legs+S('M98 72l39-1 19 75-65 1Z',g)+S('M89 83l-27 39 22 23 10-10-14-15 25-26Z',skin)+S('M149 84l30 23 22-10 7 13-33 16-41-29Z',skin)+group(shape('mug',p),180,74,.18)+L('M107 115h31v20h-31Z',1.5)

def put(n,p,x,y,size=240,a=0):return group(shape(n,p),x,y,size/240,a)
SCENES=[('sticker-club','Sticker Club'),('sketchbook','Sketchbook Stories'),('everyday','Everyday Characters'),('blue-ink','Blue Ink Journal'),('little-shop','Little Local Shop'),('garden-party','Garden Party')]
def scene(n,p):
 layouts={
 'sticker-club':[('eyes',65,45,290,-9),('speech',420,40,280,10),('heart',610,280,225,11),('rainbow',60,310,240,-8),('star',310,315,210,9),('flower',720,80,150,5)],
 'sketchbook':[('notebook',170,30,450,-7),('pencil',530,60,290,3),('mug',590,300,240,10),('tape',50,60,180,-9),('glasses',60,362,245,10)],
 'everyday':[('reader',65,55,470,-3),('painter',420,60,460,0),('sun',770,5,115,0),('plant',15,350,180,0),('star',375,10,125,-12)],
 'blue-ink':[('camera',60,60,345,-8),('book',330,245,360,9),('envelope',560,40,255,13),('glasses',65,350,235,10),('pencil',680,300,200,0)],
 'little-shop':[('barista',45,40,485,0),('tote',500,260,300,-8),('gift',485,35,260,9),('heart',700,45,160,8),('bread',700,340,170,4)],
 'garden-party':[('gardener',50,60,470,0),('walker',420,80,430,0),('kite',620,0,190,6),('flower',5,350,180,-10),('sun',330,10,155,0)]}
 return ''.join(put(k,p,x,y,z,a) for k,x,y,z,a in layouts[n])
