from pathlib import Path
import json, html
import typography as ty
from art import *
ROOT=Path(__file__).resolve().parent
PALETTES=[
 ('heritage','Heritage Red','#F2E4C7','#302E2A','#AB4837','#608B91','#BAA679'),
 ('ocean','Atlantic Blue','#F1EAD8','#203C4D','#AD654D','#5A829A','#ACBCBD'),
 ('diner','Diner Mint','#F8ECD4','#283E37','#B45542','#7B9E8A','#C7BA8F'),
 ('mustard','Golden Hour','#F4E5C5','#443B2D','#B88331','#597B7A','#C6AF80'),
 ('rose','Faded Rose','#F3E7DE','#503B3E','#AD7476','#718589','#C5AEA5'),
 ('sepia','Sepia Archive','#EFE0C4','#44372B','#936141','#938D69','#BBA380'),
 ('ink','Midnight Print','#E7E3D5','#263444','#9E5945','#647B90','#A7A394'),
 ('olive','Olive Press','#EEE8D0','#333E32','#A76842','#7F916C','#BBB98C'),
 ('cocoa','Cocoa & Cream','#F4E5D3','#48342D','#A56D54','#7D8D84','#B9A18B'),
 ('peach','Peach Postcard','#F7E9D7','#4E4037','#BA7E62','#7E9E9B','#CABA96'),
 ('slate','Slate Cinema','#E9E7DC','#303A40','#9D6251','#7A9097','#AFACA0'),
 ('burgundy','Burgundy Club','#F0E3CD','#453236','#8E4850','#6F8C85','#B3A27C')]
P=[dict(zip(['id','name','cream','ink','accent','blue','muted'],p)) for p in PALETTES]
STYLES=[
 dict(id='airwaves',name='Analog Airwaves',palette='heritage',tag='THE LISTENING CLUB',title=['Bật lại','điều hay.'],desc='Nhịp tròn của đĩa than, các dải in màu và cụm radio–cassette chồng lớp. Chữ lớn, bố cục lệch trục.'),
 dict(id='cafe-counter',name='Corner Café',palette='diner',tag='WORDS BREWED DAILY',title=['Một chút chậm,','một câu hay.'],desc='Biển hiệu cà phê cân xứng, khung kép, đường viền ô cờ và tĩnh vật trên quầy. Kem giấy, xanh mint và đỏ gạch.'),
 dict(id='weekend-drive',name='Weekend Drive',palette='ocean',tag='TAKE THE SCENIC ROUTE',title=['Đi một vòng.','Học một điều.'],desc='Áp phích du lịch với mặt trời tia, đường chân trời và xe cổ. Mảng xanh biển lớn tạo chiều sâu cho cảnh.'),
 dict(id='memory-desk',name='Memory Desk',palette='sepia',tag='LETTERS TO TOMORROW',title=['Gửi ngày cũ,','một lời mới.'],desc='Bưu thiếp lệch góc, dấu bưu điện, giấy ghi chú và máy đánh chữ. Phân lớp giấy rõ ràng, sắc nâu sepia tiết chế.'),
 dict(id='picture-house',name='Picture House',palette='ink',tag='THE EVERYDAY PICTURE HOUSE',title=['Một câu nói.','Cả thước phim.'],desc='Khung phim tối, ô vé, tiêu đề sáng và máy ảnh làm điểm nhấn. Kết hợp đường kẻ mảnh và nhịp lỗ phim.'),
 dict(id='printed-garden',name='Heritage Press',palette='olive',tag='A SMALL COLLECTION OF GOOD WORDS',title=['Giữ điều cũ.','Nói điều hay.'],desc='Trang sách in cổ với góc hoa, đường trang trí và huy hiệu trung tâm. Chữ serif, màu rêu và điểm nhấn đồng.')]
def write(f,s):
 q=ROOT/f;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(s,encoding='utf-8')
def svg(s,w=1080,h=1920):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{s}</svg>'
def txt(x,y,s,size,p,serif=False,anchor='start',color=None,width=920):return ty.text(x,y,s,size,color or p['ink'],weight=800,anchor=anchor,family='Editorial' if serif else 'Sans',max_width=width)
def border(p):return rect(30,30,1020,1860,'none',8,p['ink'],3)+rect(43,43,994,1834,'none',4,p['ink'],1)
def small(x,y,s,p,color=None,anchor='start'):return txt(x,y,s,21,p,anchor=anchor,color=color)
def scene_at(n,p,x,y,w):return f'<g transform="translate({x} {y}) scale({w/900})">{scene(n,p)}</g>'
def card(p,kind,y=1250,dark=False):
 i=p['ink'];c=p['cream'];a=p['accent'];s=rect(80,y,920,420,c,3,i,2)
 s+=rect(80,y,920,49,i)+small(104,y+33,{'hook':'01 / MỘT CÂU QUEN, MỘT CÁCH NÓI MỚI','lesson':'02 / GHI CHÚ BỎ TÚI','quiz':'03 / THỬ NHỚ LẠI NHÉ'}[kind],p,c)
 if kind=='hook':
  s+=small(112,y+95,'CÁCH NÓI CẦN SỬA',p)+txt(112,y+165,'I very like it.',55,p,True)+path(f'M110 {y+148}H535',s=a,w=4)
  s+=small(112,y+225,'NÓI TỰ NHIÊN HƠN',p)+rect(106,y+249,868,87,p['muted'])+txt(124,y+311,'I really like it.',55,p)+small(112,y+380,'Một chút thay đổi, lời nói tự nhiên hơn.',p)
 elif kind=='lesson':
  s+=txt(112,y+132,'really + động từ',57,p,True)+small(112,y+191,'Dùng “really” để nhấn mạnh mức độ.',p)
  s+=path(f'M112 {y+218}H966',s=p['muted'],w=2)+txt(112,y+283,'I really enjoy this song.',43,p)+small(112,y+344,'Tôi rất thích bài hát này.',p)
 else:
  s+=txt(112,y+133,'I ___ like this song.',51,p,True)
  for x,label in [(112,'A. very'),(554,'B. really')]:s+=rect(x,y+185,412,86,p['muted'],4)+txt(x+24,y+243,label,40,p)
  s+=small(112,y+336,'Chọn một đáp án, rồi xem phần giải thích.',p)
  s+=small(112,y+383,'Đáp án: B · really đứng trước động từ like.',p)
 return s
def poster(st,p,kind):
 n=st['id'];i=p['ink'];c=p['cream'];a=p['accent'];b=p['blue'];m=p['muted'];title=st['title']
 s=rect(0,0,1080,1920,c)+texture(1080,1920,p,5)
 if n=='airwaves':
  s+=rect(0,0,1080,90,i)+small(70,58,st['tag'],p,c)+small(1000,58,'SIDE A / 01',p,c,'end')
  s+=rect(780,90,300,1100,a)+txt(70,230,title[0],122,p)+txt(70,370,title[1],122,p)
  s+=small(73,435,'GOOD WORDS NEVER GO OUT OF STYLE.',p)
  s+=circle(575,816,366,m)+scene_at(n,p,40,510,980)
  s+=rect(0,1150,1080,53,i)+small(540,1185,'PLAY  /  PAUSE  /  SAY IT AGAIN',p,c,'middle')
 elif n=='cafe-counter':
  s+=border(p)+rect(66,70,948,365,b,105,i,4)+rect(84,88,912,329,'none',90,c,3)
  s+=small(540,139,st['tag'],p,c,'middle')+txt(540,254,title[0],90,p,True,'middle',c)+txt(540,360,title[1],90,p,True,'middle',c)
  s+=small(540,498,'FRESH IDEAS · WARM CONVERSATIONS',p,anchor='middle')
  s+=scene_at(n,p,52,540,976)+rect(64,1121,952,48,i)
  s+=''.join(rect(x,1123,24,22,c)+rect(x+24,1145,24,22,c) for x in range(66,985,48))
 elif n=='weekend-drive':
  s+=rect(0,0,1080,1220,b)+rect(35,35,1010,1148,'none',0,c,2)
  s+=small(75,108,st['tag'],p,c)+txt(75,248,title[0],100,p,True,color=c)+txt(75,365,title[1],100,p,True,color=c)
  s+=path('M0 906Q237 700 520 858T1080 797V1220H0Z',m)+path('M0 1080q350-190 1080-90v230H0Z',i)
  s+=scene_at(n,p,20,505,1040)+path('M80 1159h920',s=c,w=2)+small(540,1201,'COLLECT MOMENTS, COLLECT WORDS.',p,c,'middle')
 elif n=='memory-desk':
  s+=rect(27,27,1026,1866,'none',0,m,12)+small(80,107,st['tag'],p)
  s+=txt(80,248,title[0],99,p,True)+txt(80,365,title[1],99,p,True)
  s+=small(80,430,'FROM THE ARCHIVE / NOTE NO. 004',p)
  s+=f'<g transform="rotate(-4 540 840)">'+rect(75,550,930,595,i)+rect(59,533,930,595,c,0,m,3)+path('M100 1047h825m-825 24h825',s=m,w=2)+'</g>'
  s+=scene_at(n,p,45,528,1000)+circle(909,475,77,'none',a,3)+circle(909,475,65,'none',a,1)+small(909,484,'POST / 04',p,a,'middle')
 elif n=='picture-house':
  s=rect(0,0,1080,1920,i)+texture(1080,1920,p)
  s+=''.join(rect(x,y,22,39,c,3) for x in [20,1038] for y in range(30,1900,68))
  s+=small(540,111,st['tag'],p,c,'middle')+path('M80 153h920',s=m,w=2)
  s+=txt(540,278,title[0],97,p,True,'middle',c)+txt(540,397,title[1],97,p,True,'middle',c)
  s+=rect(81,480,918,666,b,45)+scene_at(n,p,70,514,940)
  s+=small(540,1202,'NOW SHOWING / EVERYDAY ENGLISH / VOL. 05',p,c,'middle')
 else:
  s+=border(p)+path('M80 115h920m-920 17h920',s=i,w=2)+small(540,97,st['tag'],p,anchor='middle')
  s+=txt(540,270,title[0],99,p,True,'middle')+txt(540,392,title[1],99,p,True,'middle')
  s+=small(540,463,'MỘT TRANG NHỎ, MỘT ĐIỀU ĐÁNG NHỚ.',p,anchor='middle')
  s+=scene_at(n,p,40,531,1000)+txt(540,790,'WORDS',63,p,True,'middle')+small(540,839,'WORTH KEEPING',p,anchor='middle')
  s+=path('M80 1178h920',s=i,w=3)
 s+=card(p,kind,1260)
 foot=c if n=='picture-house' else i
 s+=txt(540,1760,'Điều hay luôn đáng để nhắc lại.',30,p,True,'middle',foot)
 s+=path('M80 1804h920',s=foot,w=1)+small(80,1848,'NOSTALGIC / THE WORD ARCHIVE',p,foot)+small(1000,1848,'VOL. 01 / '+st['name'].upper(),p,foot,'end')
 return s

assets=[];comps=[];templates=[]
for p in P:
 for n in NAMES:
  f=f'assets/{p["id"]}/{n}.svg';write(f,svg(shape(n,p),240,240));assets.append(dict(name=n,palette=p['id'],file=f))
 for n,label in SCENES:
  f=f'compositions/{p["id"]}/{n}.svg';write(f,svg(scene(n,p),900,600));comps.append(dict(name=n,label=label,palette=p['id'],file=f))
for st in STYLES:
 p=next(p for p in P if p['id']==st['palette'])
 for kind in ['hook','lesson','quiz']:
  f=f'templates/{st["id"]}-{kind}.svg';write(f,svg(poster(st,p,kind)));templates.append(dict(style=st['id'],kind=kind,file=f))
  ty.EDITABLE=True;write(f'editable/{st["id"]}-{kind}.svg',svg(ty.defs()+poster(st,p,kind)));ty.EDITABLE=False
 write(f'backgrounds/{st["id"]}.svg',svg(rect(0,0,1080,1920,p['cream'])+border(p)+texture(1080,1920,p)+put('floral-corner',p,30,1400,460)+put('sunburst',p,720,40,290)))
write('font-proof.svg',svg(rect(0,0,1400,500,P[0]['cream'])+txt(60,110,'KIỂM TRA TIẾNG VIỆT',58,P[0])+txt(60,240,'Hoài niệm, kỷ niệm, những điều đáng nhớ.',47,P[0],True,width=1280)+txt(60,350,'Ắ Ằ Ẳ Ẵ Ặ · Ế Ề Ể Ễ Ệ · Ố Ồ Ổ Ỗ Ộ · Ư Ừ Ứ Ử Ữ Ự',33,P[0],width=1280),1400,500))
ty.save_audit()
write('manifest.json',json.dumps(dict(styles=STYLES,palettes=P,assets=assets,compositions=comps,templates=templates),ensure_ascii=False,indent=2))
write('sources.json',json.dumps(dict(reference='User supplied nostalgic design reference. Original vector objects and layouts, no logos or reference image pixels copied.',fonts='Bundled Be Vietnam Pro / FretWise Sans and Literata / FretWise Editorial; OFL license files in licenses/.',materials='Paper grain, printed borders and object textures are procedural vector marks.'),indent=2))
cards=''.join(f'<article><a class="poster-link" href="templates/{s["id"]}-hook.svg"><img class="poster" data-style="{s["id"]}" src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"></a><div><small>0{k+1} / PRINT STUDY</small><h3>{s["name"]}</h3><p>{s["desc"]}</p><a class="edit" data-style="{s["id"]}" href="editable/{s["id"]}-hook.svg">SVG sửa chữ ↗</a> · <a class="png" data-style="{s["id"]}" href="png/templates/{s["id"]}-hook.png" download>PNG ↓</a></div></article>' for k,s in enumerate(STYLES))
icons=''.join(f'<a class="asset" data-name="{n}" href="assets/heritage/{n}.svg" download><img src="assets/heritage/{n}.svg" alt="{n}"><span>{n}</span></a>' for n in NAMES)
clusters=''.join(f'<a class="cluster" data-name="{n}" href="compositions/heritage/{n}.svg" download><img src="compositions/heritage/{n}.svg" alt="{label}"><b>{label}</b></a>' for n,label in SCENES)
swatches=''.join(f'<button class="swatch" data-id="{p["id"]}"><span>'+''.join(f'<i style="background:{p[k]}"></i>' for k in ['cream','ink','accent','blue','muted'])+f'</span><b>{p["name"]}</b><small>{p["accent"]} / {p["blue"]}</small></button>' for p in P)
page=(ROOT/'gallery.html').read_text(encoding='utf-8')
for k,v in [('FONTS',ty.css()),('CARDS',cards),('ICONS',icons),('CLUSTERS',clusters),('SWATCHES',swatches),('OPTIONS',''.join(f'<option value="{p["id"]}">{p["name"]}</option>' for p in P)),('CONTACT',''.join(f'<div><img src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"><p>{s["name"]}</p></div>' for s in STYLES))]:page=page.replace('{{'+k+'}}',v)
write('index.html',page)
print(f'Built {len(assets)} assets, {len(comps)} compositions, {len(templates)} templates.')
