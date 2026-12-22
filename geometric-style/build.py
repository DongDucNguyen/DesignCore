"""Geometric design toolkit. Run with Python 3 + fontTools; all artwork is original."""
from pathlib import Path
import json,html
import typography as ty
from art import NAMES,SCENES,shape,scene,put,rect,path,line,circle
ROOT=Path(__file__).resolve().parent
rows=[
 ('forest','Forest & Sky','#ECF4E9','#FCFCF4','#203E38','#40755D','#A4C68B','#E0C886','#A6D2D8'),
 ('ocean','Ocean Geometry','#F0F7FA','#FFFFFF','#173E58','#2F78A5','#A9CCDC','#7CB5BD','#B4DCE7'),
 ('cobalt','Cobalt & Linen','#F5F4EF','#FFFFFF','#24334A','#3457B8','#CED8E9','#D4B578','#A8C9DC'),
 ('sage','Sage Grid','#F3F5EF','#FFFFFF','#344A3D','#6B8E70','#CFDCC3','#C7B58B','#AECED0'),
 ('clay','Clay & Sand','#F8F1E8','#FFFDF6','#573E35','#B36E55','#DFC7AA','#8AAB99','#B3CDCC'),
 ('lilac','Lilac Balance','#F5F3FA','#FFFFFF','#433C58','#8477AC','#D9D1E7','#A8C4C3','#BAD5DF'),
 ('ink','Ink & Paper','#F3F2EB','#FFFFFF','#272D31','#3D4B50','#BBC4C4','#BC9D69','#B4C9CF'),
 ('mint','Mint Garden','#EFF7F3','#FFFFFF','#254A42','#508C7B','#C1DECC','#D5C687','#ADCFD3'),
 ('ochre','Ochre Structure','#F8F3E8','#FFFDF8','#403A2E','#A78645','#E4D4AD','#698C8A','#BDD4D3'),
 ('rose','Rose Stone','#F8F1F1','#FFFBFA','#513E43','#A5707C','#DFC5CD','#9EB7AC','#BCD4D7'),
 ('midnight','Midnight Orbit','#152A3C','#244256','#E9F1F4','#76A4BF','#365A6A','#D9BD7D','#477F97'),
 ('deep-forest','Deep Forest','#183B32','#2A5042','#EEF5E9','#82AE8D','#3E6853','#DDC893','#649B99'),
]
P=[dict(zip(['id','name','paper','surface','ink','primary','secondary','accent','water'],r)) for r in rows]
STYLES=[
 dict(id='landscape',name='Geometric Landscape',palette=0,scene='forest-valley',desc='Núi tam giác, cây phân nhánh, đồi cong và dòng sông xếp theo lớp. Gần với tinh thần cảnh quan trong ảnh tham khảo.',rule='Xa dùng mảng nhạt, gần dùng màu đậm. Một dòng sông dẫn mắt; tránh phủ chi tiết lên vùng chữ.'),
 dict(id='modular',name='Modular Color Blocks',palette=2,scene='modular-blocks',desc='Ghép hình vuông, cung tròn và tam giác theo mô-đun; tiêu đề mạnh, cấu trúc rõ, điểm nhấn cobalt.',rule='Giữ cùng kích thước mô-đun. Cân bằng khối đặc và khoảng trắng, một nhãn màu nhấn mỗi cảnh.'),
 dict(id='grid',name='Editorial Grid',palette=6,scene='rhythm-grid',desc='Một lưới hình học có nhịp điệu, đi cùng cột số và kiểu chữ rõ ràng. Phù hợp công thức, danh mục và đối chiếu.',rule='Mép trái của chữ thẳng theo cột. Chi tiết nằm trong ô hình; các ô kiến thức dùng nền phẳng.'),
 dict(id='botanical',name='Botanical Geometry',palette=7,scene='botanical-garden',desc='Lá, cánh hoa và bướm được rút gọn thành hình đối xứng và cung tròn. Phối mint cùng màu giấy sáng.',rule='Chọn một cụm hoa chính, lặp hình lá ở hai kích thước. Không thêm texture hoặc bóng 3D.'),
 dict(id='linear',name='Linear Rhythm',palette=1,scene='woven-lines',desc='Đường song song, vòng tròn và dải ngang tạo nhịp thị giác. Xanh biển dịu, dùng độ dày nét để phân cấp.',rule='Giữ khoảng cách nét đều. Để hình đường nét tách khỏi thẻ chữ; hạn chế hiệu ứng moiré khi thu nhỏ.'),
 dict(id='orbital',name='Orbital Night',palette=10,scene='orbital-balance',desc='Vòng đồng tâm, trục đối xứng và điểm tròn trên nền xanh mực. Tạo cảm giác cân bằng và tập trung.',rule='Một tâm chính, tối đa ba quỹ đạo. Chữ sáng trên nền tối và màu vàng dịu làm điểm dẫn mắt.'),
]
def svg(s,w=1080,h=1920):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{s}</svg>'
def text(x,y,s,size=32,c='#203E38',weight=700,anchor='start',width=900):return ty.text(x,y,s,size,c,weight,anchor,max_width=width)
def write(f,s):
 p=ROOT/f;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def bg(st,p):
 s=rect(0,0,1080,1920,p['paper'])
 if st['id']=='grid':s+=rect(0,0,30,1920,p['primary'])
 if st['id']=='linear':s+=''.join(line(80,1850+i*8,1000,1850+i*8,p['secondary'],2) for i in range(5))
 if st['id']=='botanical':s+=put('leaf',p,970,160,140,25)+put('leaf',p,-100,1665,180,-30)
 return s
def knowledge(p,kind,x,y,w):
 ink=p['ink'];s=rect(x,y,w,450,p['surface'])
 pairs={'hook':[('CÂU CẦN SỬA','I very like it.'),('CÁCH NÓI ĐÚNG','I really like it.')],'lesson':[('01 / DANH TỪ','I like music.'),('02 / V-ING','I like reading.')],'quiz':[('A / LỰA CHỌN 01','I very like it.'),('B / LỰA CHỌN 02','I really like it.')]}
 for i,(label,phrase) in enumerate(pairs[kind]):
  yy=y+58+i*197
  s+=text(x+34,yy,label,21,ink,600,width=w-68)
  if i==1 and kind=='hook':s+=rect(x+25,yy+28,w-50,100,p['secondary'])
  s+=text(x+40,yy+103,phrase,62,ink,800,width=w-80)
  if kind=='hook' and i==0:s+=line(x+38,yy+80,x+min(490,w-55),yy+80,p['primary'],5)
  if i==0:s+=line(x+34,yy+150,x+w-34,yy+150,p['secondary'],2)
 return s
def poster(st,p,kind):
 n=st['id'];ink=p['ink'];b=p['primary'];a=p['accent'];s=bg(st,p)
 s+=text(80,110,'GEOMETRIC / ENGLISH CLUB',23,ink,700)+text(1000,110,'0'+str(STYLES.index(st)+1),25,ink,700,'end',150)
 titles={'hook':['ĐỪNG NÓI','“VERY LIKE”.'],'lesson':['HỌC TỪNG Ý,','NHỚ CẢ CÂU.'],'quiz':['BẠN CHỌN','CÂU NÀO?']}
 if n=='modular':
  s+=rect(80,177,438,335,ink)+text(107,275,titles[kind][0],52,p['surface'],800,width=385)+text(107,355,titles[kind][1],52,p['surface'],800,width=385)
  s+=put('arch',p,573,160,320)+circle(937,258,50,a)
  s+=text(108,452,'LESS IS MORE.',23,p['surface'],400,width=370)
  s+=f'<g transform="translate(171 565) scale(.82)">{scene(st["scene"],p)}</g>'
  card_y=1050
 elif n=='grid':
  s+=text(80,284,titles[kind][0],83,ink,800)+text(80,390,titles[kind][1],83,ink,800)
  s+=line(80,446,1000,446,ink,3)+text(80,506,'01 / OBSERVE     02 / LEARN     03 / TRY',21,ink,600)
  s+=f'<g transform="translate(157 541) scale(.85)">{scene(st["scene"],p)}</g>'
  card_y=1080
 elif n=='botanical':
  s+=text(540,285,titles[kind][0],78,ink,800,'middle',890)+text(540,386,titles[kind][1],78,ink,800,'middle',890)
  s+=text(540,456,'Mỗi ngày thêm một điều mới.',29,ink,400,'middle')
  s+=f'<g transform="translate(80 500) scale(1.02)">{scene(st["scene"],p)}</g>'
  card_y=1120
 elif n=='linear':
  s+=rect(80,186,18,225,b)+text(128,274,titles[kind][0],82,ink,800,width=870)+text(128,380,titles[kind][1],82,ink,800,width=870)
  s+=f'<g transform="translate(80 482) scale(1.02)">{scene(st["scene"],p)}</g>'
  card_y=1110
 else:
  s+=text(80,280,titles[kind][0],85,ink,800)+text(80,390,titles[kind][1],85,ink,800)
  s+=text(83,458,'Một thay đổi nhỏ. Một cách nói tự nhiên hơn.',26,ink,400)
  s+=f'<g transform="translate(80 510) scale(1.02)">{scene(st["scene"],p)}</g>'
  card_y=1125
 s+=knowledge(p,kind,80,card_y,920)
 y=card_y+490;s+=rect(80,y,920,87,a if n=='orbital' else ink)
 s+=text(540,y+56,{'hook':'Lưu lại để nói đúng nhé!','lesson':'Thử đặt một câu của bạn.','quiz':'Bình luận A hoặc B nhé!'}[kind],28,p['paper'] if n!='orbital' else '#152A3C',700,'middle')
 s+=text(80,1805,st['name'].upper(),21,ink,700)+text(1000,1805,'VOL. 01 / SHAPES',19,ink,400,'end',350)
 return svg(s)
assets=[];comps=[];templates=[]
for p in P:
 for n in NAMES:
  f=f'assets/{p["id"]}/{n}.svg';write(f,svg(shape(n,p),240,240));assets.append(dict(name=n,palette=p['id'],file=f))
 for n,label in SCENES:
  f=f'compositions/{p["id"]}/{n}.svg';write(f,svg(scene(n,p),900,560));comps.append(dict(name=n,label=label,palette=p['id'],file=f))
for st in STYLES:
 p=P[st['palette']];write(f'backgrounds/{st["id"]}.svg',svg(bg(st,p)))
 for kind in ('hook','lesson','quiz'):
  f=f'templates/{st["id"]}-{kind}.svg';write(f,poster(st,p,kind));templates.append(dict(style=st['id'],kind=kind,file=f))
  ty.EDITABLE=True;write(f'editable/{st["id"]}-{kind}.svg',poster(st,p,kind).replace('>','>'+ty.defs(),1));ty.EDITABLE=False
proof=rect(0,0,1440,730,P[0]['paper'])+text(70,105,'KIỂM TRA FONT TIẾNG VIỆT',44,weight=800,width=1300)
for i,s in enumerate(['Đường đến trường, một ngày đầy cảm hứng.','Ắ Ằ Ẳ Ẵ Ặ   Ế Ề Ể Ễ Ệ   Ố Ồ Ổ Ỗ Ộ','Ớ Ờ Ở Ỡ Ợ   Ứ Ừ Ử Ữ Ự   Ý Ỳ Ỷ Ỹ Ỵ','ĐỪNG NÓI SAI. HỌC TỪNG Ý, NHỚ CẢ CÂU.']):proof+=text(70,230+i*125,s,38,weight=800 if i else 400,width=1300)
write('font-proof.svg',svg(proof,1440,730));ty.save_audit()
write('palettes.json',json.dumps(P,ensure_ascii=False,indent=2))
write('manifest.json',json.dumps(dict(version=1,styles=STYLES,assets=assets,compositions=comps,templates=templates,canvas=[1080,1920],notes='Original 2D geometric artwork. Assets have transparent backgrounds; compositions are complete illustrated panels. Outlined text in templates; editable embedded-font copies in editable. Not installed into the video engine.'),ensure_ascii=False,indent=2))
write('sources.json',json.dumps({'reference':'User-provided image and description: geometric shapes, sharp edges, simple colors, balanced composition and layered landscape. Artwork is newly drawn; no image or brand copied from the reference.','fonts':'Be Vietnam Pro / FretWise Sans and Literata / FretWise Editorial, reused from existing workspace font bundle; OFL notices in licenses/.','fontOrigin':'https://github.com/DongDucNguyen/MobileProject/tree/7f88c8174741e56d39624f673214b2189c964198/app/assets/interface_assets/fonts/runtime'},ensure_ascii=False,indent=2))
cards=''.join(f'<article><a href="templates/{s["id"]}-hook.svg"><img class="poster" data-style="{s["id"]}" src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"/></a><div><small>0{i+1} / GEOMETRIC STUDY</small><h3>{s["name"]}</h3><p>{s["desc"]}</p><p class="rule">{s["rule"]}</p><a class="edit" data-style="{s["id"]}" href="editable/{s["id"]}-hook.svg">SVG sửa chữ ↗</a></div></article>' for i,s in enumerate(STYLES))
swatches=''.join(f'<button class="swatch" data-id="{p["id"]}"><span>{"".join(f"<i style=\"background:{p[k]}\"></i>" for k in ["paper","ink","primary","secondary","accent","water"])}</span><b>{p["name"]}</b><small>{p["primary"]} / {p["accent"]}</small></button>' for p in P)
icons=''.join(f'<a class="asset" data-name="{n}" href="assets/forest/{n}.svg" download><img src="assets/forest/{n}.svg" alt="{n}"/><span>{n}</span></a>' for n in NAMES)
clusters=''.join(f'<a class="cluster" data-name="{n}" href="compositions/forest/{n}.svg" download><img src="compositions/forest/{n}.svg" alt="{label}"/><b>{label}</b></a>' for n,label in SCENES)
contact=''.join(f'<div><img src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"/><p>{s["name"]}</p></div>' for s in STYLES)
page=(ROOT/'gallery.html').read_text(encoding='utf-8')
for k,v in [('FONTS',ty.css()),('CARDS',cards),('SWATCHES',swatches),('ICONS',icons),('CLUSTERS',clusters),('CONTACT',contact),('OPTIONS',''.join(f'<option value="{p["id"]}">{p["name"]}</option>' for p in P))]:page=page.replace('{{'+k+'}}',v)
write('index.html',page)
assert len(set(NAMES))==48
print(f'Built {len(assets)} assets, {len(comps)} compositions, {len(templates)} templates, 6 backgrounds.')
