"""Expansion 02: 24 original objects and six assembled scenes."""
import math

NAMES=['backpack','mug','water-bottle','desk-lamp','clock','calendar','calculator','folder','certificate','trophy','graduation-cap','globe','headphones','microphone','camera','printer','server-rack','router','sofa','round-table','bench','bus','bicycle','kiosk']
SCENES=[('reading-corner','Reading Corner'),('study-cafe','Study Café'),('creator-studio','Creator Studio'),('digital-lab','Digital Lab'),('campus-stop','Campus Stop'),('achievement-island','Achievement Island')]

def extra_object(d,name,x,y,z):
 from geometry import mix
 p=d.p;b=p['primary'];a=p['accent'];ink=p['ink'];white=p['surface'];soft=p['secondary']
 def box(dx,dy,dz,w,depth,h,c=b):d.box(x+dx,y+dy,z+dz,w,depth,h,c)
 def line(points,c=ink,width=1):d.line([(x+i,y+j,z+k) for i,j,k in points],c,width)
 def poly(points,c):d.poly([(x+i,y+j,z+k) for i,j,k in points],c)
 def cyl(dx,dy,dz,r,h,c=b):d.cylinder(x+dx,y+dy,z+dz,r,h,c)
 def disc(cx,yy,cz,r,c):poly([(cx+r*math.cos(t*math.pi/24),yy,cz+r*math.sin(t*math.pi/24)) for t in range(49)],c)
 if name=='backpack':
  line([(12,2,68),(12,-2,91),(49,-2,91),(49,2,68)],ink,5)
  box(0,0,0,64,28,78);box(8,28,6,48,10,31,soft);box(8,28,50,48,1,5,white)
  line([(13,38.2,30),(50,38.2,30)],ink,1.2)
  box(17,29,57,29,1,9,white)
 elif name=='mug':
  # Handle lies on the vertical x/z plane and is partly hidden by the body.
  pts=[(30+18*math.cos(t*math.pi/24),20,25+18*math.sin(t*math.pi/24)) for t in range(49)]
  line(pts,b,7);cyl(10,20,0,23,48,b);cyl(10,20,48,19,.4,ink)
  cyl(10,20,48.5,15,.2,mix(a,ink,.4))
 elif name=='water-bottle':
  cyl(20,20,0,21,23,soft);cyl(20,20,23,21,23,white);cyl(20,20,46,21,18,soft)
  cyl(20,20,64,15,16,b);cyl(20,20,80,17,8,ink)
 elif name=='desk-lamp':
  cyl(30,30,0,29,6,soft)
  line([(30,30,7),(30,30,65),(66,30,95)],ink,6)
  cyl(67,30,84,23,14,b);cyl(67,30,83,19,1,white)
 elif name=='clock':
  box(0,0,0,72,15,72,soft);disc(36,15.1,37,30,white)
  for i in range(12):
   t=i*math.pi/6;line([(36+24*math.sin(t),15.3,37+24*math.cos(t)),(36+27*math.sin(t),15.3,37+27*math.cos(t))],ink,1.2)
  line([(36,15.5,57),(36,15.5,37),(50,15.5,29)],b,2.5)
 elif name=='calendar':
  box(0,0,0,80,28,4,soft);box(0,5,4,80,5,86,white);box(0,10,67,80,1,23,b)
  for xx in (15,65):line([(xx,4,83),(xx,4,98),(xx,12,98),(xx,12,82)],ink,3)
  for row in range(3):
   for col in range(5):box(9+col*13,10.3,16+row*15,8,1,8,a if (row,col)==(1,2) else soft)
 elif name=='calculator':
  box(0,0,0,58,91,7,soft);box(7,6,7,44,23,1,ink);box(10,9,8,38,17,.3,white)
  for yy in range(37,83,14):
   for xx in (7,22,37):box(xx,yy,7,11,10,2,b if xx==37 else white)
 elif name=='folder':
  box(0,0,0,91,64,4,soft);box(5,4,4,81,54,4,white);box(0,0,8,91,64,2,b);box(5,-9,8,31,9,2,b)
  box(16,22,10,56,16,.2,white)
 elif name=='certificate':
  box(0,0,0,92,69,2,white)
  line([(5,5,2.1),(87,5,2.1),(87,64,2.1),(5,64,2.1),(5,5,2.1)],b,1.3)
  for yy,w in [(16,49),(26,65),(35,57)]:line([(14,yy,2.2),(14+w,yy,2.2)],soft,1.8)
  cyl(65,51,2,9,1,b)
 elif name=='trophy':
  box(5,5,0,60,42,9,ink);box(14,12,9,42,28,9,soft);cyl(35,26,18,6,27,a)
  for cx in (12,58):line([(cx,26,65),(cx-10 if cx==12 else cx+10,26,65),(cx-10 if cx==12 else cx+10,26,45),(35,26,40)],a,4)
  # A faceted cup tapering toward its stem.
  for i in range(24):
   t=-math.pi/4+i*math.pi/24;u=t+math.pi/24
   poly([(35+9*math.cos(t),26+9*math.sin(t),42),(35+9*math.cos(u),26+9*math.sin(u),42),(35+27*math.cos(u),26+27*math.sin(u),76),(35+27*math.cos(t),26+27*math.sin(t),76)],mix(a,ink,.1+i*.008))
  cyl(35,26,76,27,3,a);cyl(35,26,79,23,.3,mix(a,ink,.32))
 elif name=='graduation-cap':
  cyl(40,40,0,26,25,b);box(0,0,25,80,80,4,ink)
  line([(40,40,30),(80,40,30),(80,40,3)],a,2);cyl(80,40,-5,3,9,a)
 elif name=='globe':
  cyl(40,40,0,27,5,soft);box(37,37,5,6,6,23,ink)
  # Sphere tessellation sorted by camera depth (+x,+y,+z).
  faces=[];r=32;cz=59
  def point(lon,lat):return (40+r*math.cos(lat)*math.cos(lon),40+r*math.cos(lat)*math.sin(lon),cz+r*math.sin(lat))
  for j in range(8):
   for i in range(16):
    pts=[point(i*math.pi/8,-math.pi/2+j*math.pi/8),point((i+1)*math.pi/8,-math.pi/2+j*math.pi/8),point((i+1)*math.pi/8,-math.pi/2+(j+1)*math.pi/8),point(i*math.pi/8,-math.pi/2+(j+1)*math.pi/8)]
    color=b if (i*3+j*5)%11<5 else soft
    faces.append((sum(sum(v) for v in pts),pts,mix(color,white,j*.045)))
  for _,pts,c in sorted(faces):poly(pts,c)
  line([(40+38*math.cos(t*math.pi/32),40,59+38*math.sin(t*math.pi/32)) for t in range(65)],ink,2)
 elif name=='headphones':
  line([(42+39*math.cos(t*math.pi/32),14,30+52*math.sin(t*math.pi/32)) for t in range(33)],ink,8)
  box(0,3,0,15,25,39,b);box(70,3,0,15,25,39,b);box(13,5,4,5,21,31,soft);box(67,5,4,5,21,31,soft)
 elif name=='microphone':
  cyl(30,26,0,25,5,ink);box(28,24,5,4,4,34,soft)
  line([(12,26,65),(12,26,33),(48,26,33),(48,26,65)],ink,3)
  cyl(30,26,43,13,43,b)
  for zz in range(55,84,7):line([(19,36,zz),(41,36,zz)],soft,1)
 elif name=='camera':
  box(0,0,0,80,30,49,ink);box(14,5,49,24,18,10,ink);box(63,3,49,10,10,4,a)
  disc(40,30.1,25,21,soft);disc(40,30.3,25,16,b);disc(40,30.5,25,10,ink);disc(36,30.7,29,3,white)
 elif name=='printer':
  box(0,0,0,88,70,38,soft);box(4,4,38,80,45,15,white);box(6,53,22,76,17,16,b)
  box(15,67,12,58,39,2,white);box(15,-12,52,58,53,1,white)
  for yy in (73,80,87):line([(24,yy,14.1),(65,yy,14.1)],soft,.8)
 elif name=='server-rack':
  box(0,0,0,64,42,118,ink)
  for zz in (8,34,60,86):
   box(5,42,zz,54,2,20,soft)
   for xx in (11,17,23,29):line([(xx,44.2,zz+5),(xx,44.2,zz+15)],ink,1)
   box(46,44.1,zz+7,7,.3,6,a)
 elif name=='router':
  for xx in (10,65):box(xx,4,7,3,3,51,ink)
  box(0,0,0,80,44,12,white)
  for xx in (10,19,28):box(xx,44,4,4,.5,3,b)
  for xx in range(18,64,7):line([(xx,9,12.2),(xx,34,12.2)],soft,.8)
 elif name=='sofa':
  for xx,yy in [(9,9),(111,9),(9,55),(111,55)]:box(xx,yy,0,7,7,13,ink)
  box(0,0,13,128,72,19,b);box(0,0,32,128,12,44,b)
  box(0,12,32,12,60,29,b);box(116,12,32,12,60,29,b)
  for xx in (15,65):box(xx,15,32,48,53,10,soft)
 elif name=='round-table':
  cyl(45,45,0,26,5,soft);cyl(45,45,5,7,55,b);cyl(45,45,60,52,6,white)
 elif name=='bench':
  for xx in (12,94):box(xx,6,0,7,36,35,ink)
  for yy in (0,14,28):box(0,yy,35,118,11,5,soft)
  for xx in (12,94):box(xx,1,40,5,5,36,ink)
  for zz in (50,65):box(0,0,zz,118,5,10,b)
 elif name=='bus':
  box(0,0,12,136,52,57,b);box(3,3,69,130,46,5,white)
  for xx in (10,37,64,91):box(xx,52.1,40,21,.5,23,white)
  box(120,52.1,16,12,.5,46,ink)
  for xx in (27,104):disc(xx,53,15,15,ink);disc(xx,53.2,15,7,soft)
  poly([(136.2,5,40),(136.2,47,40),(136.2,47,64),(136.2,5,64)],white)
 elif name=='bicycle':
  for xx in (13,97):
   disc(xx,15,24,24,ink);disc(xx,15.1,24,20,white)
   for angle in range(0,360,45):
    t=angle*math.pi/180;line([(xx,15.2,24),(xx+20*math.cos(t),15.2,24+20*math.sin(t))],soft,.6)
  line([(13,16,24),(43,16,58),(57,16,24),(13,16,24),(83,16,59),(57,16,24)],b,3)
  line([(97,16,24),(81,16,67),(94,16,70)],ink,2.5)
  line([(43,16,58),(40,16,66),(31,16,66),(50,16,66)],ink,3)
 elif name=='kiosk':
  box(0,0,0,94,68,8,soft);box(7,6,8,80,50,66,white);box(2,2,75,90,60,7,b)
  for xx in (8,81):box(xx,6,82,4,4,43,ink)
  box(0,0,125,94,65,7,b);box(12,56.2,24,70,1,37,soft)
  for xx in (16,38,60):box(xx,20,82,15,15,12,a)
 else:raise ValueError('Unknown object '+name)

def extra_scene(d,name):
 from geometry import object, Drawing, project
 p=d.p;d.shadow(0,0,280,225);d.box(0,0,-10,280,225,10,p['secondary'])
 def obj(n,x,y,z=0,scale=1):
  if scale==1:object(d,n,x,y,z);return
  local=Drawing(p,d.mode);object(local,n);px,py=project(x,y,z)
  d.parts.append(f'<g transform="translate({px} {py}) scale({scale})">'+''.join(local.parts)+'</g>')
  d.points.extend((px+sx*scale,py+sy*scale) for sx,sy in local.points)
 if name=='reading-corner':
  obj('shelf',8,6);obj('shelf',117,6);obj('sofa',12,92)
  obj('round-table',160,110);obj('mug',196,143,66,.45);obj('planter',224,12)
 elif name=='study-cafe':
  obj('kiosk',8,8);obj('planter',225,10);obj('round-table',142,74)
  obj('mug',180,110,66,.45);obj('chair',139,171);obj('bench',9,168)
 elif name=='creator-studio':
  obj('desk',77,52);obj('monitor',88,58,73);obj('microphone',82,95,73,.55)
  obj('speaker',201,52);obj('chair',112,144);obj('camera',7,147,0,.65)
 elif name=='digital-lab':
  obj('server-rack',12,12);obj('server-rack',93,12);obj('desk',147,83)
  obj('laptop',158,88,73);obj('router',13,156);obj('chair',174,165)
 elif name=='campus-stop':
  d.box(0,80,.1,280,68,1,p['ink'])
  for xx in range(0,280,29):d.line([(xx,112,2),(xx+14,112,2)],p['surface'],2)
  obj('tree',8,10);obj('bench',71,12);obj('bus',90,91);obj('bicycle',8,194);obj('planter',221,170)
 elif name=='achievement-island':
  d.box(28,15,0,150,112,15,p['surface']);obj('trophy',63,40,15)
  obj('graduation-cap',182,24);obj('certificate',47,153);obj('book-stack',173,151)
 else:raise ValueError('Unknown composition '+name)
