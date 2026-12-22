"""Original isometric vector geometry. Orthographic axes: +30°, +150°, -90°."""
import math
from extras import NAMES as EXTRA_NAMES, extra_object, extra_scene

def mix(a,b,t):
 a=a.lstrip('#'); b=b.lstrip('#')
 return '#'+''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}' for i in (0,2,4))
def project(x,y,z):return ((x-y)*math.sqrt(3)/2,(x+y)/2-z)

class Drawing:
 def __init__(self,p,mode='solid'):
  self.p=p;self.mode=mode;self.parts=[];self.points=[]
 def poly(self,pts,color,stroke=None,width=None,opacity=1):
  points=[project(*v) for v in pts]; self.points+=points
  if self.mode=='blueprint':fill='none';stroke=self.p['primary'];width=.9
  else:fill=color;stroke=stroke or (self.p['ink'] if self.mode in ('line','night') else 'none');width=width or (.55 if self.mode=='line' else .35)
  values=' '.join(f'{x:.3f},{y:.3f}' for x,y in points)
  self.parts.append(f'<polygon points="{values}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round" opacity="{opacity}"/>')
 def line(self,pts,color=None,width=1,dash=None,opacity=1):
  points=[project(*v) for v in pts];self.points+=points
  values=' '.join(f'{x:.3f},{y:.3f}' for x,y in points)
  self.parts.append(f'<polyline points="{values}" fill="none" stroke="{color or self.p["ink"]}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round" opacity="{opacity}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
 def box(self,x,y,z,w,d,h,color):
  top=mix(color,'#FFFFFF',.30);left=color;right=mix(color,self.p['ink'],.23)
  self.poly([(x,y+d,z),(x+w,y+d,z),(x+w,y+d,z+h),(x,y+d,z+h)],left)
  self.poly([(x+w,y,z),(x+w,y+d,z),(x+w,y+d,z+h),(x+w,y,z+h)],right)
  self.poly([(x,y,z+h),(x+w,y,z+h),(x+w,y+d,z+h),(x,y+d,z+h)],top)
 def cylinder(self,x,y,z,r,h,color):
  ring=[(x+r*math.cos(i*math.pi/24),y+r*math.sin(i*math.pi/24)) for i in range(49)]
  for i in range(24):
   # Visible semicircle toward the viewer (+x,+y).
   t=-math.pi/4+i*math.pi/24;u=t+math.pi/24
   a=(x+r*math.cos(t),y+r*math.sin(t));b=(x+r*math.cos(u),y+r*math.sin(u))
   self.poly([(*a,z),(*b,z),(*b,z+h),(*a,z+h)],mix(color,self.p['ink'],.10+.20*i/24))
  self.poly([(a,b,z+h) for a,b in ring],mix(color,'#FFFFFF',.25))
 def shadow(self,x,y,w,d,z=0):
  if self.mode=='blueprint':return
  self.poly([(x+13,y+9,z),(x+w+13,y+9,z),(x+w+13,y+d+9,z),(x+13,y+d+9,z)],self.p['ink'],stroke='none',opacity=.07)
 def render(self,w=600,h=480,pad=30):
  xs=[a for a,b in self.points];ys=[b for a,b in self.points]
  lo=min(xs),min(ys);hi=max(xs),max(ys)
  scale=min((w-2*pad)/(hi[0]-lo[0]),(h-2*pad)/(hi[1]-lo[1]))
  tx=(w-(hi[0]-lo[0])*scale)/2-lo[0]*scale;ty=(h-(hi[1]-lo[1])*scale)/2-lo[1]*scale
  return f'<g transform="translate({tx:.4f} {ty:.4f}) scale({scale:.6f})">'+''.join(self.parts)+'</g>'

NAMES=['cube','platform','book','book-stack','notebook','pencil','ruler','monitor','laptop','keyboard','phone','tablet','speaker','desk','chair','shelf','stairs','building','tower','tree','planter','bridge','bar-chart','parcel']
NAMES+=EXTRA_NAMES

def object(d,name,x=0,y=0,z=0):
 p=d.p; b=p['primary'];a=p['accent'];ink=p['ink'];white=p['surface'];muted=p['secondary']
 def box(dx,dy,dz,w,depth,h,c=b):d.box(x+dx,y+dy,z+dz,w,depth,h,c)
 def line(pts,c=ink,width=.7):d.line([(x+i,y+j,z+k) for i,j,k in pts],c,width)
 if name=='cube':box(0,0,0,55,55,55)
 elif name=='platform':box(0,0,0,110,85,12,muted);box(12,12,12,86,61,5,white)
 elif name in ('book','book-stack'):
  for i in range(3 if name=='book-stack' else 1):
   o=4*(i%2);h=i*17;c=[b,a,muted][i]
   box(o,0,h,78,57,3,c);box(o+3,2,h+3,72,53,10,white);box(o,0,h+13,78,57,3,c)
   for dz in (5,8,11):line([(o+4,55,h+dz),(o+74,55,h+dz)],mix(white,ink,.16),.45)
  line([(14,8,h+16.2),(14,48,h+16.2)],white,1)
 elif name=='notebook':
  box(0,0,0,70,90,8,b);box(7,3,8,60,84,2,white)
  for yy in range(14,85,13):line([(-3,yy,10),(12,yy,10)],ink,2)
  for yy in range(20,75,12):line([(23,yy,10.2),(58,yy,10.2)],muted,1)
 elif name=='pencil':
  box(0,0,0,100,10,10,a);box(0,0,0,17,10,10,muted)
  d.poly([(x+100,y,z),(x+100,y+10,z),(x+120,y+5,z+5)],mix(a,white,.65))
  d.poly([(x+100,y+10,z),(x+100,y+10,z+10),(x+120,y+5,z+5)],a)
  d.poly([(x+100,y,z+10),(x+100,y+10,z+10),(x+120,y+5,z+5)],white)
  d.poly([(x+114,y+3.5,z+6.5),(x+114,y+6.5,z+6.5),(x+120,y+5,z+5)],ink)
 elif name=='ruler':
  box(0,0,0,120,25,4,muted)
  for xx in range(8,120,8):line([(xx,0,4.1),(xx,13 if xx%24==0 else 7,4.1)],ink,.8)
 elif name in ('monitor','laptop'):
  if name=='monitor':box(24,18,0,48,38,5,muted);box(42,27,5,10,8,22,ink);bottom=27
  else:box(0,0,0,96,67,5,muted);bottom=5
  box(0,0,bottom,96,6,65,ink)
  d.poly([(x+5,y+6.1,z+bottom+6),(x+91,y+6.1,z+bottom+6),(x+91,y+6.1,z+bottom+60),(x+5,y+6.1,z+bottom+60)],b)
  d.poly([(x+13,y+6.2,z+bottom+15),(x+49,y+6.2,z+bottom+15),(x+49,y+6.2,z+bottom+49),(x+13,y+6.2,z+bottom+49)],white)
  for zz in (22,31,40):line([(58,6.2,bottom+zz),(81,6.2,bottom+zz)],white,2)
  if name=='laptop':
   for yy in (15,24,33):
    for xx in range(10,87,12):box(xx,yy,5,8,6,.8,ink)
   box(34,44,5,28,15,.6,white)
 elif name=='keyboard':
  box(0,0,0,100,42,5,muted)
  for yy in (5,15,25):
   for xx in range(5,96,10):box(xx,yy,5,7,7,1,white)
  box(26,35,5,48,4,1,white)
 elif name in ('phone','tablet'):
  w,h=(38,74) if name=='phone' else (75,100)
  box(0,0,0,w,h,5,ink);box(3,5,5,w-6,h-10,.4,b)
  box(8,15,5.6,w-16,20,.2,white)
  for yy in range(42,h-10,9):line([(8,yy,5.8),(w-8,yy,5.8)],white,1)
 elif name=='speaker':
  box(0,0,0,42,32,68,ink)
  for xx,zz,r in [(21,23,13),(21,52,7)]:
   pts=[(x+xx+r*math.cos(t*math.pi/24),y+32.1,z+zz+r*math.sin(t*math.pi/24)) for t in range(49)]
   d.poly(pts,muted)
 elif name=='desk':
  for xx,yy in [(5,5),(107,5),(5,64),(107,64)]:box(xx,yy,0,6,6,65,muted)
  box(0,0,65,120,76,8,white);box(80,12,39,30,52,24,b)
  line([(85,64.1,51),(104,64.1,51)],white,2)
 elif name=='chair':
  for xx,yy in [(5,5),(40,5),(5,42),(40,42)]:box(xx,yy,0,5,5,43,muted)
  box(0,0,43,50,53,6,b);box(0,0,49,50,6,47,b)
 elif name=='shelf':
  box(0,0,0,5,34,100,muted);box(95,0,0,5,34,100,muted)
  for zz in (0,46,95):box(0,0,zz,100,34,5,white)
  for i in range(7):box(10+i*10,5,51,7,23,28+(i%3)*5,[b,a,muted][i%3])
  box(15,5,5,65,25,18,b)
 elif name=='stairs':
  for i in range(5):box(i*18,0,0,18,56,(i+1)*15,[muted,muted,b,b,b][i])
 elif name in ('building','tower'):
  ht=130 if name=='tower' else 72;w=53 if name=='tower' else 90
  box(0,0,0,w,55,ht,white);box(-3,-3,ht,w+6,61,6,b)
  for zz in range(15,ht-10,24):
   for xx in range(10,w-8,20):d.poly([(x+xx,y+55.1,z+zz),(x+xx+10,y+55.1,z+zz),(x+xx+10,y+55.1,z+zz+12),(x+xx,y+55.1,z+zz+12)],b)
   for yy in (12,33):d.poly([(x+w+.1,y+yy,z+zz),(x+w+.1,y+yy+10,z+zz),(x+w+.1,y+yy+10,z+zz+12),(x+w+.1,y+yy,z+zz+12)],muted)
 elif name in ('tree','planter'):
  if name=='planter':box(0,0,0,40,40,28,muted);box(3,3,28,34,34,2,ink);trunk=29
  else:trunk=0
  box(17,17,trunk,7,7,39,mix(a,ink,.3));box(0,0,trunk+30,43,43,28,b);box(7,7,trunk+58,29,29,20,muted)
 elif name=='bridge':
  box(5,0,0,10,42,35,muted);box(105,0,0,10,42,35,muted);box(0,0,35,125,42,6,white)
  for yy in (1,39):
   for xx in range(5,125,20):box(xx,yy,41,2,2,18,b)
   line([(0,yy,60),(125,yy,60)],b,2)
 elif name=='bar-chart':
  box(0,0,0,110,65,5,white)
  for i,ht in enumerate([26,47,75]):box(10+i*32,13,5,22,35,ht,[muted,b,a][i])
 elif name=='parcel':
  box(0,0,0,65,55,48,muted);box(27,0,48,11,55,.5,white)
  d.poly([(x+27,y+55.1,z),(x+38,y+55.1,z),(x+38,y+55.1,z+48),(x+27,y+55.1,z+48)],white)
 else:extra_object(d,name,x,y,z)

def scene(p,style):
 mode={'blueprint':'blueprint','night-lab':'night','campus':'line'}.get(style,'solid');d=Drawing(p,mode)
 if style in ('ocean-desk','pastel-room'):
  d.shadow(0,0,230,210);d.box(0,0,-12,230,210,12,p['secondary'])
  if style=='pastel-room':
   d.box(0,0,0,5,210,150,p['surface']);d.box(0,0,0,230,5,150,p['surface'])
   # Window on the rear wall, inset at z 65..125.
   d.poly([(30,5.1,65),(125,5.1,65),(125,5.1,125),(30,5.1,125)],p['primary'])
   d.line([(78,5.2,65),(78,5.2,125)],p['surface'],3)
  object(d,'shelf',15,10,0);object(d,'desk',73,62,0);object(d,'monitor',83,68,73)
  d.box(148,108,73,34,23,3,p['primary']);d.box(150,110,76,30,19,.5,p['surface'])
  object(d,'chair',113,141,0);object(d,'planter',14,127,0)
 elif style in ('campus','night-lab'):
  d.shadow(0,0,250,230);d.box(0,0,-10,250,230,10,p['surface'])
  d.box(104,0,.1,42,230,1,p['secondary']);d.box(0,140,.1,250,37,1,p['secondary'])
  for yy in range(0,230,22):d.line([(124,yy,2),(124,yy+10,2)],p['surface'],2)
  object(d,'tower',17,15);object(d,'building',153,22);object(d,'tree',187,101)
  object(d,'building',5,173);object(d,'tree',182,179)
  if style=='night-lab':
   for xx,yy in [(89,25),(160,190),(220,136)]:
    d.box(xx,yy,0,2,2,47,p['ink']);d.box(xx-4,yy-4,47,10,10,4,p['accent'])
 elif style=='blueprint':
  d.box(0,0,-7,230,180,7,p['surface'])
  object(d,'desk',20,20);object(d,'monitor',29,25,73);object(d,'chair',70,110);object(d,'shelf',160,10)
  for x in range(0,231,23):d.line([(x,0,-8),(x,180,-8)],p['primary'],.35,opacity=.4)
  for y in range(0,181,18):d.line([(0,y,-8),(230,y,-8)],p['primary'],.35,opacity=.4)
  d.line([(0,205,0),(230,205,0)],p['accent'],1)
  for x in (0,230):d.line([(x,200,-5),(x,210,5)],p['accent'],1)
 elif style=='exploded':
  d.shadow(0,0,150,105)
  for x,y in [(8,8),(142,8),(142,97),(8,97)]:d.line([(x,y,0),(x,y,140)],p['ink'],.7,'3 4',.4)
  for zz,c in [(0,p['secondary']),(42,p['surface']),(78,p['primary'])]:d.box(0,0,zz,150,105,8,c)
  object(d,'laptop',24,15,124)
  object(d,'phone',169,3,35);object(d,'parcel',176,83,0)
 else:extra_scene(d,style)
 return d.render(900,650,35)

def asset(p,name):
 d=Drawing(p);object(d,name);return d.render(480,400,35)
