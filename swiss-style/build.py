from pathlib import Path
import json
import typography as ty
from art import *
ROOT=Path(__file__).resolve().parent
ROWS=[('heritage','Swiss Red','#F4F2EA','#151719','#D84432','#6B8799','#D9DAD4'),('ocean','International Blue','#F4F5F0','#142B40','#B84D3E','#225D9B','#CDD9DF'),('cobalt','Cobalt / Paper','#F3F3ED','#172141','#C6503F','#345DC4','#D6DCE9'),('black','Black / White','#F7F7F2','#181A1B','#626569','#92999B','#DFE1DC'),('yellow','Signal Yellow','#F6F2E2','#252820','#B79416','#617C80','#DED8B9'),('orange','Burnt Orange','#F6F0E6','#282B2B','#C7672F','#67838E','#D9D3C7'),('forest','Forest Index','#F0F2E9','#203D35','#B46B45','#4F8378','#CAD7C8'),('burgundy','Burgundy / Grey','#F5F0E9','#342C31','#8F3D4B','#83949C','#DBD4CF'),('steel','Steel / Vermilion','#F0F2EE','#27353D','#BE5946','#6F8D9B','#D0D9D9'),('olive','Olive / Sand','#F1EEDC','#353B2A','#947D37','#7C9690','#D4D1B7'),('violet','Violet Index','#F2F0F5','#302C45','#79568F','#6B86A9','#D8D3E2'),('teal','Teal / Copper','#F0F1E8','#263D40','#AD684D','#3D7D87','#CFDBD6')]
P=[dict(zip(['id','name','cream','ink','accent','blue','muted'],r)) for r in ROWS]
STYLES=[dict(id=n,name=label,palette=pal,title=t,desc=d) for (n,label),pal,t,d in zip(SCENES,['heritage','black','orange','yellow','ocean','forest'],[['Nói rõ.','Hiểu đúng.'],['Nhịp chữ.','Nhịp ý.'],['Chuyển góc.','Rõ nghĩa.'],['Từng phần.','Trọn ý.'],['Ít chữ.','Đủ nghĩa.'],['Đọc kỹ.','Nói hay.']],['Lưới sáu cột, tiêu đề lớn căn trái và dải đỏ lệch trục. Tương phản diện tích tạo sức nặng cho nội dung.','Hệ vòng đồng tâm tạo nhịp thị giác; tiêu đề đặt dưới hình thay vì phía trên. Chỉ dùng sắc đen và xám.','Các dải chéo song song tạo hướng chuyển động. Nội dung học được tổ chức thành cột bên phải với số thứ tự lớn bên trái.','Khối chữ và khối màu xây theo module. Ô số, ô đường kẻ và ô hình học tạo nhịp đặc–rỗng.','Nền xanh biển toàn khổ, hình tròn chia đôi và đường kẻ trắng. Chữ sáng, độ tương phản cao, nhịp bố cục rõ.','Bố cục biên tập chia tỷ lệ bất đối xứng; số lớn, cột thông tin và đường chuẩn căn lề thay cho trang trí.'])]
def write(f,s):
 q=ROOT/f;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(s,encoding='utf-8')
def svg(s,w=1080,h=1920):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{s}</svg>'
def txt(x,y,s,size,p,color=None,weight=800,width=920,anchor='start'):return ty.text(x,y,s,size,color or p['ink'],weight=weight,max_width=width,anchor=anchor)
def small(x,y,s,p,color=None,width=920):return txt(x,y,s,22,p,color,400,width)
def rule(x,y,w,p,color=None,sw=2):return path(f'M{x} {y}h{w}',s=color or p['ink'],w=sw)
def content(p,kind,x,y,w=920,h=370,light=False):
 fg=p['cream'] if light else p['ink'];ac=p['cream'] if light else p['accent'];size=51 if w>800 else 37;s=rule(x,y,w,p,fg)
 s+=small(x,y+38,{'hook':'01 / CHỌN CÁCH NÓI ĐÚNG','lesson':'02 / QUY TẮC & VÍ DỤ','quiz':'03 / KIỂM TRA NHANH'}[kind],p,fg,w)
 if kind=='hook':
  s+=txt(x,y+119,'I very like it.',size,p,fg,400,w)+path(f'M{x} {y+103}h{min(w,405)}',s=ac,w=3)
  s+=txt(x,y+210,'I really like it.',size+5,p,fg,800,w)+small(x,y+275,'Dùng really trước động từ like.',p,fg,w)
 elif kind=='lesson':
  s+=txt(x,y+119,'really + động từ',size,p,fg,800,w)+txt(x,y+211,'I really enjoy design.',size-6,p,fg,400,w)
  s+=small(x,y+275,'Really nhấn mạnh mức độ.',p,fg,w)
 else:
  s+=txt(x,y+119,'I ___ like this idea.',size,p,fg,800,w)+txt(x,y+200,'A. very     B. really',size-9,p,fg,400,w)+small(x,y+275,'Đáp án: B / really + like',p,fg,w)
 s+=rule(x,y+h,w,p,fg,1)
 return s
def background(n,p):
 s=rect(0,0,1080,1920,p['blue'] if n=='signal-blue' else p['cream'])
 if n=='type-grid':s+=rect(870,180,130,900,p['accent'])
 elif n=='editorial-ratio':s+=rect(600,0,480,1920,p['muted'])
 return s
def poster(st,p,kind):
 n=st['id'];i,a,b,m,c=[p[k] for k in ['ink','accent','blue','muted','cream']];s=background(n,p);fg=c if n=='signal-blue' else i
 s+=small(80,83,'WORD STUDIES / INTERNATIONAL TYPE',p,fg)+small(800,83,'SERIES 01—06',p,fg,200)+rule(80,115,920,p,fg)
 title=st['title']
 if n=='type-grid':
  s+=txt(80,318,title[0],151,p,width=760)+txt(80,500,title[1],151,p,width=760)
  s+=small(80,580,'Một ý rõ ràng bắt đầu từ một câu chính xác.',p,width=730)
  s+=put('cross-grid',p,50,645,440)+put('split-disc',p,460,645,410)+rule(80,1140,920,p)
  s+=small(80,1190,'A / TYPOGRAPHY',p)+small(550,1190,'B / CLARITY',p)+content(p,kind,80,1310)
 elif n=='radial-rhythm':
  s+=''.join(circle(500,594,r,'none',i,7 if j%3==0 else 3) for j,r in enumerate(range(35,425,26)))+circle(943,361,35,a)
  s+=txt(80,1170,title[0],112,p)+txt(80,1300,title[1],112,p)+content(p,kind,80,1380,h=330)
 elif n=='diagonal-system':
  s+=txt(80,302,title[0],118,p)+txt(80,442,title[1],118,p)
  s+=''.join(path(f'M{80+k*139} 1070l300-520',s=a if k in [1,2] else i,w=48) for k in range(5))
  s+=txt(80,1450,'03',166,p,a,width=270)+small(80,1520,'DIRECTION',p,width=260)+content(p,kind,395,1230,605,460)
 elif n=='modular-index':
  s+=txt(80,288,title[0],116,p)+txt(80,430,title[1],116,p)
  s+=rect(80,520,445,300,a)+txt(106,755,'04',214,p,c,width=390)+rect(555,520,445,300,i)+put('parallel-lines',dict(p,ink=c),575,540,260)
  s+=put('quarter-circle',p,55,845,360)+rect(555,850,445,300,m)+txt(582,930,'TYPE',64,p)+txt(582,1014,'FORM',64,p)+txt(582,1098,'ORDER',64,p)
  s+=content(p,kind,80,1280,920,400)
 elif n=='signal-blue':
  s+=txt(80,305,title[0],146,p,c)+txt(80,479,title[1],146,p,c)
  s+=circle(355,890,259,c)+path('M355 631A259 259 0 0 1 355 1149Z',i)
  s+=''.join(path(f'M675 {y}h325',s=c,w=3) for y in range(640,1140,24))+content(p,kind,80,1310,920,370,True)
 else:
  s+=txt(80,305,title[0],116,p)+txt(80,445,title[1],116,p)
  s+=txt(62,1003,'06',375,p,a,width=490)+small(80,1090,'EDITORIAL / LANGUAGE',p,width=450)
  s+=txt(640,674,'Rõ.',75,p,width=360)+txt(640,776,'Gọn.',75,p,width=360)+txt(640,878,'Đúng.',75,p,width=360)
  s+=rule(640,931,360,p)+small(640,987,'Một thay đổi nhỏ.',p,width=360)+small(640,1029,'Một câu tốt hơn.',p,width=360)+content(p,kind,80,1280,920,400)
 s+=small(80,1785,'Đọc rõ. Hiểu đúng. Dùng tự nhiên.',p,fg)+rule(80,1817,920,p,fg,1)+small(80,1862,'SWISS STYLE / '+st['name'].upper(),p,fg)+txt(1000,1862,kind.upper(),22,p,fg,400,180,'end')
 return s

from studio import STYLES, NEW_NAMES, NEW_SCENES, artwork, newscene, poster, export_background
base_shape,base_scene=shape,scene
shape=lambda n,p: artwork(n,p) if n in NEW_NAMES else base_shape(n,p)
scene=lambda n,p: newscene(n,p) if n in dict(NEW_SCENES) else base_scene(n,p)
background=export_background
NAMES=NAMES+NEW_NAMES
SCENES=SCENES+NEW_SCENES
for p in P:
 if p['id']=='heritage':p.update(accent='#E43D2C',ink='#141516')
 elif p['id']=='cobalt':p.update(blue='#254EF1',muted='#A3B5FC',ink='#102044')
 elif p['id']=='yellow':p.update(name='Acid / Carbon',accent='#D2EF46',blue='#5C69CF',ink='#171A1B',muted='#E4E8D2')
 elif p['id']=='burgundy':p.update(name='Magenta / Violet',accent='#D45B91',blue='#704C96',ink='#27222A')
from edition3 import STYLES, P, poster, background, scene
SCENES=[(st['id'],st['name']) for st in STYLES]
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
 write(f'backgrounds/{st["id"]}.svg',svg(background(st['id'],p)))
write('font-proof.svg',svg(rect(0,0,1400,500,P[0]['cream'])+txt(60,110,'CHỮ VIỆT / RÕ RÀNG / ĐỦ DẤU',53,P[0],width=1280)+txt(60,240,'Một ý rõ ràng bắt đầu từ một câu chính xác.',43,P[0],weight=400,width=1280)+txt(60,350,'Ắ Ằ Ẳ Ẵ Ặ · Ế Ề Ể Ễ Ệ · Ố Ồ Ổ Ỗ Ộ · Ư Ừ Ứ Ử Ữ Ự',33,P[0],width=1280),1400,500))
ty.save_audit()
write('manifest.json',json.dumps(dict(version=3,edition='Swiss Form / Meaning',styles=STYLES,palettes=P,assets=assets,compositions=comps,templates=templates,grid=dict(canvas=[1080,1920],note='Twelve editorial systems. Restrained palettes, conceptual graphics, larger reading areas.')),ensure_ascii=False,indent=2))
write('sources.json',json.dumps(dict(reference='User supplied Swiss Style description. Original typographic and geometric studies; no historical poster copies.',fonts='Bundled Be Vietnam Pro / FretWise Sans used for all typography, including Vietnamese. OFL notices included. Not Helvetica.',scope='Typography and geometric graphics. This collection does not contain photography.'),indent=2))
cards=''.join(f'<article><a href="templates/{s["id"]}-hook.svg"><img class="poster" data-style="{s["id"]}" src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"></a><div><small>0{k+1} / SYSTEM</small><h3>{s["name"]}</h3><p>{s["desc"]}</p><a class="edit" data-style="{s["id"]}" href="editable/{s["id"]}-hook.svg">SVG sửa chữ ↗</a> · <a class="png" data-style="{s["id"]}" href="png/templates/{s["id"]}-hook.png" download>PNG ↓</a></div></article>' for k,s in enumerate(STYLES))
icons=''.join(f'<a class="asset" data-name="{n}" href="assets/heritage/{n}.svg" download><img src="assets/heritage/{n}.svg" alt="{n}"><span>{n}</span></a>' for n in NAMES)
clusters=''.join(f'<a class="cluster" data-name="{n}" href="compositions/heritage/{n}.svg" download><img src="compositions/heritage/{n}.svg" alt="{label}"><b>{label}</b></a>' for n,label in SCENES)
swatches=''.join(f'<button class="swatch" data-id="{p["id"]}"><span>'+''.join(f'<i style="background:{p[k]}"></i>' for k in ['cream','ink','accent','blue','muted'])+f'</span><b>{p["name"]}</b><small>{p["accent"]} / {p["blue"]}</small></button>' for p in P)
page=(ROOT/'gallery.html').read_text(encoding='utf-8')
for k,v in [('FONTS',ty.css()),('CARDS',cards),('ICONS',icons),('CLUSTERS',clusters),('SWATCHES',swatches),('OPTIONS',''.join(f'<option value="{p["id"]}">{p["name"]}</option>' for p in P)),('CONTACT',''.join(f'<div><img src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"><p>{s["name"]}</p></div>' for s in STYLES))]:page=page.replace('{{'+k+'}}',v)
page=page.replace('SWISS STYLE / 01','SWISS / EXPERIMENTAL 02').replace('<b>06</b>','<b>12</b>').replace('<b>36</b>','<b>48</b>').replace('<b>72</b>','<b>144</b>').replace('<b>18</b>','<b>36</b>')
page=page.replace('sáu hệ bố cục','mười hai hệ bố cục').replace('Sáu hệ bố cục.','Mười hai hướng phá cách.').replace('18 mẫu ·','36 mẫu ·').replace('Lề chuẩn 80 px','Nhiều trục, tỷ lệ và nhịp đọc')
page=page.replace('36 hình × 12 màu = 432','48 hình × 12 màu = 576').replace('6 cấu trúc × 12 màu','12 cấu trúc × 12 màu')
page=page.replace('Less noise.<br><em>More order.</em>','Break rhythm.<br><em>Keep clarity.</em>')
page=page.replace('Chữ trở thành hình. Lưới tạo trật tự. Khoảng trống làm rõ thông điệp. Một bộ thiết kế lấy cảm hứng Swiss Style, với nhịp chữ lớn và cấu trúc bất đối xứng.','Experimental 02: chữ khổng lồ, hướng xoay, trường giao thoa, mảng màu tràn biên và nhịp lặp. 12 hệ bố cục độc lập mở rộng ngôn ngữ Swiss theo hướng thử nghiệm đương đại.')
page=page.replace('Dùng lề 80 px trên khổ 1080 × 1920. Căn các cột chữ và đường kẻ theo cùng trục. Không căn giữa mọi thành phần.','Mỗi bố cục có trục và vùng đọc riêng. Có thể cắt tràn hình trang trí hoặc xoay tiêu đề, nhưng giữ thông tin chính trọn vẹn và không chồng lấn.')
page=page.replace('compositions/heritage/radial-rhythm.svg','compositions/heritage/deconstructed-grid.svg')
page=page.replace('</style>','h1{font-size:clamp(58px,6.4vw,96px)}.grid{gap:32px}.hero{grid-template-columns:1.3fr 1fr}.note{border-top-width:12px}@media(max-width:900px){.hero{grid-template-columns:1fr}}</style>')
page=page.replace('SWISS / EXPERIMENTAL 02','SWISS / FORM & MEANING 03').replace('Mười hai hướng phá cách.','Mười hai ý tưởng thị giác.')
page=page.replace('Break rhythm.<br><em>Keep clarity.</em>','Form follows<br><em>meaning.</em>')
page=page.replace('Experimental 02: chữ khổng lồ, hướng xoay, trường giao thoa, mảng màu tràn biên và nhịp lặp. 12 hệ bố cục độc lập mở rộng ngôn ngữ Swiss theo hướng thử nghiệm đương đại.','Edition 03: tiêu điểm, lớp giấy, nếp gấp, giao điểm và cấu trúc câu. Mỗi mẫu bắt đầu từ một ý tưởng cụ thể. Bảng màu dịu hơn, chiều sâu rõ hơn và vùng đọc rộng hơn.')
page=page.replace('compositions/heritage/deconstructed-grid.svg','compositions/heritage/type-grid.svg')
page=page.replace('Có International Blue và Cobalt / Paper.','Các bộ xanh Atlantic và Marine phối cùng nền giấy; màu đất, rose và brass chỉ giữ vai trò nhấn.')
page=page.replace('Đỏ–đen, xanh biển–trắng và sắc trung tính là các hướng chủ đạo. Màu nhấn giúp phân chia thông tin.','Nền giấy, xanh Atlantic, graphite và các sắc khoáng giữ vai trò chính. Màu nhấn được giảm diện tích để tránh chói; sáng–tối tạo chiều sâu thay cho màu bão hòa.')
page=page.replace('Tiêu đề, hình học và nội dung cùng bám vào hệ căn lề. Mỗi mẫu ưu tiên một tương phản chính: kích thước chữ, đặc–rỗng, hướng chéo, nhịp vòng hoặc diện tích màu. Bộ này khai thác chữ và hình học, không dùng ảnh chụp.','Hình minh họa gắn với thông điệp: tiêu điểm giúp tập trung, giấy gập mở góc nhìn, giao điểm kết nối ý tưởng. Các đồ họa có lớp trước–sau và chuyển sắc tiết chế, kết hợp typography và trục căn lề Swiss đương đại.')
write('index.html',page)
print(f'Built {len(assets)} assets, {len(comps)} compositions, {len(templates)} templates.')
