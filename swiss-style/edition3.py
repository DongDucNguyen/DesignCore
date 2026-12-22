"""Edition 03: form follows meaning. Restrained color and original editorial motifs."""
import math
from itertools import count
from art import rect,path,circle,group
from studio import clip,rotate
import typography as ty
IDS=count()
ROWS=[('heritage','Porcelain / Vermilion','#F5F1E8','#20282A','#AD513D','#365878','#DDD5C7'),('black','Chalk / Graphite','#ECECE6','#1B2022','#7A8680','#606F78','#CDD1CD'),('orange','Linen / Burnt Sienna','#F3EDE3','#302D29','#B45C38','#5E787C','#D8C8B4'),('yellow','Ivory / Brass','#F6F2E6','#282F2E','#A18643','#6C8293','#E2D8BF'),('cobalt','Porcelain / Atlantic','#F1F3EF','#132C43','#A9694B','#2D557E','#BFCFDC'),('forest','Chalk / Evergreen','#F2F2E7','#203D35','#A46A43','#6B8D8D','#CED8C5'),('ocean','Mist / Marine','#EFF3F2','#163746','#AA7056','#466F86','#C7D7DC'),('burgundy','Rose / Espresso','#F2ECE8','#3D3032','#98616B','#77858E','#D9C8C7'),('steel','Silver / Ink','#EFF0EC','#293740','#A56048','#718A97','#CFD7D8'),('olive','Sand / Olive','#F0EDE2','#353A30','#8E7947','#768D88','#D5D2BF'),('violet','Pearl / Aubergine','#F2F0EE','#352F3D','#846C84','#7B8B9A','#D8D1DA'),('teal','Mineral / Petrol','#EEF1EA','#233D40','#A36C4D','#507A7C','#CDDAD3')]
P=[dict(zip(['id','name','cream','ink','accent','blue','muted'],r)) for r in ROWS]
DATA=[
 ('type-grid','Focal Point','heritage','01 / FOCUS','Tiêu điểm: một khối tròn có chiều sâu, dấu đỏ nhỏ và từ khóa đặt đúng tâm. Màu giấy chiếm phần lớn diện tích.'),
 ('radial-rhythm','Paper Architecture','black','02 / SPACE','Những lớp giấy mở dần tạo thành kiến trúc. Ánh sáng và bóng đổ thay thế đường giao thoa dày đặc.'),
 ('diagonal-system','Fold / Reveal','orange','03 / REVEAL','Một mặt giấy gập hé mở màu đất bên dưới. Nội dung trước–sau được đặt ở hai phía của nếp gấp.'),
 ('modular-index','Sentence Anatomy','yellow','04 / STRUCTURE','Câu nói trở thành sơ đồ gồm các thành phần. Đường dẫn, nhãn và tỷ lệ chữ giúp ý nghĩa trở thành đồ họa.'),
 ('signal-blue','Atlantic Window','cobalt','05 / DEPTH','Khung cửa xanh Atlantic, mặt cong sáng và một dải chân trời. Chỉ dùng xanh trên vùng hình chính, không phủ kín mọi phần.'),
 ('editorial-ratio','Quiet Monument','forest','06 / SCALE','Một hình kiến trúc lớn, bóng dài và chú thích như trang tạp chí. Chữ có phân cấp nhưng không tranh giành với hình.'),
 ('kinetic-type','Common Ground','ocean','07 / CONNECTION','Hai dải băng giao nhau thành một điểm chung. Hai màu trầm với lớp trước–sau rõ ràng.'),
 ('vertical-axis','Margin Notes','olive','08 / EDITORIAL','Nhịp trang biên tập: tiêu đề hẹp bên lề, cột đọc lớn và một mẫu vật hình học. Chữ xoay chỉ dùng cho nhãn phụ.'),
 ('split-spectrum','Transparent Thought','burgundy','09 / LAYERS','Các tấm màu trong, viền mảnh và vùng giao nhau tạo chiều sâu. Rose và espresso mềm hơn cặp hồng–tím cũ.'),
 ('concrete-poetry','A Clear Route','steel','10 / DIRECTION','Sơ đồ tuyến đi qua các điểm: ý tưởng, từ khóa, câu nói. Mũi tên và đường dẫn có chức năng, không chỉ trang trí.'),
 ('orbit-index','Night Study','teal','11 / LIGHT','Một vật thể sáng trên nền tối khoáng, cắt sáng có kiểm soát và vùng chữ lớn. Điểm nhấn đồng rất nhỏ.'),
 ('deconstructed-grid','Cut / Compose','violet','12 / COMPOSITION','Giấy cắt, khối chữ và một đường màu duy nhất. Các mảng lệch nhau có quan hệ, tránh cảm giác ghép ngẫu nhiên.')]
STYLES=[dict(id=n,name=na,palette=pa,title=[],desc=de) for n,na,pa,ta,de in DATA]
def t(x,y,s,size,p,col=None,w=920,weight=800):return ty.text(x,y,s,size,col or p['ink'],weight=weight,max_width=w)
def lab(x,y,s,p,col=None,w=920):return t(x,y,s,23,p,col,w,400)
def rule(x,y,w,p,col=None,sw=1):return path(f'M{x} {y}h{w}',s=col or p['ink'],w=sw)
def gradient(stops,radial=False):
 k=f'g3{next(IDS)}';tag='radialGradient' if radial else 'linearGradient';attrs='cx="32%" cy="25%" r="80%"' if radial else 'x1="0" y1="0" x2="1" y2="1"'
 return f'<defs><{tag} id="{k}" {attrs}>'+''.join(f'<stop offset="{o}%" stop-color="{c}"/>' for o,c in stops)+f'</{tag}></defs>',f'url(#{k})'
def disk(x,y,r,p,dark=False):
 defs,paint=gradient([(0,p['cream']),(45,p['muted']),(100,p['blue'])] if not dark else [(0,p['blue']),(60,p['ink']),(100,'#10191D')],True)
 return defs+circle(x+8,y+15,r,p['muted'])+circle(x,y,r,paint)
def ring(x,y,r,inner,paint):
 return f'<path fill="{paint}" fill-rule="evenodd" d="M{x-r} {y}a{r} {r} 0 1 0 {r*2} 0a{r} {r} 0 1 0 {-r*2} 0M{x-inner} {y}a{inner} {inner} 0 1 1 {inner*2} 0a{inner} {inner} 0 1 1 {-inner*2} 0"/>'
def aperture(p,x=450,y=300,r=260):
 defs,paint=gradient([(0,'#FCFBF7'),(42,p['muted']),(100,p['blue'])]);s=defs+circle(x,y,r,p['ink'])
 for k in range(5):
  rr=r-k*35;s+=ring(x-k*4,y-k*7,rr,max(rr-27,20),paint)
 return s+circle(x-21,y-30,57,p['accent'])
def arch(p):
 s='';d,pa=gradient([(0,'#FCFCF8'),(50,p['muted']),(100,p['blue'])]);s+=d
 for j in range(6):
  x=30+j*57;y=30+j*32;w=810-j*114;h=530-j*55
  s+=rect(x+9,y+12,w,h,p['ink'])+rect(x,y,w,h,pa)+rect(x+28,y+28,w-56,h-56,p['cream'])
 return s
def fold(p):
 d,pa=gradient([(0,p['cream']),(60,p['muted']),(100,p['blue'])]);return d+rect(40,30,800,530,p['accent'])+path('M40 30H840V560H520L40 210Z',p['cream'])+path('M40 210L520 560 554 521Z',p['ink'])+path('M40 210L520 560 570 250Z',pa)
def monument(p):
 d,pa=gradient([(0,p['cream']),(100,p['muted'])]);return d+path('M130 460L310 190 840 410 630 560Z',p['muted'])+path('M205 100L480 30 480 440 205 515Z',pa)+path('M480 30L630 150V555L480 440Z',p['blue'])+path('M205 100L480 30 630 150 350 220Z',p['cream'])+path('M350 220v335l-145-40V100Z',p['ink'])
def ribbons(p):
 d,pa=gradient([(0,p['blue']),(50,p['ink']),(100,p['blue'])]);return d+path('M40 95H655a190 190 0 0 1 0 380H40V355H655a70 70 0 0 0 0-140H40Z',pa)+path('M305 20v560h120V20Z',p['accent'])+path('M40 95H655v120H40Z',pa)+path('M305 355h120v120H305Z',p['accent'])
def planes(p):return rect(60,70,490,430,p['muted'])+rect(340,25,470,430,p['accent'])+rect(340,70,210,385,p['ink'])+path('M92 102H580V530H92ZM370 55H840V485H370Z',s=p['ink'],w=2)
def route(p):return path('M50 85H610a100 100 0 0 1 100 100v105a100 100 0 0 1-100 100H280a90 90 0 0 0-90 90v50',s=p['blue'],w=28)+''.join(circle(x,y,25,p['cream'],p['ink'],4) for x,y in [(70,85),(420,85),(710,240),(470,390),(190,500)])+circle(470,390,10,p['accent'])
def specimen(p):return disk(450,300,230,p)+path('M220 300H680',s=p['cream'],w=5)+circle(450,300,79,p['ink'])+circle(450,300,6,p['cream'])
def cutpaper(p):
 d,pa=gradient([(0,p['cream']),(100,p['muted'])]);return d+rect(50,60,540,460,p['ink'])+path('M240 20L840 150 735 570 135 440Z',p['muted'])+path('M220 0L820 130 715 550 115 420Z',pa)+rect(700,150,20,360,p['accent'])+path('M230 100H670V440H230Z',s=p['ink'],w=2)
MOTIFS={'type-grid':aperture,'radial-rhythm':arch,'diagonal-system':fold,'modular-index':route,'signal-blue':specimen,'editorial-ratio':monument,'kinetic-type':ribbons,'vertical-axis':specimen,'split-spectrum':planes,'concrete-poetry':route,'orbit-index':specimen,'deconstructed-grid':cutpaper}
def scene(n,p):return MOTIFS[n](p)
def art(n,p,x,y,w=900):return f'<g transform="translate({x} {y}) scale({w/900})">{scene(n,p)}</g>'
def header(p,idx,dark=False):
 col=p['cream'] if dark else p['ink'];return lab(64,78,'FORM / MEANING',p,col,650)+lab(852,78,f'{idx:02d}—12',p,col,164)+rule(64,108,952,p,col)
def foot(p,idx,dark=False):
 c=p['cream'] if dark else p['ink'];return rule(64,1810,952,p,c)+lab(64,1860,'SWISS STUDIES / EDITION 03',p,c,720)+lab(874,1860,f'STUDY {idx:02d}',p,c,150)
def words(kind):
 return {'hook':('I very like it.','I really like it.','Một từ đúng, câu nói tự nhiên hơn.'),'lesson':('really + động từ','I really enjoy design.','Really dùng để nhấn mạnh mức độ.'),'quiz':('I ___ like this idea.','A. very    B. really','Đáp án B / really đứng trước like.')}[kind]
def reading(p,kind,x,y,w=920,dark=False,large=False):
 c=p['cream'] if dark else p['ink'];one,two,desc=words(kind);s=lab(x,y,{'hook':'01 / TRƯỚC — SAU','lesson':'02 / CẤU TRÚC — VÍ DỤ','quiz':'03 / THỬ MỘT CÂU'}[kind],p,c,w)
 s+=t(x,y+95,one,50 if w>700 else 41,p,c,w,400)
 if kind=='hook':s+=path(f'M{x} {y+79}h{min(w,365)}',s=p['accent'],w=3)
 s+=t(x,y+202,two,64 if large else 55,p,c,w)+lab(x,y+268,desc,p,c,w)
 return s
def background(n,p):
 s=rect(0,0,1080,1920,p['ink'] if n=='orbit-index' else p['cream'])
 if n=='signal-blue':s+=rect(64,420,952,880,p['blue'])
 elif n=='vertical-axis':s+=rect(0,0,290,1920,p['muted'])
 elif n=='editorial-ratio':s+=rect(770,0,310,1920,p['muted'])
 return s
def poster(st,p,kind):
 n=st['id'];idx=[s['id'] for s in STYLES].index(n)+1;i,a,b,m,c=[p[k] for k in ['ink','accent','blue','muted','cream']];s=background(n,p)
 if n=='type-grid':
  s+=header(p,idx)+lab(64,178,'THE ART OF SAYING LESS',p)+t(64,325,'Đúng trọng tâm.',98,p)
  s+=art(n,p,-20,380,1120)+path('M540 1120V1190H1016',s=i,w=1)+lab(770,1174,'01 / FOCAL POINT',p,w=246)
  s+=reading(p,kind,64,1330,952,large=True)+foot(p,idx)
 elif n=='radial-rhythm':
  s+=header(p,idx)+t(64,282,'Khoảng trống',96,p)+t(64,397,'cũng lên tiếng.',96,p)
  s+=art(n,p,24,500,1032)+lab(64,1210,'PAPER / LIGHT / SPACE',p)+lab(700,1210,'Tạo chỗ cho ý nghĩa.',p,w=316)
  s+=rule(64,1260,952,p)+reading(p,kind,64,1340,952)+foot(p,idx)
 elif n=='diagonal-system':
  s+=header(p,idx)+lab(64,180,'A SMALL CHANGE. A DIFFERENT READING.',p)
  s+=t(64,323,'Mở một góc nhìn.',99,p)+art(n,p,15,460,1050)
  s+=t(64,1280,'Trước.',86,p)+t(590,1280,'Sau.',86,p,a,426)
  one,two,desc=words(kind)
  s+=rule(64,1340,425,p)+rule(590,1340,426,p)+t(64,1450,one,49,p,w=425,weight=400)+t(590,1450,two,54,p,w=426)
  s+=path('M516 1338v277',s=m,w=2)+lab(64,1675,desc,p)+foot(p,idx)
 elif n=='modular-index':
  s+=header(p,idx)+t(64,287,'Câu có',126,p)+t(64,432,'cấu trúc.',126,p)
  s+=lab(64,545,'SUBJECT',p)+lab(350,545,'EMPHASIS',p)+lab(755,545,'VERB',p)
  s+=rule(64,580,180,p)+rule(350,580,310,p)+rule(755,580,261,p)
  s+=t(64,782,'I',167,p,w=180)+t(340,782,'really',114,p,b,350)+t(749,782,'like',114,p,w=267)
  s+=path('M155 860v90H505V860M505 950H880v-90M505 950v180',s=i,w=2)+circle(505,950,10,a)
  s+=lab(64,1050,'01 / WHO',p)+lab(745,1050,'03 / ACTION',p,w=270)
  s+=rect(64,1210,952,465,m)+reading(p,kind,100,1285,880,large=True)+foot(p,idx)
 elif n=='signal-blue':
  s+=header(p,idx)+t(64,276,'Một khung nhìn.',95,p)+lab(64,354,'ATLANTIC / A STUDY IN DEPTH',p)
  d,pa=gradient([(0,'#DCE6EC'),(45,m),(100,b)]);s+=d+rect(96,452,888,815,i)+path('M96 1267V452H984V1267Z',pa)
  s+=circle(540,865,300,c)+path('M540 565A300 300 0 0 1 540 1165Z',b)+path('M96 1000H984',s=c,w=2)
  s+=rect(64,1300,952,412,c)+reading(p,kind,64,1370,952)+foot(p,idx)
 elif n=='editorial-ratio':
  s+=header(p,idx)+t(64,300,'Ít mà',123,p,w=800)+t(64,443,'có sức nặng.',123,p,w=925)
  s+=art(n,p,-40,515,1090)+lab(64,1210,'SOLID / VOID',p)+lab(795,1210,'06',p,w=180)
  s+=reading(p,kind,64,1370,650)+rotate(lab(0,0,'MEANING HAS WEIGHT',p,w=520),-90,965,1720)+foot(p,idx)
 elif n=='kinetic-type':
  s+=header(p,idx)+lab(64,183,'DIFFERENT LINES. COMMON GROUND.',p)+t(64,375,'Ý gặp ý.',139,p)
  s+=art(n,p,-20,470,1100)+t(64,1250,'Gặp đúng từ.',83,p)
  s+=reading(p,kind,64,1370,952)+foot(p,idx)
 elif n=='vertical-axis':
  s+=lab(36,80,'08',p,w=220)+rotate(t(0,0,'Ghi chú bên lề.',111,p,w=1500),-90,214,1715)
  s+=lab(350,80,'MARGIN NOTES / FIELD STUDY',p,w=666)+rule(350,110,666,p)
  s+=t(350,293,'Đọc chậm.',88,p,w=666)+t(350,409,'Hiểu sâu.',88,p,w=666)
  s+=art(n,p,325,510,710)+lab(350,1070,'FIG. 08 / ONE THOUGHT AT A TIME',p,w=666)
  s+=reading(p,kind,350,1270,666)+rule(350,1755,666,p)+lab(350,1855,'SWISS STUDIES / EDITION 03',p,w=666)
 elif n=='split-spectrum':
  s+=header(p,idx)+t(64,296,'Nhiều lớp.',111,p)+t(64,426,'Một ý rõ.',111,p)
  s+=art(n,p,-3,510,1080)+path('M448 1100v90H1016',s=i,w=1)+lab(740,1170,'09 / OVERLAP',p,w=270)
  s+=reading(p,kind,64,1350,952)+foot(p,idx)
 elif n=='concrete-poetry':
  s+=header(p,idx)+t(64,295,'Tìm đường',113,p)+t(64,430,'cho ý tưởng.',113,p)
  s+=reading(p,kind,64,590,952)+rule(64,930,952,p)
  s+=art(n,p,40,990,990)+lab(88,1030,'Ý TƯỞNG',p,w=260)+lab(540,1030,'TỪ KHÓA',p,w=300)+lab(580,1550,'CÂU NÓI',p,w=300)+foot(p,idx)
 elif n=='orbit-index':
  s+=header(p,idx,True)+t(64,295,'Rõ hơn',126,p,c)+t(64,443,'trong tĩnh lặng.',126,p,c)
  d,pa=gradient([(0,'#F3F4E9'),(36,m),(76,b),(100,i)],True);s+=d+circle(540,955,340,pa)+path('M200 955A340 340 0 0 0 880 955Z',i)+path('M200 955H880',s=c,w=2)+circle(924,955,12,a)
  s+=lab(64,1250,'LIGHT / SHADOW / CLARITY',p,c)+reading(p,kind,64,1400,952,True)+foot(p,idx,True)
 else:
  s+=header(p,idx)+t(64,289,'Cắt phần thừa.',103,p)+lab(64,375,'KEEP WHAT MATTERS.',p)
  s+=art(n,p,-15,450,1110)+t(288,832,'GIỮ',133,p,w=510)+t(288,990,'Ý.',133,p,w=510)
  s+=rule(64,1265,952,p)+reading(p,kind,64,1360,952)+foot(p,idx)
 return s
