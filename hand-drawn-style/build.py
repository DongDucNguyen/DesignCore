from pathlib import Path
import json
import typography as ty
from art import *
ROOT=Path(__file__).resolve().parent
ROWS=[
 ('heritage','Paper & Tomato','#FAF6EB','#283C3B','#CF6A57','#80A7B5','#E8C568','#7A9B72'),
 ('ocean','Ocean Notebook','#F4F7F5','#193F58','#CB8066','#6E9FBE','#CBDDE3','#7EA699'),
 ('cobalt','Cobalt Pencil','#F5F4EC','#233C65','#BA7862','#7394CD','#E7CC82','#99AC9C'),
 ('mint','Mint Playground','#F3F7EB','#284E43','#C77672','#91B4BF','#E7CE77','#90B09B'),
 ('peach','Peach Studio','#FCF1E5','#50413B','#C77C65','#8EA9AA','#E8C59C','#8C9D72'),
 ('lilac','Lilac Notes','#F6F2F8','#49405E','#C47B8D','#9DABD0','#E6D197','#9BB3A1'),
 ('mustard','Sunny Sketch','#FAF4DD','#454332','#C37E52','#83A5A6','#DCC064','#97A479'),
 ('rose','Rose Pencil','#F9F1EF','#523C43','#BA7F88','#9DAEB9','#DCC8A9','#99AD91'),
 ('forest','Forest Friends','#F1F4E9','#2C483F','#B97D5D','#83A9A4','#D6CA8F','#7D9C74'),
 ('sand','Sand & Ink','#F6EFE2','#4C443B','#B88368','#9EAFAD','#D6BC8A','#9AA383'),
 ('ink','Midnight Doodle','#F0F2ED','#243A50','#C28072','#809DB7','#D5C797','#8DAAA0'),
 ('berry','Berry & Cream','#FBF0E8','#533D4B','#B87980','#95B4B5','#DEC18A','#9AAA83')]
P=[dict(zip(['id','name','cream','ink','accent','blue','muted','green'],r)) for r in ROWS]
STYLES=[
 dict(id='sticker-club',name='Sticker Club',palette='heritage',title=['Một chút vui.','Một câu hay.'],tag='SMALL DOODLES / BIG FEELINGS',desc='Sticker biểu cảm xoay nhẹ trên giấy ô vuông. Mảng màu rộng, đường viền đôi và tiêu đề gọn tạo nhịp vui mắt.'),
 dict(id='sketchbook',name='Sketchbook Stories',palette='mustard',title=['Mở trang mới,','thử điều hay.'],tag='NOTES FROM A CURIOUS MIND',desc='Trang sổ xé, lỗ đóng gáy, băng dính giấy và đồ dùng vẽ. Cụm minh họa bất đối xứng, nội dung đặt như ghi chú bên lề.'),
 dict(id='everyday',name='Everyday Characters',palette='mint',title=['Cùng học,','cùng lớn lên.'],tag='A LITTLE BETTER, TOGETHER',desc='Nhân vật làm trung tâm, tương tác qua sách và màu vẽ. Một sân khấu màu mềm giúp nhóm người nổi bật mà vẫn có khoảng thở.'),
 dict(id='blue-ink',name='Blue Ink Journal',palette='ocean',title=['Ghi một dòng.','Nhớ một điều.'],tag='FIELD NOTES / THE BLUE EDITION',desc='Nhật ký xanh nước biển với nét bút mảnh, khung ảnh và trang sách. Bố cục chia mảng giấy–xanh, nhấn màu đất nhẹ.'),
 dict(id='little-shop',name='Little Local Shop',palette='peach',title=['Chuyện nhỏ,','niềm vui lớn.'],tag='MADE WITH CARE / SHARED WITH YOU',desc='Mái hiên kẻ sọc, người bán hàng, túi giấy và gói quà tạo thành một cảnh kể chuyện. Chữ serif đem lại cảm giác gần gũi.'),
 dict(id='garden-party',name='Garden Party',palette='forest',title=['Gieo lời hay.','Đón ngày mới.'],tag='GOOD WORDS GROW HERE',desc='Nhân vật và cây cỏ trên nền vườn mở, điểm xuyết hoa, mặt trời và diều. Nhịp cong mềm kết nối minh họa với nội dung.')]
def write(f,s):
 q=ROOT/f;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(s,encoding='utf-8')
def svg(s,w=1080,h=1920):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{s}</svg>'
def txt(x,y,s,size,p,serif=False,anchor='start',color=None,width=920,italic=False):return ty.text(x,y,s,size,color or p['ink'],weight=800,anchor=anchor,family='EditorialItalic' if italic else 'Editorial' if serif else 'Sans',max_width=width)
def small(x,y,s,p,color=None,anchor='start'):return txt(x,y,s,21,p,anchor=anchor,color=color)
def sc(n,p,x,y,w):return f'<g transform="translate({x} {y}) scale({w/900})">{scene(n,p)}</g>'
def panel(p,kind,y,mode='note'):
 i,c,a,b,m=[p[k] for k in ['ink','cream','accent','blue','muted']]
 s=sketch(f'M83 {y+5}Q540 {y-5} 996 {y+3}L1000 {y+419}Q540 {y+428} 78 {y+417}Z',c,p,2)
 if mode=='tape':s+=put('tape',p,795,y-57,180,-5)
 elif mode=='blue':s+=path(f'M84 {y+5}H994v52H82Z',i)
 else:s+=path(f'M110 {y+54}Q530 {y+60} 966 {y+51}',s=b,w=2)
 s+=small(114,y+37,{'hook':'01 / THỬ NÓI TỰ NHIÊN HƠN','lesson':'02 / MỘT GHI CHÚ NHỎ','quiz':'03 / ĐẾN LƯỢT BẠN'}[kind],p,c if mode=='blue' else i)
 if kind=='hook':
  s+=small(116,y+103,'CÂU CẦN SỬA',p)+txt(116,y+171,'I very like it.',54,p,True)+path(f'M109 {y+151}q213 11 440-2',s=a,w=4)
  s+=small(116,y+231,'NÓI THẾ NÀY NHÉ',p)+path(f'M109 {y+259}l854-4 7 82-861 1Z',m)+txt(126,y+316,'I really like it.',55,p)+txt(116,y+385,'Mỗi ngày, nói hay thêm một chút.',26,p,italic=True)
 elif kind=='lesson':
  s+=txt(116,y+140,'really + động từ',55,p,True)+txt(116,y+204,'“Really” giúp nhấn mạnh mức độ.',28,p)
  s+=path(f'M114 {y+235}q420 5 846-2',s=b,w=2)+txt(116,y+305,'I really enjoy drawing.',43,p)+txt(116,y+365,'Tôi rất thích vẽ.',28,p,italic=True)
 else:
  s+=txt(116,y+143,'I ___ enjoy drawing.',48,p,True)
  for x,l in [(116,'A. very'),(550,'B. really')]:s+=sketch(f'M{x} {y+193}l410-3-3 83-408 2Z',m,p,1.5)+txt(x+20,y+247,l,40,p)
  s+=txt(116,y+340,'Bạn sẽ điền từ nào?',29,p,italic=True)+small(116,y+391,'Đáp án: B · really đứng trước động từ enjoy.',p)
 return s
def background(n,p):
 s=rect(0,0,1080,1920,p['cream'])+paper(1080,1920,p)
 if n=='sticker-club':s+=grid(1080,1920,p,78)
 elif n=='sketchbook':
  s+=rect(0,0,1080,1920,p['muted'])+path('M76 36l928 11 8 1817-914 18-16-41 11-40-12-41 10-43-12-41 11-42-12-42 9-42-12-44 10-43-11-43 9-42-12-44 10-41-12-43Z',p['cream'])
  s+=''.join(circle(106,y,11,p['muted']) for y in range(100,1800,100))+path('M160 70q-7 850 0 1740',s=p['accent'],w=2)
 elif n=='blue-ink':s+=rect(0,0,1080,1920,p['ink'])+path('M38 32l1002 9-6 1110-994-7Z',p['cream'])+grid(1080,1150,p,92)
 elif n=='little-shop':
  s+=rect(0,0,1080,120,p['green'])
  s+=''.join(path(f'M{x} 0h90v115q-45 40-90 0Z',p['cream'] if x%180==0 else p['green']) for x in range(0,1080,90))
 elif n=='garden-party':s+=path('M0 900Q250 760 540 892T1080 852V1920H0Z',p['green'])
 return s
def poster(st,p,kind):
 n=st['id'];i=p['ink'];c=p['cream'];a=p['accent'];b=p['blue'];m=p['muted'];title=st['title'];s=background(n,p)
 if n=='sticker-club':
  s+=small(70,83,st['tag'],p)+put('tape',p,757,70,200,9)
  s+=txt(70,249,title[0],100,p)+txt(70,377,title[1],100,p)+path('M75 407q235 11 489-6',s=a,w=8)
  s+=sc(n,p,12,475,1035)+panel(p,kind,1230,'tape')
 elif n=='sketchbook':
  s+=small(194,103,st['tag'],p)+txt(195,250,title[0],89,p,True,width=800)+txt(195,370,title[1],89,p,True,width=800)
  s+=txt(195,441,'A page for little discoveries.',30,p,italic=True)+sc(n,p,103,510,945)
  s+=path('M190 1143q359 16 763-6',s=i,w=2)+panel(p,kind,1240,'tape')
 elif n=='everyday':
  s+=small(540,90,st['tag'],p,anchor='middle')+txt(540,255,title[0],113,p,anchor='middle')+txt(540,387,title[1],113,p,anchor='middle')
  s+=path('M104 1022Q-12 575 297 550 571 425 882 562 1102 696 969 1098Z',p['green'])
  s+=sc(n,p,32,518,1020)+path('M69 1127q480 16 935-6',s=i,w=3)+small(540,1191,'YOUR PACE. YOUR VOICE. YOUR STORY.',p,anchor='middle')+panel(p,kind,1270)
 elif n=='blue-ink':
  s+=small(78,102,st['tag'],p)+txt(78,253,title[0],95,p,True)+txt(78,374,title[1],95,p,True)+path('M79 414q370 6 737-4',s=b,w=4)
  s+=sc(n,p,54,455,950)+small(540,1095,'COLLECT SMALL THINGS, REMEMBER BIG FEELINGS.',p,anchor='middle')+panel(p,kind,1240,'blue')
 elif n=='little-shop':
  s+=small(540,198,st['tag'],p,anchor='middle')+txt(540,328,title[0],100,p,True,'middle')+txt(540,448,title[1],100,p,True,'middle')
  s+=path('M59 1130V708Q80 533 258 546H832q182 15 184 178v406Z',m)+sc(n,p,34,565,1005)+path('M56 1151q484 8 966-6',s=i,w=7)+panel(p,kind,1260,'tape')
 else:
  s+=small(540,91,st['tag'],p,anchor='middle')+txt(540,246,title[0],103,p,True,'middle')+txt(540,373,title[1],103,p,True,'middle')
  s+=sc(n,p,32,490,1025)+small(540,1177,'GROW A LITTLE, EVERY DAY.',p,c,'middle')+panel(p,kind,1260,'tape')
 foot=c if n in ['blue-ink','garden-party'] else i
 s+=txt(540,1764,'Một nét riêng, một câu chuyện của bạn.',29,p,True,'middle',foot,italic=True)
 s+=path('M80 1808q455 6 920-2',s=foot,w=1.5)+small(80,1850,'HAND-DRAWN / LITTLE STORIES',p,foot)+small(1000,1850,'VOL. 01 / '+st['name'].upper(),p,foot,'end')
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
 write(f'backgrounds/{st["id"]}.svg',svg(background(st['id'],p)))
write('font-proof.svg',svg(rect(0,0,1400,500,P[0]['cream'])+txt(60,110,'KIỂM TRA TIẾNG VIỆT',58,P[0])+txt(60,240,'Một nét riêng, những câu chuyện đầy cảm hứng.',43,P[0],True,width=1280,italic=True)+txt(60,350,'Ắ Ằ Ẳ Ẵ Ặ · Ế Ề Ể Ễ Ệ · Ố Ồ Ổ Ỗ Ộ · Ư Ừ Ứ Ử Ữ Ự',33,P[0],width=1280),1400,500))
ty.save_audit()
write('manifest.json',json.dumps(dict(styles=STYLES,palettes=P,assets=assets,compositions=comps,templates=templates),ensure_ascii=False,indent=2))
write('sources.json',json.dumps(dict(reference='User supplied hand-drawn illustration references. All paths, characters and layouts drawn originally in code; no brand graphics or logos copied.',fonts='Bundled Be Vietnam Pro / FretWise Sans and Literata / FretWise Editorial. OFL notices in licenses/.',technique='Hand-shaped Bezier contours, slightly offset fills, secondary pen strokes, procedural paper marks. Vector artwork, not scanned physical drawings.'),indent=2))
cards=''.join(f'<article><a href="templates/{s["id"]}-hook.svg"><img class="poster" data-style="{s["id"]}" src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"></a><div><small>0{k+1} / ILLUSTRATION STUDY</small><h3>{s["name"]}</h3><p>{s["desc"]}</p><a class="edit" data-style="{s["id"]}" href="editable/{s["id"]}-hook.svg">SVG sửa chữ ↗</a> · <a class="png" data-style="{s["id"]}" href="png/templates/{s["id"]}-hook.png" download>PNG ↓</a></div></article>' for k,s in enumerate(STYLES))
icons=''.join(f'<a class="asset" data-name="{n}" href="assets/heritage/{n}.svg" download><img src="assets/heritage/{n}.svg" alt="{n}"><span>{n}</span></a>' for n in NAMES)
clusters=''.join(f'<a class="cluster" data-name="{n}" href="compositions/heritage/{n}.svg" download><img src="compositions/heritage/{n}.svg" alt="{label}"><b>{label}</b></a>' for n,label in SCENES)
swatches=''.join(f'<button class="swatch" data-id="{p["id"]}"><span>'+''.join(f'<i style="background:{p[k]}"></i>' for k in ['cream','ink','accent','blue','muted','green'])+f'</span><b>{p["name"]}</b><small>{p["accent"]} / {p["blue"]}</small></button>' for p in P)
page=(ROOT/'gallery.html').read_text(encoding='utf-8')
for k,v in [('FONTS',ty.css()),('CARDS',cards),('ICONS',icons),('CLUSTERS',clusters),('SWATCHES',swatches),('OPTIONS',''.join(f'<option value="{p["id"]}">{p["name"]}</option>' for p in P)),('CONTACT',''.join(f'<div><img src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"><p>{s["name"]}</p></div>' for s in STYLES))]:page=page.replace('{{'+k+'}}',v)
write('index.html',page)
print(f'Built {len(assets)} assets, {len(comps)} compositions, {len(templates)} templates.')
