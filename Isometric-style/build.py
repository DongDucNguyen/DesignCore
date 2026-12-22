"""Build Isometric-style offline. Python 3 + fontTools. Original vector artwork."""
from pathlib import Path
import json, html, math
import typography as ty
from geometry import Drawing, project, mix, scene, asset, NAMES
from extras import NAMES as NEW_NAMES, SCENES as NEW_SCENES

ROOT=Path(__file__).resolve().parent
PALETTES=[
 ('ocean','Ocean Studio','#F1F7FB','#FFFFFF','#193A50','#327DAD','#B6D5E4','#77B3C5'),
 ('cobalt','Cobalt Paper','#F3F5FA','#FFFFFF','#202D48','#3457D5','#BCCBF4','#879FCB'),
 ('sage','Sage Workshop','#F3F6EF','#FFFFFC','#2F463B','#5A8870','#CBDACA','#B3C29D'),
 ('sand','Sand & Stone','#F6F3EC','#FFFEF9','#4B443A','#AD8965','#E1D4C0','#BBC7BD'),
 ('lilac','Lilac Room','#F7F4FB','#FFFDFE','#3F3858','#8B7FB2','#D9D2E9','#A9B8CF'),
 ('ice','Ice Mint','#EFF8F7','#FFFFFF','#244849','#4C9996','#C0DEDA','#99BCCB'),
 ('slate','Slate Office','#F1F3F5','#FFFFFF','#2B394A','#637F9D','#CED8E0','#A7B8C7'),
 ('clay','Clay Studio','#FAF4EF','#FFFDFC','#58433C','#BA8270','#E7CFC1','#B2C4B7'),
 ('blueprint','Blueprint Navy','#12283D','#183950','#D5ECFA','#7EBBDD','#2C526D','#B9DFF0'),
 ('midnight','Midnight Lab','#142236','#253A52','#E2EDF7','#557FB2','#365877','#8AC5D1'),
 ('deep-teal','Deep Teal','#152E32','#25474B','#DEF1EF','#609F9C','#365E61','#B5DAD4'),
 ('graphite','Graphite Mono','#F3F3F1','#FFFFFF','#30373C','#6B7981','#CED3D5','#A0B4BF'),
]
P=[dict(zip(['id','name','paper','surface','ink','primary','secondary','accent'],p)) for p in PALETTES]
STYLES=[
 dict(id='ocean-desk',name='Ocean Desk',palette=0,tag='Clean / workspace',desc='Đồ vật học tập dựng khối đặc, mặt sáng dịu, xanh biển làm điểm nhấn. Cụm bàn học nằm riêng phía trên thẻ kiến thức.',rule='Nền thoáng, vật thể rõ silhouette; không rải đồ vật quanh từng dòng chữ.'),
 dict(id='pastel-room',name='Pastel Room',palette=4,tag='Diorama / interior',desc='Một căn phòng cắt hai tường, có cửa sổ, bàn, ghế và cây. Mảng lilac dịu cùng bề mặt trắng giúp hình có chiều sâu.',rule='Tường ở lớp sau; đồ nội thất xếp từ xa đến gần. Chỉ xoay đồ họa theo trục, giữ chữ thẳng.'),
 dict(id='campus',name='Campus Miniature',palette=2,tag='Architecture / miniature',desc='Mô hình khu học tập với nhà cao thấp, đường đi và cây. Nét cạnh mảnh giúp đọc cấu trúc ở kích thước nhỏ.',rule='Một đường dẫn xuyên cảnh, hai độ cao công trình, không dùng quá nhiều điểm nhấn ngang nhau.'),
 dict(id='blueprint',name='Blueprint Study',palette=8,tag='Technical / wireframe',desc='Hình dây trên nền xanh mực, đường đo và lưới tọa độ. Gợi cảm giác bản thiết kế đang phân tích từng thành phần.',rule='Nét kỹ thuật sáng, nền tối; thẻ chữ dùng nền phẳng. Wireframe là bản vẽ sơ đồ, không dùng để đo thi công.'),
 dict(id='night-lab',name='Night Lab',palette=9,tag='Night / technology',desc='Mô hình khu làm việc ban đêm với các khối xanh trầm và điểm sáng nhỏ. Chuyển màu theo vai trò thay vì đảo toàn bộ palette.',rule='Giữ khối tối vẫn phân biệt ba mặt. Dùng màu sáng cho câu chính, tránh mảng neon lớn.'),
 dict(id='exploded',name='Exploded Learning',palette=1,tag='Product / exploded view',desc='Các lớp đế tách theo trục đứng, có đường nối chấm và thiết bị bên trên. Hợp diễn giải quy trình và công thức từng bước.',rule='Các lớp giữ chung trục và kích thước, chỉ tăng khoảng cách z. Đường nối đi sau vật thể.'),
]
def svg(body,w=1080,h=1920):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
def rect(x,y,w,h,fill,r=0,stroke='none',sw=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" rx="{r}" stroke="{stroke}" stroke-width="{sw}"/>'
def txt(x,y,s,size=32,color='#193A50',weight=700,anchor='start',limit=None):return ty.text(x,y,s,size,color,weight,anchor,max_width=limit)
def write(file,data):
 path=ROOT/file;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(data,encoding='utf-8')
def bg(st,p):
 s=rect(0,0,1080,1920,p['paper'])
 if st['id']=='blueprint':
  s+=''.join(f'<path d="M{x} 0v1920" stroke="{p["primary"]}" opacity=".065"/>' for x in range(0,1080,60))
  s+=''.join(f'<path d="M0 {y}h1080" stroke="{p["primary"]}" opacity=".065"/>' for y in range(0,1920,60))
 else:
  s+=f'<path d="M80 135h920M80 1760h920" stroke="{p["ink"]}" opacity=".14" stroke-width="2"/>'
 return s
def poster(st,p,kind):
 name=st['id'];ink=p['ink'];b=p['primary'];a=p['accent'];surface=p['surface'];dark=name in ('blueprint','night-lab')
 s=bg(st,p)
 s+=txt(80,104,'ISO / LEARNING STUDIO',23,ink,800)+txt(1000,104,f'0{STYLES.index(st)+1} — {kind.upper()}',20,ink,400,'end')
 titles={'hook':['Một từ nhỏ,','câu nói hay hơn.'],'lesson':['Hiểu từng phần,','nhớ cả câu.'],'quiz':['Đến lượt bạn','chọn đáp án.']}
 # Split the exploded title to leave room for numbered design markers.
 s+=txt(80,265,titles[kind][0],76,ink,800,limit=920)+txt(80,363,titles[kind][1],76,ink,800,limit=920)
 s+=txt(83,426,{'hook':'Đừng dùng “very” để nhấn mạnh “like”.','lesson':'LIKE + danh từ hoặc động từ thêm -ing.','quiz':'Đọc hai lựa chọn. Câu nào tự nhiên hơn?'}[kind],27,ink,400,limit=900)
 hero=scene(p,name)
 if name=='pastel-room':
  s+=f'<ellipse cx="540" cy="878" rx="410" ry="185" fill="{p["secondary"]}" opacity=".28"/>'
  s+=f'<g transform="translate(75 465) scale(1.03)">{hero}</g>'
 elif name=='campus':
  s+=f'<g transform="translate(73 476) scale(1.04)">{hero}</g>'
  s+=txt(90,1100,'CAMPUS MAP / LEARN SOMETHING NEW',19,ink,600)
 elif name=='blueprint':
  s+=rect(80,488,920,610,surface,10,p['secondary'],2)
  s+=f'<g transform="translate(130 510) scale(.9)">{hero}</g>'
 elif name=='night-lab':
  s+=f'<g transform="translate(80 474) scale(1.02)">{hero}</g>'
 elif name=='exploded':
  s+=f'<g transform="translate(80 456) scale(1.03)">{hero}</g>'
  s+=txt(85,1100,'LAYER 01 / UNDERSTAND THE STRUCTURE',19,b,600)
 else:s+=f'<g transform="translate(80 465) scale(1.02)">{hero}</g>'
 s+=rect(80,1150,920,430,surface,18,mix(surface,ink,.14),2)
 labels={'hook':[('CÂU CẦN SỬA','I very like it.'),('CÁCH NÓI TỰ NHIÊN','I really like it.')],'lesson':[('01 / DANH TỪ','I like music.'),('02 / V-ING','I like reading.')],'quiz':[('A / LỰA CHỌN THỨ NHẤT','I very like it.'),('B / LỰA CHỌN THỨ HAI','I really like it.')]}
 for i,(label,line) in enumerate(labels[kind]):
  y=1210+i*186
  s+=txt(120,y,label,20,ink,600)
  if i==1 and kind=='hook':s+=rect(112,y+23,840,102,mix(surface,b,.16),6)
  s+=txt(129,y+94,line,60,ink,800,limit=806)
  if kind=='hook' and i==0:s+=f'<path d="M128 {y+73}h455" stroke="{a}" stroke-width="5"/>'
  if i==0:s+=f'<path d="M120 {y+140}h840" stroke="{ink}" opacity=".14"/>'
 s+=rect(80,1620,920,90,a if dark else b,12)
 s+=txt(540,1678,{'hook':'Lưu lại để nói đúng mỗi ngày','lesson':'Đặt một câu của bạn nhé','quiz':'Bình luận A hoặc B'}[kind],29,'#142236' if dark else '#FFFFFF',700,'middle',850)
 s+=txt(80,1810,st['name'].upper(),21,ink,700)+txt(1000,1810,'ISOMETRIC / VOL. 01',19,ink,400,'end')
 return svg(s)

assets=[];comps=[];templates=[]
for p in P:
 for name in NAMES:
  file=f'assets/{p["id"]}/{name}.svg';write(file,svg(asset(p,name),480,400));assets.append(dict(name=name,palette=p['id'],file=file))
 for st in STYLES:
  file=f'compositions/{p["id"]}/{st["id"]}.svg';write(file,svg(scene(p,st['id']),900,650));comps.append(dict(style=st['id'],palette=p['id'],file=file))
 for name,label in NEW_SCENES:
  file=f'compositions/{p["id"]}/{name}.svg';write(file,svg(scene(p,name),900,650));comps.append(dict(style=name,name=label,palette=p['id'],file=file,batch=2))
for st in STYLES:
 p=P[st['palette']];write(f'backgrounds/{st["id"]}.svg',svg(bg(st,p)))
 for kind in ('hook','lesson','quiz'):
  file=f'templates/{st["id"]}-{kind}.svg';write(file,poster(st,p,kind));templates.append(dict(style=st['id'],kind=kind,file=file))
  ty.EDITABLE=True;write(f'editable/{st["id"]}-{kind}.svg',poster(st,p,kind).replace('>','>'+ty.defs(),1));ty.EDITABLE=False

# A labeled geometry sheet, independent of all template layouts.
p=P[0];d=Drawing(p,'line');d.box(0,0,0,80,80,80,p['primary'])
d.line([(0,0,0),(150,0,0)],p['primary'],2);d.line([(0,0,0),(0,150,0)],p['accent'],2);d.line([(0,0,0),(0,0,150)],p['ink'],2)
guide=rect(0,0,1440,750,p['paper'])+f'<g transform="translate(20 60)">{d.render(650,610,40)}</g>'
guide+=txt(710,115,'HỆ TRỤC ISOMETRIC',38,p['ink'],800,limit=650)
for i,line in enumerate(['X / Y: hai cạnh nghiêng 30° so với ngang.','Z: cạnh đứng, không có điểm tụ.','Cùng một đơn vị trên cả ba trục.','Mặt trên sáng, mặt phải tối hơn.','Đổ bóng cùng hướng trên mặt phẳng sàn.','Chữ chính giữ thẳng để đọc nhanh.']):guide+=txt(710,205+i*76,line,25,p['ink'],400,limit=650)
write('projection-guide.svg',svg(guide,1440,750))
proof=rect(0,0,1440,730,p['paper'])+txt(70,100,'KIỂM TRA FONT TIẾNG VIỆT',44,p['ink'],800,limit=1300)
for i,line in enumerate(['Đường đến trường, một ngày đầy cảm hứng.','Ắ Ằ Ẳ Ẵ Ặ   Ế Ề Ể Ễ Ệ   Ố Ồ Ổ Ỗ Ộ','Ớ Ờ Ở Ỡ Ợ   Ứ Ừ Ử Ữ Ự   Ý Ỳ Ỷ Ỹ Ỵ','ĐỪNG NÓI SAI. HIỂU TỪNG PHẦN, NHỚ CẢ CÂU.']):proof+=txt(70,230+i*125,line,38,p['ink'],400 if i==0 else 800,limit=1300)
write('font-proof.svg',svg(proof,1440,730));ty.save_audit()
write('palettes.json',json.dumps(P,ensure_ascii=False,indent=2))
write('manifest.json',json.dumps(dict(version=1,projection=dict(x='(x-y)*sqrt(3)/2',y='(x+y)/2-z',axesDegrees=[30,150,-90]),styles=STYLES,assets=assets,compositions=comps,templates=templates,canvas=[1080,1920],contentArea=dict(left=80,right=1000,top=180,bottom=1720),notes='Standalone toolkit; not installed into the video engine. All artwork original vector geometry. Delivery text is outlined; editable copies embed licensed fonts.'),ensure_ascii=False,indent=2))
write('sources.json',json.dumps({'artwork':'Original code-generated isometric geometry; no external images or copied illustrations.','fonts':{'family':['Be Vietnam Pro / FretWise Sans','Literata / FretWise Editorial'],'source':'https://github.com/DongDucNguyen/MobileProject/tree/7f88c8174741e56d39624f673214b2189c964198/app/assets/interface_assets/fonts/runtime','licenses':['licenses/bevietnampro-OFL.txt','licenses/literata-OFL.txt']},'reference':'Concept follows the user-requested isometric projection; substyles are art directions defined for this kit.'},ensure_ascii=False,indent=2))

cards=''.join(f'<article><a href="templates/{s["id"]}-hook.svg"><img class="poster" data-style="{s["id"]}" src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"/></a><div class="caption"><small>0{i+1} / {s["tag"]}</small><h3>{s["name"]}</h3><p>{s["desc"]}</p><p class="rule">{s["rule"]}</p><a class="edit" data-style="{s["id"]}" href="editable/{s["id"]}-hook.svg">SVG sửa chữ ↗</a></div></article>' for i,s in enumerate(STYLES))
swatches=''.join(f'<button class="swatch" data-id="{p["id"]}"><span>{"".join(f"<i style=\"background:{p[k]}\"></i>" for k in ["paper","surface","ink","primary","secondary","accent"])}</span><b>{p["name"]}</b><small>{p["primary"]} / {p["accent"]}</small></button>' for p in P)
icons=''.join(f'<a class="asset" data-name="{name}" data-new="{str(name in NEW_NAMES).lower()}" href="assets/ocean/{name}.svg" download><img src="assets/ocean/{name}.svg" alt="{name}"/><span>{name}</span>{"<small> MỚI</small>" if name in NEW_NAMES else ""}</a>' for name in NAMES)
clusters=''.join(f'<a class="cluster" data-style="{s["id"]}" href="compositions/ocean/{s["id"]}.svg" download><img src="compositions/ocean/{s["id"]}.svg" alt="{s["name"]}"/><b>{s["name"]}</b></a>' for s in STYLES)
contact=''.join(f'<div><img src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"/><p>{s["name"]}</p></div>' for s in STYLES)
page='''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Isometric / Learning Studio</title><style>
FONTS
*{box-sizing:border-box}body{margin:0;background:#F4F7FA;color:#193A50;font-family:Sans400,sans-serif}header,main,footer{max-width:1480px;margin:auto;padding:64px}header{padding-bottom:48px;border-bottom:1px solid #ccd9e2}.hero{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center}.hero img{width:100%}.eyebrow,small{font-size:12px;letter-spacing:1.5px;color:#50738b}h1{font-family:Sans800;font-weight:400;font-size:clamp(50px,6vw,92px);line-height:1.03;letter-spacing:-4px;margin:25px 0}h1 em{font-style:normal;color:#327DAD}h2{font-family:Sans700;font-weight:400;font-size:34px;letter-spacing:-1px;margin:0 0 20px}h3{font-family:Sans700;font-weight:400;font-size:24px;margin:12px 0}b,strong{font-family:Sans700;font-weight:400}p{line-height:1.75}.hero p{max-width:540px;font-size:18px}.stats{display:flex;gap:48px;flex-wrap:wrap;margin-top:32px}.stats b{font-size:30px;display:block}.stats span{font-size:13px}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}article{background:#fff;border:1px solid #d4dfe6;border-radius:16px;overflow:hidden}article img{display:block;width:100%;aspect-ratio:9/16}.caption{padding:24px}.caption small{font-size:11px;letter-spacing:.7px}.caption p{font-size:14px}.rule{border-top:1px solid #e0e8ed;padding-top:16px;color:#547084}a{color:#245d87;text-underline-offset:4px}section{margin-bottom:78px}.intro{display:grid;grid-template-columns:1fr 1fr;gap:48px}.note{padding:28px;background:#e4eef4;border-left:4px solid #327DAD}.toolbar{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin:24px 0}select{font-family:Sans400;font-size:14px;background:#fff;padding:12px;border:1px solid #bdcdda;border-radius:8px}.palettes{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}button.swatch{text-align:left;background:white;border:1px solid #d0dce5;border-radius:10px;padding:16px;cursor:pointer;font-family:Sans400;color:#193A50}.swatch.active{outline:3px solid #327DAD}.swatch span{display:flex;overflow:hidden;border-radius:5px;margin-bottom:12px}.swatch i{height:40px;flex:1}.swatch b,.swatch small{display:block}.swatch small{font-size:11px;margin-top:8px;letter-spacing:0}.assets{display:grid;grid-template-columns:repeat(6,1fr);gap:16px}.asset,.cluster{background:#fff;border:1px solid #d6e2e8;border-radius:12px;text-decoration:none;padding:16px;text-align:center}.asset img,.cluster img{display:block;width:100%}.asset span{font-size:12px}.clusters{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.cluster b{display:block;font-size:15px;margin:12px 0}.rules{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}.rules>div{border-top:3px solid #327DAD;padding-top:20px}.rules p{font-size:14px}.hint{font-size:14px;color:#557389}code{background:#e4edf3;padding:3px 6px;border-radius:4px;font-size:13px}#contact{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;background:#e3ebf1;padding:25px}#contact img{width:100%;display:block}#contact p{font-size:12px;margin:10px 0 0}.diagram{width:100%;border:1px solid #d7e2e9;border-radius:14px}footer{border-top:1px solid #cedbe4;font-size:13px}.stage{background:linear-gradient(135deg,#eef4f8,#fff);border:1px solid #d6e2e8;border-radius:20px}.cluster:hover,.asset:hover{border-color:#327DAD}@media(max-width:900px){header,main,footer{padding:30px}.hero,.intro{grid-template-columns:1fr}.hero img{max-height:350px}.grid{grid-template-columns:repeat(2,1fr)}.palettes{grid-template-columns:repeat(3,1fr)}.assets{grid-template-columns:repeat(4,1fr)}.rules{grid-template-columns:1fr}.clusters{grid-template-columns:repeat(2,1fr)}}@media(max-width:550px){h1{letter-spacing:-2px}.grid{grid-template-columns:1fr}.palettes,.assets{grid-template-columns:repeat(2,1fr)}.clusters{grid-template-columns:1fr}#contact{grid-template-columns:repeat(2,1fr);padding:14px;gap:10px}.stats{gap:24px}h2{font-size:27px}}
</style><header><div class="eyebrow">DESIGN STUDY / VECTOR TOOLKIT / VOL. 01</div><div class="hero"><div><h1>Small worlds.<br><em>Clear ideas.</em></h1><p>Bộ đồ họa Isometric cho nội dung học tập: chiều sâu có quy tắc, màu sắc có chủ đích và những mô hình nhỏ giúp kể chuyện dễ hiểu hơn.</p></div><div class="stage"><img src="compositions/ocean/ocean-desk.svg" alt="Mô hình bàn học isometric xanh biển"/></div></div><div class="stats"><span><b>06</b>nhánh phong cách</span><span><b>12</b>bảng màu</span><span><b>24</b>đồ vật gốc</span><span><b>72</b>cụm phối sẵn</span><span><b>18</b>bố cục dọc 9:16</span></div></header><main>
<section class="intro"><div><h2>01 / Phân tích ngôn ngữ hình</h2><p>Isometric tạo chiều sâu bằng phép chiếu song song: các cạnh cùng phương luôn song song, không thu nhỏ theo khoảng cách. Ba trục có cùng tỷ lệ; trong bộ này, hai trục sàn nghiêng 30° so với ngang và trục đứng thẳng.</p><p>Khối đặc giúp nhận diện đồ vật; wireframe giúp giải thích cấu trúc; mô hình cắt phòng kể bối cảnh; hình tách lớp diễn tả trình tự. Sáu nhánh dưới đây là các hướng phối cho bộ mẫu, không phải sáu tiêu chuẩn kỹ thuật.</p></div><div class="note"><b>Điều làm một bố cục tốt hơn</b><p>Một cụm hình chính → một thẻ bài học → một hành động. Hình có chiều sâu nhưng chữ vẫn nằm trên mặt phẳng màn hình. Màu đậm tập trung vào vật chủ đạo và nút, nền và khối phụ dùng sắc độ dịu.</p><p>Không đặt nhiều đồ vật đồng cỡ cạnh nhau. Thống nhất hướng sáng, độ dày cạnh và hệ trục trước khi thêm chi tiết.</p></div></section>
<section><h2>02 / Hệ trục & ánh sáng</h2><img class="diagram" src="projection-guide.svg" alt="Sơ đồ hệ trục và nguyên tắc ánh sáng"/><p class="hint">Tọa độ: screenX = (x − y) × √3/2; screenY = (x + y)/2 − z. Đây là minh họa vector cách điệu; sắc độ mặt được thiết kế, không mô phỏng vật lý.</p></section>
<section><h2>03 / Sáu nhánh phong cách</h2><div class="toolbar"><label for="scene">Loại cảnh</label><select id="scene"><option value="hook">Mở đầu / sửa lỗi</option><option value="lesson">Thẻ ghi nhớ</option><option value="quiz">Câu hỏi A/B</option></select></div><div class="grid">CARDS</div></section>
<section><h2>04 / Bảng màu có kiểm soát</h2><p>Token: nền → bề mặt → chữ → màu chính → màu phụ → điểm nhấn. Mỗi đồ vật tự suy ra mặt sáng và mặt tối từ màu gốc. Các bảng tối là biến thể riêng; không đảo ảnh tự động.</p><div class="palettes">SWATCHES</div></section>
<section><h2>05 / Thư viện đồ vật</h2><div class="toolbar"><label for="palette">Phối màu đồ vật & cụm</label><select id="palette">OPTIONS</select><span class="hint">24 đồ vật × 12 màu = 288 SVG</span></div><p class="hint">Bấm hình để tải SVG nền trong suốt. PNG tương ứng ở png/assets/. Các mẫu dọc dùng palette đã chọn sẵn cho từng phong cách.</p><div class="assets">ICONS</div></section>
<section><h2>06 / Sáu cụm phối sẵn</h2><p>72 cụm = 6 cấu trúc × 12 bảng màu. Mỗi SVG giữ các mặt và đường nét dưới dạng vector để bạn tách lớp. Thư mục png/compositions có bản ảnh trong suốt 900 × 650.</p><div class="clusters">CLUSTERS</div></section>
<section><h2>07 / Áp dụng vào video</h2><div class="rules"><div><b>Đặt để theo chiều sâu</b><p>Vẽ sàn trước, tường sau, đồ vật xa rồi đồ vật gần. Để cụm hình trong vùng y≈465…1120; thẻ chữ y=1150…1580; lời kêu gọi y=1620…1710. Kiểm tra vùng che của nền tảng trước khi đăng.</p></div><div><b>Chuyển động đề xuất</b><p>Đồ vật đi lên theo trục z trong 240–360 ms, không kéo méo mặt khối. Exploded View tăng khoảng cách giữa các lớp theo trục z. Giữ cảnh bài học đủ lâu để đọc, không xoay chữ theo mặt sàn. Bộ này gồm hình tĩnh và mã nguồn, chưa có animation dựng sẵn.</p></div><div><b>Chữ & khả năng đọc</b><p>Be Vietnam Pro cho tiêu đề và nội dung. SVG dùng chữ dạng đường nét để giữ dấu tiếng Việt trên các công cụ; editable/ giữ text và nhúng font. Đáp án luôn có nhãn và gạch bỏ, không dựa riêng vào màu.</p></div></div></section>
<section><h2>08 / Tờ tổng hợp</h2><div id="contact">CONTACT</div></section>
<section><h2>09 / Kiểm tra font & tái sử dụng</h2><a href="font-proof.svg"><img class="diagram" src="font-proof.svg" alt="Bảng kiểm tra font tiếng Việt"/></a><p><code>assets/</code> 288 hình · <code>compositions/</code> 72 cụm · <code>templates/</code> 18 mẫu · <code>editable/</code> 18 mẫu sửa chữ · <code>backgrounds/</code> 6 nền · <code>png/</code> bản raster.</p><p>Sửa bảng màu trong <code>build.py</code>, hình học trong <code>geometry.py</code>. Chạy <code>python Isometric-style/build.py</code> rồi <code>node Isometric-style/export.mjs</code> từ thư mục Video. Python cần fontTools; xuất PNG dùng browser renderer sẵn có trong dự án. Bộ này là thư viện độc lập, chưa đăng ký thành theme trong engine video.</p><p>Font và giấy phép nằm tại <code>fonts/</code> và <code>licenses/</code>; nguồn được ghi trong <code>sources.json</code>. Không cần mạng để xem hoặc dựng lại khi đã có công cụ.</p></section>
</main><footer>ISOMETRIC / LEARNING STUDIO — Hình học vector được dựng riêng bằng code. Không dùng ảnh tải mạng hoặc mô hình 3D bên ngoài.</footer><script>
const pal=document.querySelector('#palette');function choose(id){pal.value=id;document.querySelectorAll('.swatch').forEach(b=>{b.classList.toggle('active',b.dataset.id===id);b.setAttribute('aria-pressed',String(b.dataset.id===id))});document.querySelectorAll('.asset').forEach(a=>{const src='assets/'+id+'/'+a.dataset.name+'.svg';a.href=src;a.querySelector('img').src=src});document.querySelectorAll('.cluster').forEach(a=>{const src='compositions/'+id+'/'+a.dataset.style+'.svg';a.href=src;a.querySelector('img').src=src})}pal.onchange=()=>choose(pal.value);document.querySelectorAll('.swatch').forEach(b=>b.onclick=()=>choose(b.dataset.id));choose('ocean');document.querySelector('#scene').onchange=e=>{document.querySelectorAll('.poster').forEach(img=>{img.src='templates/'+img.dataset.style+'-'+e.target.value+'.svg';img.parentElement.href=img.src});document.querySelectorAll('.edit').forEach(a=>a.href='editable/'+a.dataset.style+'-'+e.target.value+'.svg')};
</script></html>'''
for key,value in [('FONTS',ty.css()),('CARDS',cards),('SWATCHES',swatches),('ICONS',icons),('CLUSTERS',clusters),('CONTACT',contact),('OPTIONS',''.join(f'<option value="{p["id"]}">{p["name"]}</option>' for p in P))]:page=page.replace(key,value)
page=page.replace('<b>24</b>đồ vật gốc','<b>48</b>đồ vật gốc').replace('<b>72</b>cụm phối sẵn','<b>144</b>cụm phối sẵn')
page=page.replace('24 đồ vật × 12 màu = 288 SVG','48 đồ vật × 12 màu = 576 SVG').replace('288 hình','576 hình').replace('72 cụm','144 cụm').replace('144 cụm = 6 cấu trúc','144 cụm = 12 cấu trúc').replace('06 / Sáu cụm phối sẵn','06 / Cụm cảnh phối sẵn')
page=page.replace('<div class="assets">','<div class="toolbar"><label><input id="new-only" type="checkbox"> Chỉ xem 24 đồ vật mới</label><span class="hint">Bản mở rộng 02: học tập, thu âm, thiết bị, nội thất và di chuyển.</span></div><div class="assets">')
newclusters=''.join(f'<a class="cluster" data-style="{name}" href="compositions/ocean/{name}.svg" download><img src="compositions/ocean/{name}.svg" alt="{label}"/><b>{label}</b></a>' for name,label in NEW_SCENES)
page=page.replace('<div class="clusters">','<h3>Mới / 6 cụm cảnh bổ sung</h3><div id="new-compositions" class="clusters">'+newclusters+'</div><h3>Cụm cảnh nền tảng</h3><div class="clusters">',1)
page=page.replace('</script>',"document.querySelector('#new-only').onchange=e=>document.querySelectorAll('.asset').forEach(a=>a.hidden=e.target.checked&&a.dataset.new!=='true');</script>")
page=page.replace('</style>','[hidden]{display:none!important}.asset,.cluster{background:#f0f5f8}.asset small{display:block;margin-top:6px;font-family:Sans700;font-size:10px;color:#327DAD}#new-compositions{padding:20px;background:#e4eef4;border-radius:14px;margin-bottom:36px}</style>')
page=page.replace('DESIGN STUDY / VECTOR TOOLKIT / VOL. 01','DESIGN STUDY / VECTOR TOOLKIT / EXPANSION 02')
write('index.html',page)
axes=[project(1,0,0),project(0,1,0),project(0,0,1)]
lengths=[math.hypot(*v) for v in axes]
angles=[math.degrees(math.atan2(v[1],v[0])) for v in axes]
assert all(abs(v-1)<1e-12 for v in lengths), 'Isometric axes must have equal scale'
assert all(abs(a-b)<1e-10 for a,b in zip(angles,[30,150,-90])), 'Projection angle mismatch'
write('geometry-check.json',json.dumps({'axisLengths':lengths,'axisAnglesDegrees':angles,'equalScale':True,'assetNamesUnique':len(set(NAMES))==len(NAMES)},indent=2))
print(f'Built {len(assets)} assets, {len(comps)} compositions, {len(templates)} templates, 6 backgrounds.')
