"""Art-directed compositions v2: distinct layout, framing and clusters per style."""
import base64
from pathlib import Path
import typography

def setup(api):
 global text, placed, svg, bg, hand
 text,placed,svg,bg=api
 hand=''

def rect(x,y,w,h,fill,stroke='none',sw=3,r=0):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def rotate(body,a,x=540,y=960):return f'<g transform="rotate({a} {x} {y})">{body}</g>'
def label(x,y,s,p,w=260):
 return rect(x,y,w,49,p['ink'])+text(x+17,y+33,s,22,p['paper'])
def cluster(style,p):
 if style.startswith('sessions-'):
  return sessions_cluster(p)
 layouts={
 'notebook':[('notebook',70,48,220,-12),('pencil',240,60,180,27),('paperclip',20,25,95,-12),('star',325,10,90,14),('underline',160,210,190,0)],
 'varsity':[('shield',125,10,240,0),('pennant',15,35,170,-18),('medal',320,90,125,20),('star',54,236,70,-10),('star',339,15,65,10)],
 'scrapbook':[('photo-frame',92,10,250,-9),('flower',285,133,150,18),('leaf',10,144,150,-23),('tape',160,0,150,-7),('heart',338,20,80,15)],
 'chalk':[('atom',110,24,245,0),('planet',0,4,135,-13),('sparkles',320,126,100,0),('arrow-curve',12,155,120,-20)],
 'zine':[('burst',93,10,260,9),('lightning',290,90,160,18),('ticket',3,151,190,-17),('cross',29,5,80,0)],
 'pop':[('speech',79,54,260,-7),('smiley',236,7,170,15),('rainbow',4,150,180,-18),('sparkles',356,139,90,0),('heart',56,2,100,-15)],
 }
 return ''.join(placed(n,p,x,y,z,a) for n,x,y,z,a in layouts[style])
def deco(style,p,x,y,scale=1):return f'<g transform="translate({x} {y}) scale({scale})">{cluster(style,p)}</g>'
def content(kind,p,x,y,w=760,mode='paper'):
 ink=p['ink']; a=p['accent']; s=''
 rows={'hook':[('CÂU CẦN SỬA / SAI','I very like it.'),('SAY THIS / ĐÚNG','I really like it.')], 'lesson':[('01 / DANH TỪ','I like music.'),('02 / V-ING','I like reading.')], 'quiz':[('A / LỰA CHỌN 01','I very like it.'),('B / LỰA CHỌN 02','I really like it.')]}
 for i,(cap,line) in enumerate(rows[kind]):
  yy=y+i*255
  s+=text(x,yy,cap,23,ink)
  if i==1 and kind=='hook':s+=rect(x-14,yy+25,w,100,a,r=4)
  s+=text(x+6,yy+98,line,66,'#262626' if i==1 and kind=='hook' else ink,800)
  if kind=='hook' and i==0:s+=f'<path d="m{x} {yy+76} {min(w-25,470)} 8" stroke="{p["secondary"]}" stroke-width="6"/>'
  if i==0:s+=f'<path d="M{x} {yy+160}h{w-25}" stroke="{ink}" opacity=".25" stroke-dasharray="7 9" stroke-width="2"/>'
 return s
def footer(p,note,y=1660):
 return text(100,y,note,37,p['ink'],400,family='Hand, sans-serif')+text(100,1775,'ENGLISH ART CLUB',22,p['ink'])+text(940,1775,'VOL. 01 / 2026',20,p['ink'],400,'end')
def poster(st,p,kind):
 if st['id'].startswith('sessions-'):
  return sessions_poster(st,p,kind)
 name=st['id']; ink=p['ink']; paper=p['paper']; b=p['primary']; a=p['accent']; c=p['secondary']
 title={'hook':('ĐỪNG','NÓI SAI.'),'lesson':('HỌC MỘT','NHỚ HAI.'),'quiz':('ĐẾN LƯỢT','BẠN RỒI!')}[kind]
 note={'hook':'Một từ nhỏ. Khác biệt lớn.','lesson':'Ghi vào sổ, dùng ngay hôm nay.','quiz':'Chọn A hay B? Để lại câu trả lời!'}[kind]
 s=hand+bg(name,p)
 if name=='notebook':
  s+=rect(0,0,58,1920,ink)
  s+=''.join(f'<circle cx="88" cy="{y}" r="15" fill="{ink}" opacity=".2"/><path d="M21 {y-9}q78-26 78 10" fill="none" stroke="{ink}" stroke-width="8"/>' for y in range(160,1800,150))
  s+='<g transform="translate(300 -30) scale(.7)">'+rotate(rect(641,72,360,280,a)+text(675,139,'note to self:',31,ink,400,family='Hand')+text(675,191,'Sai một chút,',34,ink,400,family='Hand')+text(675,234,'nhớ lâu hơn!',34,ink,400,family='Hand'),8,800,210)+'</g>'
  s+=label(137,154,'THE STUDY NOTES',p,310)
  s+=text(134,347,title[0],105,ink,900)+text(130,461,title[1],109,ink,900)
  s+=placed('underline',p,138,437,460)+deco(name,p,710,363,.65)
  s+=rotate(rect(145,652,810,720,ink),-3,550,1000)
  s+=rotate(rect(122,625,810,720,'#FFFDF5',ink),-3,550,1000)
  s+=placed('tape',p,393,545,230,2)
  s+=content(kind,p,190,760,675)
  s+=text(190,1268,'KEEP LEARNING, KEEP TRYING',21,ink)
  s+=placed('arrow-curve',p,760,1350,170,35)
  s+=rotate(rect(150,1420,585,130,a)+text(180,1470,'Bạn đã nhớ chưa?' if kind=='quiz' else 'Ghi nhớ nhanh',27,ink)+text(180,1525,{'hook':'really = thật sự / rất','lesson':'like + danh từ hoặc V-ing','quiz':'Thử đọc cả hai câu nhé!'}[kind],36,ink,400,family='Hand'),-3,450,1490)
  s+=footer(p,note)
 elif name=='varsity':
  s+=rect(0,110,1080,465,b)
  s+=f'<path d="M0 535 1080 465v100L0 635Z" fill="{a}"/>'
  s+=text(95,189,'E S T .  2 0 2 6   /   L A N G U A G E  T E A M',22,paper)
  s+=text(90,332,title[0],98,paper,900,family='Georgia, serif')+text(90,454,title[1],108,paper,900,family='Georgia, serif')
  s+=deco(name,p,717,245,.72)
  s+=text(100,684,'PRACTICE MAKES PROGRESS',30,ink)
  s+=rect(90,735,900,690,ink,r=34)+rect(103,748,874,664,paper,ink,3,24)
  s+=rect(125,774,830,70,b,r=10)+text(540,822,'ROUND 01   /   '+{'hook':'THE CORRECTION','lesson':'THE PLAYBOOK','quiz':'YOUR CHALLENGE'}[kind],26,paper,700,'middle')
  s+=content(kind,p,166,927,750)
  s+=f'<path d="M135 1467h810v100H135Z" fill="{a}"/>'
  s+=placed('star',p,155,1474,80)+text(540,1532,'SMALL STEPS. BIG WINS.',32,ink,900,'middle')+placed('star',p,843,1474,80)
  s+=footer(p,note)
 elif name=='scrapbook':
  s+=rotate(rect(-60,300,1200,330,c),-12,540,460)
  s+=rotate(rect(82,125,650,460,'#FFFCF4',ink,2)+text(135,215,'dear future me,',38,ink,400,family='Hand')+text(128,342,title[0],88,ink,900)+text(128,450,title[1],91,ink,900),-5,400,350)
  s+=deco(name,p,666,150,.85)+placed('tape',p,285,49,245,8)
  s+=rotate(rect(149,694,807,740,b),5,550,1050)
  s+=rotate(rect(95,654,830,750,'#FFFCF4',ink,2),-2,500,1020)
  s+=placed('tape',p,85,595,195,-24)+placed('paperclip',p,812,621,110,16)
  s+=content(kind,p,170,795,700)
  s+=text(172,1325,'today’s little discovery',33,ink,400,family='Hand')
  s+=placed('flower',p,778,1310,180,16)+placed('leaf',p,75,1385,170,-25)
  s+=rotate(rect(270,1450,620,120,a)+text(309,1525,'collect moments & new words',36,ink,400,family='Hand'),4,580,1510)
  s+=footer(p,note)
 elif name=='chalk':
  s+=f'<path d="M68 135h944M68 1740h944" stroke="{ink}" stroke-width="3" opacity=".7"/>'
  s+=text(100,205,'AFTER CLASS / BÀI 01',26,ink)
  s+=text(96,347,title[0],101,ink,400,family='Hand')+text(96,466,title[1],119,ink,400,family='Hand')
  s+=deco(name,p,700,235,.7)
  s+=f'<path d="M102 506q400-30 760 0M99 515l760-3" fill="none" stroke="{a}" stroke-width="5"/>'
  s+=text(110,615,'Let’s work it out together.',39,a,400,family='Hand')
  s+=f'<path d="M145 695H98v665h47M930 695h45v665h-45" fill="none" stroke="{ink}" stroke-width="5"/>'
  s+=content(kind,p,172,790,720)
  s+=f'<path d="M176 1210q325-34 695 0v111q-370 22-695-3Z" fill="none" stroke="{a}" stroke-width="3" stroke-dasharray="14 5"/>'
  s+=text(197,1280,{'hook':'WHY?  really nhấn mạnh like.','lesson':'TRY IT!  I like learning English.','quiz':'YOUR TURN!  Câu nào tự nhiên?'}[kind],35,ink,400,family='Hand')
  s+=placed('arrow-curve',p,115,1370,160,10)+text(300,1460,'Hiểu một lần, nhớ lâu hơn.',42,a,400,family='Hand')
  s+=text(300,1520,'Practice > perfection',36,ink,400,family='Hand')
  s+=footer(p,note)+rect(760,1810,130,18,ink,r=5)+rect(912,1810,60,18,a,r=5)
 elif name=='zine':
  s+=label(75,163,'THE SCHOOL PRESS / ISSUE 01',p,560)
  s+=rotate(rect(62,250,725,140,ink)+text(88,361,title[0],102,paper,900),-4,430,330)
  s+=rotate(rect(103,410,855,150,a)+text(128,526,title[1],110,ink,900),3,540,490)
  s+=deco(name,p,742,125,.61)
  s+=text(88,647,'CUT THE NOISE. KEEP THE WORDS.',29,ink)
  s+=rect(85,704,54,743,ink)+text(111,754,'01',24,paper,900,'middle')
  s+=rect(160,708,825,720,paper,ink,4)
  s+=content(kind,p,206,814,700)
  s+=f'<path d="M160 1300h825" stroke="{ink}" stroke-width="3"/>'
  s+=text(206,1369,'NO PERFECT NOTES. JUST PROGRESS.',24,ink)
  s+=rotate(rect(80,1480,740,96,ink)+text(115,1545,'LEARN IT. USE IT. REPEAT.',37,paper,900),-4,450,1530)
  s+=placed('lightning',p,847,1430,140,15)
  s+=''.join(rect(85+i*9,1830,3+(i%3)*2,45,ink) for i in range(36))
  s+=footer(p,note)
 elif name=='pop':
  s+=f'<circle cx="1020" cy="340" r="310" fill="{a}" opacity=".48"/><circle cx="25" cy="1310" r="260" fill="{a}" opacity=".62"/>'
  s+=rotate(rect(77,146,485,62,'#FFFFFF',ink,3,20)+text(105,188,'WELCOME TO THE WORD CLUB',23,ink),-4,300,175)
  s+=deco(name,p,685,220,.78)
  s+=text(101,367,title[0],94,ink,900)+text(95,481,title[1],111,ink,900)
  s+=placed('sparkles',p,65,504,100,-10)
  s+=rect(105,650,855,726,ink,r=48)+rect(88,632,855,726,'#FFFFFF',ink,4,48)
  s+=rect(88,632,855,95,paper,ink,4,44)+text(132,692,'YOUR DAILY ENGLISH BOOST',27,ink)
  s+=content(kind,p,157,818,735)
  s+=text(158,1290,'A little practice goes a long way.',27,ink,400)
  s+=placed('heart',p,801,1295,145,16)
  s+=rect(198,1454,686,122,ink,r=60)+rect(187,1443,686,122,b,ink,4,60)+text(530,1522,{'hook':'SAY IT WITH CONFIDENCE!','lesson':'SAVE YOUR NEW WORDS!','quiz':'A OR B? LET’S GO!'}[kind],32,'#FFFFFF',900,'middle')
  s+=placed('star',p,68,1434,125,-15)+footer(p,note)
 return svg(s,1080,1920)

def sessions_cluster(p):
 """Four-layer collage recipe derived from Art Club Sessions, credited in sources.json."""
 art=Path(__file__).resolve().parent/'artwork/guitar-photocopy.webp'
 data=base64.b64encode(art.read_bytes()).decode()
 s=rotate(rect(66,42,272,270,p['primary']),-5,200,170)
 s+=rotate(rect(230,126,190,188,p['accent']),5,320,220)
 s+=''.join(f'<path d="M{x} 130v175M235 {y}h180" stroke="{p["ink"]}" opacity=".15" stroke-width="1"/>' for x,y in zip(range(240,416,22),range(140,316,22)))
 s+=f'<image href="data:image/webp;base64,{data}" x="115" y="-8" width="235" height="340" preserveAspectRatio="xMidYMid meet" transform="rotate(12 230 165)"/>'
 s+=f'<path d="M55 249C-12 322 457 329 411 241C399 214 352 216 336 221" stroke="{p["ink"]}" fill="none" stroke-width="3.5" stroke-linecap="round"/>'
 return s

def sessions_poster(st,p,kind):
 dark=st['id']=='sessions-night'; ink=p['ink']; paper=p['paper']; cobalt=p['primary']; lilac=p['accent']
 surface='#232A3D' if dark else '#FFFFFF'; line='#414C66' if dark else '#D5DAE6'; soft='#B6BFD5' if dark else '#566078'
 action='#A9BCFF' if dark else '#3457D5'; onaction='#171C2B' if dark else '#FFFFFF'
 s=bg(st['id'],p)
 s+=text(84,124,'art club.',44,ink,800)+text(990,119,'ENGLISH SESSIONS / 01',20,soft,600,'end')
 s+=f'<path d="M84 158h912" stroke="{line}" stroke-width="2"/>'
 s+=text(84,238,{'hook':'MỖI NGÀY MỘT CÁCH NÓI HAY','lesson':'GHI CHÉP SAU GIỜ HỌC','quiz':'MỘT PHÚT THỬ SỨC'}[kind],23,cobalt,700)
 lines={'hook':['Nói tự nhiên,','từng chút một.'],'lesson':['Từ điều đã học,','đến câu bạn nói.'],'quiz':['Bạn đã sẵn sàng','thử lại chưa?']}[kind]
 s+=text(79,362,lines[0],78,ink,800,max_width=900)
 s+=text(79,466,lines[1],78,ink,800,max_width=900)
 s+=text(86,536,'a little practice, every day.',35,soft,500,family='EditorialItalic')
 s+=deco(st['id'],p,332,571,1.45)
 s+=text(84,693,'01',66,cobalt,500,family='Editorial')
 s+=text(87,748,'LEARN.',24,ink,700)+text(87,790,'TRY.',24,ink,700)+text(87,832,'REPEAT.',24,ink,700)
 s+=f'<path d="M85 874h112" stroke="{cobalt}" stroke-width="4"/>'
 s+=rect(84,1080,912,487,surface,line,2,20)
 s+=text(120,1141,{'hook':'THAY MỘT TỪ, CÂU ĐÃ KHÁC','lesson':'HAI CÁCH DÙNG LIKE','quiz':'CHỌN CÂU TỰ NHIÊN HƠN'}[kind],22,soft,700)
 entries={'hook':[('SAI','I very like it.'),('ĐÚNG','I really like it.')],'lesson':[('01','I like music.'),('02','I like reading.')],'quiz':[('A','I very like it.'),('B','I really like it.')]}[kind]
 for i,(tag,phrase) in enumerate(entries):
  y=1250+i*167
  s+=rect(120,y-57,100,69,lilac if i else ('#303F70' if dark else '#DDE5FF'),r=8)
  s+=text(170,y-12,tag,24,'#20263A' if i else ink,700,'middle')
  s+=text(252,y,phrase,55,ink,700,max_width=688)
  if kind=='hook' and i==0:s+=f'<path d="M250 {y-18}h425" stroke="{soft}" stroke-width="3"/>'
  if i==0:s+=f'<path d="M120 {y+67}h834" stroke="{line}" stroke-width="2"/>'
 s+=text(122,1520,{'hook':'really = thật sự / rất','lesson':'like + danh từ hoặc động từ thêm -ing','quiz':'Đọc cả hai câu trước khi chọn nhé.'}[kind],27,soft,400,max_width=820)
 s+=rect(84,1612,912,102,action,r=14)+text(520,1677,{'hook':'Lưu lại cách nói này','lesson':'Đặt một câu của bạn','quiz':'Bình luận A hoặc B'}[kind],31,onaction,700,'middle')
 s+=f'<path d="M908 1662h32m-13-13 13 13-13 13" stroke="{onaction}" stroke-width="3" fill="none"/>'
 s+=text(84,1788,'ART CLUB SESSIONS',20,soft,700)+text(992,1788,'NIGHT EDITION' if dark else 'COBALT EDITION',20,soft,400,'end')
 return svg(s,1080,1920)
