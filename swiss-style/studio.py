"""Swiss / Experimental 02. Twelve independently composed poster systems."""
from itertools import count
import math
import typography as ty
from art import rect,path,circle,group,put
_ids=count()
NEW_NAMES=['moire-dual','rotated-grid','interlace','broken-ring','bar-code','folded-ribbon','cut-disc','diagonal-window','stacked-arcs','offset-cross','corner-field','radial-sector']
NEW_SCENES=[('kinetic-type','Kinetic Repeat'),('vertical-axis','Vertical Manifesto'),('split-spectrum','Chromatic Split'),('concrete-poetry','Concrete Language'),('orbit-index','Orbit Index'),('deconstructed-grid','Grid Disruption')]
DESIGNS=[
 ('type-grid','Typographic Collision','heritage','Ba dòng chữ khổng lồ trên nền đỏ, cột đen sát biên và số lớn. Hình và chữ có trọng lượng ngang nhau.'),
 ('radial-rhythm','Optical Interference','black','Hai trường vòng giao thoa tràn khung, dải chữ đen cắt ngang. Phần thông tin chuyển xuống dưới vùng quang học.'),
 ('diagonal-system','Diagonal Tension','orange','Chữ và dải màu đi theo trục nghiêng. Vùng đọc giữ phương ngang, tạo tương phản rõ giữa chuyển động và thông tin.'),
 ('modular-index','Modular Takeover','yellow','Lưới thành những mảng màu lớn bất đối xứng: số, chữ, mô hình và bài học nằm trong các ô khác tỷ lệ.'),
 ('signal-blue','Blue Frequency','cobalt','Nền cobalt, nhịp chữ lặp và đồ họa sóng kéo tràn cạnh. Một khoảng tối ngang giữ nội dung nổi bật.'),
 ('editorial-ratio','Editorial Cut','forest','Bố cục tạp chí với nhan đề A—Z, cột hẹp, số lớn và khối tối chạy dọc. Mật độ thông tin phân bố lệch.'),
 ('kinetic-type','Kinetic Repeat','ocean','Một từ lặp thành bậc thang thị giác, xen chữ đặc và chữ nhạt. Dải màu đứng tạo lực đối trọng.'),
 ('vertical-axis','Vertical Manifesto','yellow','Tiêu đề xoay 90 độ chiếm một trục dài. Nền đen, màu acid và cột nội dung gọn tạo dáng poster triển lãm.'),
 ('split-spectrum','Chromatic Split','burgundy','Hai nửa hồng–giấy, hình tròn cắt biên và chữ lớn bắc qua ranh giới. Nội dung đi theo các vùng màu tương phản.'),
 ('concrete-poetry','Concrete Language','steel','Bài học nằm phía trên; các từ được sắp thành cấu trúc hình học ở phía dưới. Không dùng khuôn tiêu đề–hình–thẻ.'),
 ('orbit-index','Orbit Index','teal','Vòng quỹ đạo lớn lệch tâm, nhãn chỉ mục và đường dẫn. Các khối số, hình và chữ được đặt ở nhiều tầng tỷ lệ.'),
 ('deconstructed-grid','Grid Disruption','violet','Lưới hiện ra rồi bị ngắt bởi các dải chữ lệch hàng, module màu và khung xoay nhẹ. Căn lề có chủ đích nhưng không đều nhịp.')]
STYLES=[dict(id=n,name=name,palette=pal,title=[],desc=desc) for n,name,pal,desc in DESIGNS]
def clip(s,x=0,y=0,w=1080,h=1920):
 k=f'cut{next(_ids)}';return f'<defs><clipPath id="{k}">{rect(x,y,w,h,"white")}</clipPath></defs><g clip-path="url(#{k})">{s}</g>'
def tx(x,y,s,size,p,color=None,width=960,weight=800):return ty.text(x,y,s,size,color or p['ink'],weight=weight,max_width=width)
def sm(x,y,s,p,color=None,width=950):return tx(x,y,s,22,p,color,width,400)
def line(x,y,w,col,sw=2):return path(f'M{x} {y}h{w}',s=col,w=sw)
def rotate(s,angle,x,y):return f'<g transform="translate({x} {y}) rotate({angle})">{s}</g>'
def optical(p,w=1080,h=900):
 i=p['ink'];return clip(''.join(circle(cx,450,r,'none',i,3) for cx in [240,800] for r in range(20,820,16)),0,0,w,h)
def artwork(n,p):
 i,a,b,m,c=[p[k] for k in ['ink','accent','blue','muted','cream']]
 if n=='moire-dual':return clip(''.join(circle(cx,120,r,'none',i,1.4) for cx in [63,177] for r in range(8,250,8)),15,15,210,210)
 if n=='rotated-grid':return clip(rotate(''.join(path(f'M{q} -80V320M-80 {q}H320',s=i,w=2) for q in range(-80,340,18)),24,0,0),15,15,210,210)
 if n=='interlace':return ''.join(path(f'M20 {q}H220M{q} 20V220',s=a if k%3==0 else i,w=6) for k,q in enumerate(range(30,220,18)))
 if n=='broken-ring':return ''.join(path('M120 25A95 95 0 0 1 215 120',s=a if k==1 else i,w=22).replace('<path ',f'<path transform="rotate({k*100} 120 120)" ') for k in range(3))
 if n=='bar-code':return ''.join(rect(20+k*12,20,3+(k%3)*2,200,a if k%5==0 else i) for k in range(17))
 if n=='folded-ribbon':return path('M20 45H180L75 190H220v30H20L130 75H20Z',a)+path('M130 75l50-30-23 64Z',i)
 if n=='cut-disc':return clip(circle(110,120,104,a)+rect(125,15,105,210,i)+path('M15 215L230 15',s=c,w=28),15,15,210,210)
 if n=='diagonal-window':return clip(''.join(path(f'M-100 {k}l440-160',s=i,w=7) for k in range(30,420,17))+rect(85,75,70,90,a),15,15,210,210)
 if n=='stacked-arcs':return ''.join(path(f'M20 {220-k*22}A100 100 0 0 1 220 {220-k*22}',s=a if k==3 else i,w=4) for k in range(5))
 if n=='offset-cross':return rect(20,88,200,44,a)+rect(107,20,44,200,i)
 if n=='corner-field':return ''.join(path(f'M20 {220-k*14}V{20+k*14}H{220-k*14}',s=a if k==3 else i,w=3) for k in range(8))
 return ''.join(path(f'M120 120L{120+100*math.cos(k*.12)} {120+100*math.sin(k*.12)}',s=a if k%4==0 else i,w=3) for k in range(42))
def newscene(n,p):
 i,a,b,m,c=[p[k] for k in ['ink','accent','blue','muted','cream']]
 if n=='kinetic-type':return ''.join(rect(30+j*180,30+j*105,320,76,[a,i,b,m][j%4]) for j in range(4))
 if n=='vertical-axis':return rect(30,30,230,540,i)+rect(290,30,75,540,a)+group(artwork('bar-code',p),400,45,2.1)
 if n=='split-spectrum':return rect(30,30,420,540,a)+rect(450,30,420,540,m)+circle(450,300,220,i)+path('M450 80A220 220 0 0 1 450 520Z',c)
 if n=='concrete-poetry':return ''.join(rect(50+j*110,40+j*85,720-j*110,52,i if j%2==0 else b) for j in range(6))
 if n=='orbit-index':return clip(''.join(circle(200,300,r,'none',a if k==3 else i,18) for k,r in enumerate(range(40,450,52)))+rect(610,90,230,420,b),0,0,900,600)
 return rect(30,30,540,150,a)+rect(300,210,570,150,i)+rect(100,390,470,180,b)+group(artwork('rotated-grid',p),590,380,.8)
def background(n,p):return rect(0,0,1080,1920,p['cream'])
def export_background(n,p):
 i,a,b,c=[p[k] for k in ['ink','accent','blue','cream']]
 s=rect(0,0,1080,1920,c)
 if n=='type-grid':return rect(0,0,1080,1920,a)+rect(850,0,230,1920,i)
 if n=='radial-rhythm':return s+optical(p)
 if n=='diagonal-system':return s+clip(''.join(path(f'M{-300+k*170} 1100l1100-400',s=a if k%3==0 else i,w=50) for k in range(7)),0,500,1080,650)
 if n=='modular-index':return rect(0,0,1080,1920,i)+rect(0,0,660,505,a)+rect(684,0,396,505,c)+rect(0,529,450,490,c)+rect(474,529,606,490,b)+rect(0,1043,770,688,c)+rect(794,1043,286,688,a)
 if n=='signal-blue':return rect(0,0,1080,1920,b)+clip(''.join(circle(1050,1000,r,'none',c,6) for r in range(45,670,32)),0,850,1080,530)+rect(0,1370,1080,380,i)
 if n=='editorial-ratio':return s+rect(645,820,435,1100,i)
 if n=='kinetic-type':return s+rect(870,0,210,1920,b)
 if n=='vertical-axis':return rect(0,0,1080,1920,i)+rect(330,0,38,1920,a)
 if n=='split-spectrum':return rect(0,0,540,1920,a)+rect(540,0,540,1920,c)+circle(540,770,460,i)
 if n=='concrete-poetry':return s+line(60,680,960,i,4)+path('M60 1750V1000M155 1750V1220M250 1750V1450M345 1750V1620',s=i,w=2)
 if n=='orbit-index':return rect(0,0,1080,1920,i)+clip(''.join(circle(180,1000,r,'none',a if k%3==0 else b,25) for k,r in enumerate(range(80,740,65))),0,480,1080,710)
 return s+''.join(path(f'M{x} 0V1920',s=p['muted'],w=1) for x in range(60,1080,120))+rect(35,180,730,275,i)+rect(340,495,740,275,a)+rect(60,810,730,275,b)
def lesson(p,kind,x,y,w=920,col=None,compact=False):
 fg=col or p['ink'];size=48 if w>750 else 37;step=85 if not compact else 67
 s=sm(x,y,{'hook':'01 / THAY MỘT TỪ','lesson':'02 / HIỂU CẤU TRÚC','quiz':'03 / TỰ KIỂM TRA'}[kind],p,fg,w)
 if kind=='hook':
  s+=tx(x,y+step,'I very like it.',size,p,fg,w,400)+line(x,y+step-15,min(w,350),fg,2)
  s+=tx(x,y+step*2,'I really like it.',size+5,p,fg,w)+sm(x,y+step*2+60,'Really + động từ / Nói tự nhiên hơn.',p,fg,w)
 elif kind=='lesson':s+=tx(x,y+step,'really + động từ',size,p,fg,w)+tx(x,y+step*2,'I really enjoy design.',size-7,p,fg,w,400)+sm(x,y+step*2+60,'Really nhấn mạnh mức độ.',p,fg,w)
 else:s+=tx(x,y+step,'I ___ like this idea.',size,p,fg,w)+tx(x,y+step*2,'A. very    B. really',size-8,p,fg,w,400)+sm(x,y+step*2+60,'Đáp án: B / really + like',p,fg,w)
 return s
def footer(p,idx,col=None):
 c=col or p['ink'];return line(60,1820,960,c,1)+sm(60,1867,'SWISS / EXPERIMENTAL 02',p,c,640)+sm(880,1867,f'{idx:02d} / 12',p,c,140)
def poster(st,p,kind):
 n=st['id'];idx=[s['id'] for s in STYLES].index(n)+1;i,a,b,m,c=[p[k] for k in ['ink','accent','blue','muted','cream']]
 s=background(n,p)
 if n=='type-grid':
  s=rect(0,0,1080,1920,a)+rect(850,0,230,1920,i)
  s+=sm(60,87,'TYPE / FORM / IMPACT',p,c,730)
  for y,t in [(422,'NÓI'),(740,'RÕ.'),(1058,'HƠN.')]:s+=tx(48,y,t,300,p,c,785)
  s+=rotate(tx(0,0,'01 / COLLISION',80,p,c,1100),-90,1005,1300)
  s+=rect(48,1190,755,485,c)+lesson(p,kind,80,1255,690)+sm(60,1784,'Một ý rõ. Một dấu ấn mạnh.',p,c,730)
  s+=line(60,1820,720,c,1)+sm(60,1867,'SWISS / EXPERIMENTAL 02',p,c,700)
 elif n=='radial-rhythm':
  s+=optical(p)+rect(0,386,1080,200,i)+tx(60,533,'NHỊP / Ý',150,p,c,960)
  s+=rect(0,900,1080,1020,c)+sm(60,974,'02 / OPTICAL INTERFERENCE',p)
  s+=tx(60,1170,'Nhiều nhịp.',112,p)+tx(60,1302,'Một ý.',112,p)
  s+=line(60,1395,960,i)+lesson(p,kind,60,1455,920,compact=True)+footer(p,idx)
 elif n=='diagonal-system':
  s+=sm(60,88,'03 / DIRECTION IS A DECISION',p)
  s+=rotate(tx(0,0,'CHUYỂN',149,p,width=890)+tx(0,185,'GÓC NHÌN.',149,p,a,930),-16,62,503)
  s+=clip(''.join(path(f'M{-350+k*160} 1190l1040-360',s=a if k%3==0 else i,w=49) for k in range(7)),0,620,1080,520)
  s+=tx(60,1430,'03',172,p,a,280)+sm(60,1500,'SHIFT / READ',p,width=270)
  s+=lesson(p,kind,390,1290,630)+line(390,1625,630,i)+footer(p,idx)
 elif n=='modular-index':
  s=rect(0,0,1080,1920,i)
  s+=rect(0,0,660,505,a)+tx(50,194,'TỪNG',140,p,i,560)+tx(50,371,'PHẦN.',140,p,i,560)+sm(50,455,'04 / PARTS BECOME A WHOLE',p,i,560)
  s+=rect(684,0,396,505,c)+tx(708,383,'04',255,p,i,340)
  s+=rect(0,529,450,490,c)+group(artwork('cut-disc',p),15,555,1.8)
  s+=rect(474,529,606,490,b)+tx(510,720,'TRỌN',131,p,c,530)+tx(510,883,'Ý.',131,p,c,530)
  s+=rect(0,1043,770,688,c)+lesson(p,kind,60,1130,650)+tx(60,1610,'A / B',103,p,a,650)
  s+=rect(794,1043,286,688,a)+rotate(tx(0,0,'STRUCTURE',95,p,i,570),-90,986,1660)+footer(p,idx,c)
 elif n=='signal-blue':
  s=rect(0,0,1080,1920,b)+sm(60,87,'05 / BLUE FREQUENCY',p,c)
  for k,(y,col) in enumerate([(355,m),(580,c),(805,m)]):s+=tx(50+k*30,y,'RÕ RÀNG',207,p,col,970-k*30)
  s+=clip(''.join(circle(1050,1000,r,'none',c,6) for r in range(45,670,32)),0,850,1080,530)
  s+=rect(0,1370,1080,380,i)+lesson(p,kind,60,1425,960,c,True)+footer(p,idx,c)
 elif n=='editorial-ratio':
  s+=tx(40,396,'A—Z',339,p,width=990)+line(60,458,960,i,6)
  s+=tx(60,617,'Đọc kỹ.',108,p,width=920)+tx(60,748,'Nói hay.',108,p,width=920)
  s+=rect(645,820,435,1100,i)+tx(680,1110,'06',232,p,c,350)+sm(680,1190,'EDITORIAL',p,c,350)+sm(680,1236,'Rõ trong từng câu.',p,c,350)
  s+=group(artwork('corner-field',dict(p,ink=c,accent=a)),675,1335,1.55)
  s+=lesson(p,kind,60,1050,530)+line(60,1420,525,i)+tx(60,1570,'Ít hơn.',78,p,width=520)+tx(60,1673,'Đúng hơn.',78,p,width=520)
  s+=sm(60,1855,'SWISS / EXP. 02 / 06',p,width=530)
 elif n=='kinetic-type':
  s+=rect(870,0,210,1920,b)+sm(60,85,'07 / REPETITION MAKES RHYTHM',p,width=800)
  for x,y,col in [(30,400,i),(160,710,a),(290,1020,i)]:s+=tx(x,y,'NÓI',290,p,col,755-x+30)
  s+=line(60,1120,740,i,6)+tx(60,1240,'VÀ NHỚ.',90,p,width=740)
  s+=lesson(p,kind,60,1380,730,compact=True)+rotate(tx(0,0,'AGAIN / AGAIN',94,p,c,1200),-90,1020,1530)
  s+=line(60,1820,740,i,1)+sm(60,1867,'SWISS / EXPERIMENTAL 02 / 07',p,width=740)
 elif n=='vertical-axis':
  s=rect(0,0,1080,1920,i)+rect(330,0,38,1920,a)
  s+=rotate(tx(0,0,'ĐỌC. HIỂU. NÓI.',203,p,c,1620),-90,257,1780)
  s+=sm(420,89,'08 / VERTICAL MANIFESTO',p,c,600)+tx(411,421,'08',273,p,a,600)
  s+=group(artwork('bar-code',dict(p,ink=c,accent=a)),410,485,2.5)
  s+=lesson(p,kind,420,1240,590,c)+sm(420,1660,'Một trục. Nhiều góc nhìn.',p,c,590)+sm(420,1850,'SWISS / EXPERIMENTAL 02',p,c,590)
 elif n=='split-spectrum':
  s=rect(0,0,540,1920,a)+rect(540,0,540,1920,c)
  s+=sm(60,88,'09 / CHROMATIC SPLIT',p)+tx(60,330,'CÙNG',229,p,width=960)
  s+=clip(circle(540,770,460,i)+path('M540 310A460 460 0 0 1 540 1230Z',b),0,400,1080,850)
  s+=tx(92,775,'MỘT',226,p,c,890)+tx(385,1005,'Ý.',226,p,c,400)
  s+=rect(60,1320,960,410,c)+lesson(p,kind,90,1385,900)+footer(p,idx)
 elif n=='concrete-poetry':
  s+=sm(60,86,'10 / CONCRETE LANGUAGE',p)+tx(60,245,'Ý thành hình.',110,p)
  s+=lesson(p,kind,60,370,850)+line(60,680,960,i,4)
  for x,y,t,sz,col in [(60,920,'RÕ',201,i),(245,1147,'TRONG',157,b),(390,1374,'TỪNG',157,i),(560,1601,'CÂU.',157,a)]:s+=tx(x,y,t,sz,p,col,1020-x)
  s+=path('M60 1750V1000M155 1750V1220M250 1750V1450M345 1750V1620',s=i,w=2)+footer(p,idx)
 elif n=='orbit-index':
  s=rect(0,0,1080,1920,i)+sm(60,86,'11 / ORBIT INDEX',p,c)
  s+=tx(60,250,'Ý tưởng',138,p,c)+tx(60,415,'chuyển động.',138,p,c)
  s+=clip(''.join(circle(180,1000,r,'none',a if k%3==0 else b,25) for k,r in enumerate(range(80,740,65))),0,480,1080,710)
  s+=rect(605,670,415,335,c)+tx(640,913,'11',226,p,i,345)
  s+=lesson(p,kind,60,1320,950,c)+line(60,1660,960,c)+footer(p,idx,c)
 else:
  s+=''.join(path(f'M{x} 0V1920',s=m,w=1) for x in range(60,1080,120))+''.join(path(f'M0 {y}H1080',s=m,w=1) for y in range(60,1920,120))
  s+=sm(60,85,'12 / BREAK THE GRID, KEEP THE IDEA',p)
  s+=rect(35,180,730,275,i)+tx(60,430,'NÓI',236,p,c,680)
  s+=rect(340,495,740,275,a)+tx(369,745,'CHO',236,p,c,680)
  s+=rect(60,810,730,275,b)+tx(85,1060,'RÕ.',236,p,c,680)
  s+=group(artwork('offset-cross',p),835,868,.8)
  s+=rotate(rect(0,0,940,420,c)+path('M0 0H940V420H0Z',s=i,w=3)+lesson(p,kind,30,60,870),-2,60,1250)+footer(p,idx)
 return s
