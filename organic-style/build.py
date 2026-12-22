"""Organic illustration toolkit. Requires Python 3 and fontTools."""
from pathlib import Path
import json
import typography as ty
from art import NAMES,SCENES,shape,scene,put,rect,path,ellipse,blob,mix
ROOT=Path(__file__).resolve().parent
rows=[
 ('sage','Sage & Oat','#F4F2E9','#FFFEF8','#29463B','#466F59','#CDDBC5','#C6A67B','#A8C7C1'),
 ('coast','Coastal Mist','#F1F6F4','#FDFFFD','#24474A','#4D8187','#C6DFDB','#C5AF8A','#92BFCC'),
 ('clay','Earth & Clay','#F7EFE5','#FFFAF3','#573F33','#8B624B','#DFCEB8','#B87859','#B6C8BE'),
 ('sand','Dune & Stone','#F6F2E9','#FFFCF4','#51493A','#877D62','#DED5BE','#BEA87A','#B2C1B6'),
 ('olive','Olive Grove','#F2F2E7','#FFFFF7','#39432D','#6E7951','#D1D8B9','#C4AD74','#B3C6BA'),
 ('petal','Petal & Moss','#FAF1EF','#FFFCF8','#513E44','#6D8B76','#E8D7D8','#C48791','#BDD2D0'),
 ('lavender','Lavender Fog','#F4F1F7','#FFFCFF','#494254','#8E85A6','#DAD3E5','#B8A1A8','#B2C8C8'),
 ('sea-glass','Sea Glass','#EEF6F0','#FCFFFC','#2C4D43','#5B8E79','#C6DFD0','#D2BE8C','#97BDC0'),
 ('sunset','Botanical Sunset','#F5E9DF','#FFF8EF','#3C483C','#436D58','#DCC6B6','#DE9C88','#ABCABD'),
 ('cocoa','Cocoa Linen','#F1EAE1','#FFF9F1','#463C35','#786452','#D7C7B3','#B59673','#ADBDB4'),
 ('midnight','Moonlit Garden','#192E2C','#29433F','#EAF0E6','#85AD99','#3B6256','#CDB884','#659A9C'),
 ('ink','Ink Herbarium','#EFF1EB','#FDFEF8','#2E3D36','#546D60','#CAD2C5','#B6A785','#A8C1B9'),
]
P=[dict(zip(['id','name','paper','surface','ink','primary','secondary','accent','water'],r)) for r in rows]
STYLES=[
 dict(id='botanical',name='Botanical Editorial',palette=0,scene='botanical-study',desc='Lá lớn có gân mảnh, mảng nền bất đối xứng và tiêu đề serif. Tạo cảm giác như trang tạp chí thực vật.',rule='Một nhánh lá chính, hai lớp phụ. Chừa vùng chữ thoáng và không đặt gân lá sau câu bài học.'),
 dict(id='earthen',name='Earth & Clay',palette=2,scene='ceramic-still-life',desc='Bình gốm, bát và đá được vẽ bằng đường cong mềm; bảng đất nung, cát và giấy ấm.',rule='Dùng chênh lệch sắc độ thay cho viền đen. Các chi tiết chất liệu chỉ là minh họa, không giả định bề mặt vật lý thật.'),
 dict(id='coastal',name='Coastal Flow',palette=1,scene='flowing-water',desc='Các lớp nước uốn lượn, gợn sóng và xanh biển dịu. Nhịp ngang nhẹ giúp dẫn mắt qua nội dung.',rule='Ba lớp sóng là đủ. Giữ thẻ kiến thức trên mặt phẳng sáng, không cho đường nước cắt qua chữ.'),
 dict(id='floral',name='Soft Florals',palette=5,scene='petal-field',desc='Cánh hoa không đồng đều, thân mảnh và sắc hồng đất phối xanh rêu. Cụm hoa có độ cao khác nhau.',rule='Xếp hoa thành một cụm; lặp có thay đổi kích thước. Giảm độ bão hòa ở các lớp phía sau.'),
 dict(id='contour',name='Contour Landscape',palette=3,scene='earth-contours',desc='Những đường đồng mức và mảng địa hình mềm gợi dấu vân gỗ, lớp cát và đường bờ.',rule='Một hệ đường cong nhất quán, khoảng nét không quá sít. Đây là đồ họa trừu tượng, không phải bản đồ đo đạc.'),
 dict(id='collage',name='Botanical Collage',palette=8,scene='sunset-collage',desc='Chân dung trừu tượng kết hợp tán lá, mảng nắng và hình mềm. Gợi ý từ mẫu collage bạn gửi, với hình vẽ mới.',rule='Giữ một silhouette chính. Collage dùng để kể chuyện; hình người không chồng lên nội dung cần đọc.'),
]
def svg(s,w=1080,h=1920):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{s}</svg>'
def text(x,y,s,size=32,c='#29463B',weight=700,anchor='start',width=900,serif=False):return ty.text(x,y,s,size,c,weight,anchor,family='Editorial' if serif else 'Sans',max_width=width)
def write(f,s):
 dest=ROOT/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s,encoding='utf-8')
def bg(st,p):
 s=rect(0,0,1080,1920,p['paper'])
 if st['id']=='botanical':s+=put('willow-leaf',p,1000,175,150,30)+put('olive-sprig',p,-76,1690,176,-25)
 if st['id']=='coastal':s+=path('M0 1877C270 1783 653 1940 1080 1822v98H0Z',p['secondary'])
 if st['id']=='floral':s+=path(blob(1013,102,90,100,3),p['secondary'])
 if st['id']=='contour':
  for i in range(5):s+=path(f'M0 {1850+i*12}C350 {1750+i*12} 640 {1980+i*12} 1080 {1810+i*12}','none',p['secondary'],2)
 return s
def knowledge(p,kind,y):
 ink=p['ink'];s=rect(80,y,920,448,p['surface'],24)
 pairs={'hook':[('CÂU CẦN SỬA','I very like it.'),('CÁCH NÓI TỰ NHIÊN','I really like it.')],'lesson':[('01 / DANH TỪ','I like music.'),('02 / V-ING','I like reading.')],'quiz':[('A / LỰA CHỌN 01','I very like it.'),('B / LỰA CHỌN 02','I really like it.')]}
 for i,(label,phrase) in enumerate(pairs[kind]):
  yy=y+58+i*197;s+=text(119,yy,label,21,ink,600)
  if i==1 and kind=='hook':s+=rect(111,yy+26,850,101,p['secondary'],15)
  s+=text(131,yy+103,phrase,62,ink,800,width=805)
  if kind=='hook' and i==0:s+=path(f'M129 {yy+80}Q350 {yy+75} 585 {yy+83}','none',p['primary'],4)
  if i==0:s+=path(f'M120 {yy+151}H960','none',p['secondary'],1.5)
 return s
def poster(st,p,kind):
 n=st['id'];ink=p['ink'];s=bg(st,p)
 s+=text(80,114,'ORGANIC / LEARNING NOTES',22,ink,700)+text(1000,114,'0'+str(STYLES.index(st)+1),22,ink,400,'end',120)
 title={'hook':['Một chút đổi thay,','nói hay hơn.'],'lesson':['Học từng chút,','nhớ lâu hơn.'],'quiz':['Dừng một nhịp,','thử một câu.']}[kind]
 if n in ('botanical','earthen'):
  s+=text(80,275,title[0],78,ink,500,serif=True)+text(80,381,title[1],82,ink,500,serif=True)
  s+=text(84,455,'Ghi một điều nhỏ. Dùng trong một ngày mới.',26,ink,400)
  hero_y=500;card_y=1110
 elif n=='floral':
  s+=text(540,283,title[0],76,ink,500,'middle',890,True)+text(540,385,title[1],82,ink,500,'middle',890,True)
  s+=text(540,460,'GROW A LITTLE EVERY DAY',22,ink,600,'middle');hero_y=505;card_y=1110
 elif n=='collage':
  s+=text(80,256,title[0],69,ink,800)+text(80,352,title[1],76,ink,800)
  s+=text(85,423,'NEW WORDS. NEW WAYS TO SEE.',22,ink,600);hero_y=460;card_y=1065
 elif n=='coastal':
  s+=text(80,279,title[0],76,ink,800)+text(80,381,title[1],82,ink,800)
  s+=text(83,456,'Chậm lại một chút, nhớ thêm một điều.',26,ink,400);hero_y=500;card_y=1110
 else:
  s+=text(80,280,title[0],75,ink,800)+text(80,383,title[1],82,ink,800)
  s+=path('M80 437H997','none',p['secondary'],2);hero_y=475;card_y=1080
 s+=f'<g transform="translate(80 {hero_y}) scale(1.02)">{scene(st["scene"],p)}</g>'
 s+=knowledge(p,kind,card_y)
 y=card_y+487;s+=rect(80,y,920,90,ink,45)
 s+=text(540,y+58,{'hook':'Lưu lại để nói tự nhiên hơn','lesson':'Thử đặt một câu của bạn','quiz':'Bình luận A hoặc B nhé'}[kind],29,p['surface'],700,'middle')
 s+=text(80,1810,st['name'].upper(),20,ink,700)+text(1000,1810,'VOL. 01 / SLOW GROWTH',18,ink,400,'end',370)
 return svg(s)
from studio import poster, NEW_NAMES, NEW_SCENES
new_scene_ids={name for name,label in NEW_SCENES}
for st,(name,label) in zip(STYLES,NEW_SCENES):st['scene']=name
assets=[];comps=[];templates=[]
for p in P:
 for n in NAMES:
  f=f'assets/{p["id"]}/{n}.svg';write(f,svg(shape(n,p),240,240));assets.append(dict(name=n,palette=p['id'],file=f))
 for n,label in SCENES:
  f=f'compositions/{p["id"]}/{n}.svg';write(f,svg(scene(n,p),900,760 if n in new_scene_ids else 560));comps.append(dict(name=n,label=label,palette=p['id'],file=f))
for st in STYLES:
 p=P[st['palette']];write(f'backgrounds/{st["id"]}.svg',svg(bg(st,p)))
 for kind in ('hook','lesson','quiz'):
  f=f'templates/{st["id"]}-{kind}.svg';write(f,poster(st,p,kind));templates.append(dict(style=st['id'],kind=kind,file=f))
  ty.EDITABLE=True;write(f'editable/{st["id"]}-{kind}.svg',poster(st,p,kind).replace('>','>'+ty.defs(),1));ty.EDITABLE=False
proof=rect(0,0,1440,730,P[0]['paper'])+text(70,105,'KIỂM TRA FONT TIẾNG VIỆT',44,weight=800,width=1300)
for i,s in enumerate(['Đường đến trường, một ngày đầy cảm hứng.','Ắ Ằ Ẳ Ẵ Ặ   ẾỀỂỄỆ   ỐỒỔỖỘ   ỚỜỞỠỢ','Ứ Ừ Ử Ữ Ự   Ý Ỳ Ỷ Ỹ Ỵ   Đ đ','Một chút đổi thay, nói hay hơn.']):proof+=text(70,230+i*125,s,39,weight=400 if i in (0,3) else 800,width=1300,serif=i==3)
write('font-proof.svg',svg(proof,1440,730));ty.save_audit()
write('palettes.json',json.dumps(P,ensure_ascii=False,indent=2))
write('manifest.json',json.dumps(dict(version=2,styles=STYLES,assets=assets,compositions=comps,templates=templates,canvas=[1080,1920],notes='Original organic vector illustration. Assets have transparent backgrounds. Original compositions are 900x560 paper panels; six Studio 02 compositions are transparent 900x760 illustrations. Templates contain outlined text; editable/ contains embedded-font text. Standalone kit, not an installed video theme.'),ensure_ascii=False,indent=2))
write('sources.json',json.dumps({'reference':'User-supplied organic design description and botanical collage example. New botanical paths and abstract face were drawn from scratch; no photographic subject or branding was copied.','fonts':'Be Vietnam Pro / FretWise Sans and Literata / FretWise Editorial from the existing workspace bundle. OFL notices in licenses/.','fontOrigin':'https://github.com/DongDucNguyen/MobileProject/tree/7f88c8174741e56d39624f673214b2189c964198/app/assets/interface_assets/fonts/runtime','materials':'Wood, linen, ceramic and stone are represented with vector contours, not scanned physical textures.'},ensure_ascii=False,indent=2))
cards=''.join(f'<article><a href="templates/{s["id"]}-hook.svg"><img class="poster" data-style="{s["id"]}" src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"/></a><div><small>0{i+1} / ORGANIC STUDY</small><h3>{s["name"]}</h3><p>{s["desc"]}</p><p class="rule">{s["rule"]}</p><a class="edit" data-style="{s["id"]}" href="editable/{s["id"]}-hook.svg">SVG sửa chữ ↗</a></div></article>' for i,s in enumerate(STYLES))
swatches=''.join(f'<button class="swatch" data-id="{p["id"]}"><span>{"".join(f"<i style=\"background:{p[k]}\"></i>" for k in ["paper","ink","primary","secondary","accent","water"])}</span><b>{p["name"]}</b><small>{p["primary"]} / {p["accent"]}</small></button>' for p in P)
icons=''.join(f'<a class="asset" data-name="{n}" data-new="{str(n in NEW_NAMES).lower()}" href="assets/sage/{n}.svg" download><img src="assets/sage/{n}.svg" alt="{n}"/><span>{n}</span>{"<small>MỚI / VOL. 02</small>" if n in NEW_NAMES else ""}</a>' for n in NAMES)
clusters=''.join(f'<a class="cluster" data-name="{n}" href="compositions/sage/{n}.svg" download><img src="compositions/sage/{n}.svg" alt="{label}"/><b>{label}</b></a>' for n,label in SCENES)
contact=''.join(f'<div><img src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"/><p>{s["name"]}</p></div>' for s in STYLES)
page=(ROOT/'gallery.html').read_text(encoding='utf-8')
for k,v in [('FONTS',ty.css()),('CARDS',cards),('SWATCHES',swatches),('ICONS',icons),('CLUSTERS',clusters),('CONTACT',contact),('OPTIONS',''.join(f'<option value="{p["id"]}">{p["name"]}</option>' for p in P))]:page=page.replace('{{'+k+'}}',v)
page=page.replace('48 hình gốc','72 hình gốc').replace('<b>48</b>','<b>72</b>').replace('<b>144</b>','<b>216</b>').replace('48 × 12 = 576','72 × 12 = 864').replace('576 hình','864 hình').replace('144 cảnh phối','216 cảnh phối').replace('12 cảnh và cụm hình','18 cảnh và cụm hình').replace('12 cụm thực vật','18 cụm thực vật')
page=page.replace('compositions/sage/botanical-study.svg','compositions/sage/botanical-canopy.svg')
page=page.replace('Các panel 900 × 560','Các panel 900 × 560 hoặc 900 × 760').replace('các panel 900 × 560','các panel 900 × 560 hoặc 900 × 760')
page=page.replace('VOL. 01</div>','VOL. 02 / STUDIO EDITION</div>')
page=page.replace('<div class="assets">','<div class="toolbar"><label><input type="checkbox" id="new-only"> Chỉ xem 24 đồ họa mới</label></div><div class="assets">')
page=page.replace('</script>',"document.querySelector('#new-only').onchange=e=>document.querySelectorAll('.asset').forEach(a=>a.hidden=e.target.checked&&a.dataset.new!=='true');</script>")
page=page.replace('</style>','[hidden]{display:none!important}.asset small{display:block;margin-top:8px;font-size:10px;color:#466f59}.hero img{border-radius:14px}.grid{gap:30px}article>div{padding:28px}</style>')
page=page.replace('Một cụm chủ đạo, các lớp phụ nhẹ hơn và vùng chữ sạch.','Bản Studio 02: cụm chủ đạo lớn, nhiều lớp thực vật và chất liệu, cùng sáu bố cục độc lập. 24 đồ họa mới gồm cọ quạt, lá xẻ, vòng lá, chùm tú cầu, dã quỳ, bồ công anh, sen đá, giỏ đan, bình gốm và vân gỗ. Vùng chữ vẫn được tách khỏi chi tiết.')
write('index.html',page)
assert len(set(NAMES))==72
print(f'Built {len(assets)} assets, {len(comps)} compositions, {len(templates)} templates, 6 backgrounds.')
