"""Generate the high-school art library. Requires Python 3 + fontTools.

Reference artwork and fonts are attributed in sources.json and licenses/.
"""
from pathlib import Path
import json, math, html

ROOT = Path(__file__).resolve().parent
palettes = [
 ('notebook-blue','Notebook Blue','#F7F2E7','#193B66','#3679D6','#F7CA51','#E45858'),
 ('cherry-cream','Cherry Cream','#FFF1DD','#522638','#C53249','#F2B5BC','#476B56'),
 ('varsity-green','Varsity Green','#F4EEDB','#193D33','#287353','#E8B94E','#CE6245'),
 ('midnight-team','Midnight Team','#182B4B','#FFF4DC','#8BB5EE','#F4C95D','#FF9F9B'),
 ('lavender-club','Lavender Club','#F4EEFF','#392B59','#9574C9','#FFBE85','#C85688'),
 ('mint-lab','Mint Lab','#EAF5E9','#244C44','#4D9984','#F3CE63','#DA786C'),
 ('bubblegum','Bubblegum','#FFF0F4','#582C52','#E579AE','#90CFDC','#7865B5'),
 ('sunny-desk','Sunny Desk','#FFF6D8','#4B3928','#EA9B35','#7EB4A3','#D76046'),
 ('chalk-night','Chalk Night','#203F39','#F9F1DA','#A8D6C0','#F1CE73','#EE9C9C'),
 ('zine-mono','Zine Mono','#F2EFE7','#262626','#686868','#E4F36B','#BA3F37'),
 ('electric-recess','Electric Recess','#F3F2FF','#302457','#7860D3','#D7EC67','#E47751'),
 ('terracotta-paper','Terracotta Paper','#F2E4CF','#55372F','#BB6447','#AAC0A0','#9F6895'),
 ('ocean-blue','Ocean Blue · Xanh nước biển','#EFF8FF','#123653','#087DBB','#A9E4F5','#426CC5'),
 ('sessions-cobalt','Art Club · Cobalt','#F4F6FB','#20263A','#3457D5','#C5B5EC','#15756E'),
 ('sessions-night','Art Club · Night','#171C2B','#F2F4FC','#6E8CFF','#C5B5EC','#75D3C4'),
]
P=[dict(zip(['id','name','paper','ink','primary','accent','secondary'],p)) for p in palettes]
styles=[
 dict(id='notebook',name='Notebook Doodle',palette=0,tag='Ghi chép • gần gũi • nhanh',desc='Giấy kẻ ngang, lề đỏ, nét bút hơi lệch và ô ghi chú. Hợp giải thích công thức, sửa lỗi và lời nhắc.',rule='Giữ chữ thẳng; chỉ xoay giấy hoặc sticker 2–4°. Dùng mũi tên để dẫn mắt.'),
 dict(id='varsity',name='Varsity Club',palette=2,tag='Thể thao • chắc khỏe • thi đua',desc='Huy hiệu, sọc áo đội, chữ serif đậm và bố cục cân xứng lấy cảm hứng từ câu lạc bộ trường.',rule='Một huy hiệu chính, chữ tiêu đề ngắn. Dùng số vòng hoặc điểm để tạo nhịp.'),
 dict(id='scrapbook',name='Soft Scrapbook',palette=4,tag='Giấy cắt • dịu • cá nhân',desc='Giấy xé, băng dính, khung ảnh và những mảng màu chồng lớp như sổ lưu bút.',rule='Tối đa ba lớp giấy. Chừa khoảng trống quanh câu học; không phủ texture lên chữ.'),
 dict(id='chalk',name='After-class Chalk',palette=8,tag='Bảng phấn • tập trung • giải thích',desc='Nền xanh đậm, nét phấn sáng, đường gạch và hình học đơn giản gợi giờ tự học sau lớp.',rule='Dùng màu sáng cho chữ. Nét trang trí mờ hơn nội dung; chỉ một màu nhấn mỗi câu.'),
 dict(id='zine',name='Copy-room Zine',palette=9,tag='Photocopy • thô • cá tính',desc='Mảng đen trắng tương phản, chấm in, mép răng cưa và nhãn giấy cắt tạo cảm giác báo tường DIY.',rule='Mảng chữ chính sạch; độ thô nằm ở mép và vùng phụ. Một nhãn màu neon làm điểm nhấn.'),
 dict(id='pop',name='Sticker Pop',palette=12,tag='Xanh biển • trắng lạnh • sticker',desc='Phối Ocean Blue: nền trắng lạnh, chữ navy, thẻ trắng và điểm nhấn xanh biển. Các mảng nền dùng xanh nhạt để nhường sự chú ý cho câu bài học.',rule='Một màu chính là xanh biển. Xanh nhạt dành cho nền và đáp án; màu đậm dành cho chữ và nút. Không phối thêm cam, tím hoặc vàng neon.'),
 dict(id='sessions-light',name='Art Club / Cobalt',palette=13,tag='Editorial • photocopy • hiện đại',desc='Tham khảo MobileProject: nền trắng lạnh, cobalt và lilac, collage guitar photocopy, tiêu đề sans đậm và một dòng serif biên tập.',rule='Collage bốn lớp có vùng riêng; nội dung và tiêu đề thẳng hàng, không chồng lên artwork.'),
 dict(id='sessions-night',name='Art Club / Night',palette=14,tag='Xanh mực • tương phản • tự học',desc='Biến thể đêm dùng nền xanh mực, panel xanh đậm và cobalt sáng. Giữ nhịp tạp chí và ảnh cắt dán của Art Club Sessions.',rule='Đổi màu theo vai trò, không đảo màu ảnh. Nhãn lilac đi với mực tối; nút sáng đi với chữ xanh mực.'),
]

def svg(body,w=256,h=256):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
def text(x,y,s,size=32,fill='var(--ink)',weight=700,anchor='start',family='Arial, sans-serif'):
 return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}">{html.escape(s)}</text>'
def shape(n):
 # Shared geometry uses five replaceable color tokens. All artwork is original.
 items={
 'star': '<path d="m128 24 28 65 71 7-54 47 17 70-62-37-62 37 17-70-54-47 71-7Z" fill="A"/>',
 'sparkles':'<path d="M115 30Q115 112 33 119Q115 125 115 215Q123 125 211 119Q123 112 115 30Z" fill="A"/><path d="m207 24 6 23 22 6-22 7-6 23-7-23-22-7 22-6Z" fill="B"/>',
 'lightning':'<path d="m135 20-74 119h57l-12 97 88-137h-60l27-79Z" fill="A"/>',
 'heart':'<path d="M128 218C95 190 23 143 23 87C23 25 101 24 128 75C156 24 233 25 233 87C233 143 161 190 128 218Z" fill="C"/>',
 'smiley':'<circle cx="128" cy="128" r="91" fill="A"/><path d="M77 143Q128 212 179 143" fill="none"/><path d="M94 88v20m68-20v20"/>',
 'flower':'<path d="M128 74C72-25 24 86 76 113C-25 134 58 220 100 177C101 278 211 226 176 174C275 166 218 62 174 91C208-8 94-4 128 74Z" fill="C"/><circle cx="130" cy="129" r="30" fill="A"/>',
 'arrow-curve':'<path d="M32 203C10 78 134 31 213 89m-52-11 52 11-22-47" fill="none" stroke-width="12"/>',
 'arrow-zigzag':'<path d="m28 188 64-64 36 25 88-95m-49 7 49-7-1 51" fill="none" stroke-width="12"/>',
 'underline':'<path d="M23 119Q108 89 232 114M32 143Q139 118 215 139" fill="none" stroke-width="12"/>',
 'circle-mark':'<path d="M210 73C147 2 14 61 31 145C48 232 239 212 227 116C216 39 87 29 55 76" fill="none" stroke-width="9"/>',
 'check':'<circle cx="128" cy="128" r="95" fill="B"/><path d="m66 130 43 45 82-96" fill="none" stroke-width="15"/>',
 'cross':'<path d="m64 60 129 136M190 60 68 198" fill="none" stroke-width="24"/>',
 'pencil':'<g transform="rotate(35 128 128)"><path d="M101 57h54v137l-27 43-27-43Z" fill="A"/><path d="M101 57V29h54v28" fill="C"/><path d="m101 194 27 43 27-43Z" fill="P"/><path d="m118 220 10 17 10-17"/><path d="M128 67v113"/></g>',
 'notebook':'<rect x="54" y="29" width="154" height="199" rx="10" fill="B"/><path d="M83 29v199"/><path d="M35 57h35m-35 41h35m-35 41h35m-35 41h35"/><path d="M108 86h73m-73 30h60m-60 30h73" stroke="P"/>',
 'book':'<path d="M128 61Q75 23 22 47v153q55-22 106 16 51-38 106-16V47Q181 23 128 61Z" fill="P"/><path d="M128 61v155M45 84l60 14m-60 20 60 14m46-34 60-14m-60 48 60-14"/>',
 'paperclip':'<path d="m99 162 56-79c28-38-5-65-34-29l-62 85c-42 59 18 109 60 54l72-100c28-38-19-71-42-35l-64 88" fill="none" stroke-width="12"/>',
 'scissors':'<circle cx="70" cy="186" r="30" fill="C"/><circle cx="179" cy="186" r="30" fill="C"/><path d="m90 162 89-128-39 117M159 162 70 34l39 117" fill="P"/><circle cx="125" cy="139" r="7"/>',
 'ruler':'<g transform="rotate(-28 128 128)"><rect x="24" y="91" width="208" height="73" rx="5" fill="A"/><path d="M51 92v34m28-34v21m28-21v34m28-34v21m28-21v34m28-34v21"/></g>',
 'tape':'<path d="m26 67 19 10 10-14 15 11 17-12 17 10 17-13 17 10 18-12 17 10 20-12 13 13 22-4-8 27 9 23-9 22 8 24-22-6-17 12-19-10-18 13-17-10-17 12-17-10-20 12-18-11-20 11 7-26-8-22 8-24Z" fill="A" stroke="none" opacity=".8"/>',
 'torn-note':'<path d="m36 30 19 8 19-9 19 8 19-8 19 8 19-8 20 8 19-8 22 8-6 186-21-8-18 10-20-9-20 9-20-9-21 10-19-9-23 9Z" fill="P"/><path d="M65 83h121M65 119h110M65 155h121" stroke="B"/>',
 'sticky-note':'<path d="M35 36h186v143l-49 44H35Z" fill="A"/><path d="m172 223 2-46 47 2" fill="P"/>',
 'photo-frame':'<g transform="rotate(-6 128 128)"><path d="M35 24h184v213H35Z" fill="P"/><path d="M51 42h152v140H51Z" fill="B"/><circle cx="157" cy="79" r="20" fill="A"/><path d="m52 174 51-69 43 51 25-33 32 51" fill="C"/></g>',
 'speech':'<path d="M40 38h176q16 0 16 16v117q0 16-16 16h-97l-58 43 8-43H40q-16 0-16-16V54q0-16 16-16Z" fill="P"/><path d="M64 91h126M64 127h88"/>',
 'thought':'<path d="M55 157C-5 128 21 66 64 68C51 9 132 13 148 48C196 9 248 73 215 101C265 148 192 200 161 170C136 205 76 198 55 157Z" fill="P"/><circle cx="48" cy="211" r="14" fill="P"/>',
 'burst':'<path d="m128 16 19 44 44-27-5 52 53 2-33 40 33 38-53 7 5 52-44-27-19 44-22-43-44 26 6-51-53-8 33-38-33-40 53-2-6-52 44 27Z" fill="A"/>',
 'shield':'<path d="m128 25 88 35v77q0 57-88 97-88-40-88-97V60Z" fill="B"/><path d="m128 56 60 24v55q0 37-60 68-60-31-60-68V80Z" fill="A"/>',
 'pennant':'<path d="M44 24v210"/><path d="m48 35 180 62-180 63Z" fill="C"/><path d="M75 64v68l95-34Z" fill="A"/>',
 'medal':'<path d="m74 24 54 89 54-89h-41l-13 31-13-31Z" fill="C"/><circle cx="128" cy="156" r="72" fill="A"/><circle cx="128" cy="156" r="50" fill="none"/>',
 'atom':'<g fill="none" stroke="B"><ellipse cx="128" cy="128" rx="104" ry="39"/><ellipse cx="128" cy="128" rx="104" ry="39" transform="rotate(60 128 128)"/><ellipse cx="128" cy="128" rx="104" ry="39" transform="rotate(120 128 128)"/></g><circle cx="128" cy="128" r="18" fill="A"/>',
 'planet':'<circle cx="128" cy="128" r="66" fill="C"/><ellipse cx="128" cy="128" rx="112" ry="31" transform="rotate(-28 128 128)" fill="none" stroke="B"/><path d="m178 28 5 14 15 5-15 5-5 15-5-15-15-5 15-5Z" fill="A"/>',
 'headphones':'<path d="M44 149V111a84 84 0 0 1 168 0v38" fill="none" stroke-width="18"/><rect x="29" y="118" width="46" height="88" rx="18" fill="B"/><rect x="181" y="118" width="46" height="88" rx="18" fill="B"/>',
 'basketball':'<circle cx="128" cy="128" r="97" fill="C"/><path d="M31 128h194M128 31v194M60 60q118 68 0 136M196 60q-118 68 0 136" fill="none"/>',
 'leaf':'<path d="M45 210C-10 92 130 28 221 31C223 155 150 239 45 210Z" fill="B"/><path d="M31 228 186 66M90 169l-7-53m42 19 53 2" fill="none"/>',
 'rainbow':'<path d="M30 208V135a98 98 0 0 1 196 0v73h-35v-73a63 63 0 0 0-126 0v73Z" fill="C"/><path d="M65 208v-73a63 63 0 0 1 126 0v73h-32v-73a31 31 0 0 0-62 0v73Z" fill="A"/>',
 'ticket':'<path d="M29 52h198v52a24 24 0 0 0 0 48v52H29v-52a24 24 0 0 0 0-48Z" fill="A"/><path d="M171 56v144" stroke-dasharray="8 9"/>',
 'checklist':'<rect x="40" y="26" width="176" height="207" rx="8" fill="P"/><path d="m60 75 10 10 17-23m-27 66 10 10 17-23m-27 66 10 10 17-23M108 76h82m-82 52h82m-82 52h61" fill="none"/>',
 }
 return items[n] if n else list(items)

def art(name,p):
 s=shape(name)
 for token,key in [('A','accent'),('B','primary'),('C','secondary'),('P','paper')]: s=s.replace(f'"{token}"',f'"{p[key]}"')
 return f'<g stroke="{p["ink"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">{s}</g>'
def placed(name,p,x,y,size=120,rot=0):
 return f'<g transform="translate({x} {y}) rotate({rot} {size/2} {size/2}) scale({size/256})">{art(name,p)}</g>'
def bg(style,p,w=1080,h=1920):
 paper,ink,b,a=p['paper'],p['ink'],p['primary'],p['accent']
 s=f'<rect width="{w}" height="{h}" fill="{paper}"/>'
 if style=='notebook':
  s+=''.join(f'<path d="M0 {y}H{w}" stroke="{b}" opacity=".18" stroke-width="2"/>' for y in range(90,h,60))
  s+=f'<path d="M95 0V{h}" stroke="{p["secondary"]}" opacity=".4" stroke-width="3"/>'
 elif style=='varsity':
  s+=f'<path d="M0 60H{w}M0 {h-60}H{w}" stroke="{b}" stroke-width="30"/><path d="M0 90H{w}M0 {h-90}H{w}" stroke="{b}" stroke-width="5"/>'
 elif style=='scrapbook':
  s+=f'<path d="M0 0h370l-35 90 27 92-44 100 24 105-35 98L0 530Z" fill="{b}" opacity=".18"/><path d="m{w-270} {h} 21-120-30-85 30-97 249-67v369Z" fill="{p["secondary"]}" opacity=".3"/>'
 elif style=='chalk':
  s+=f'<rect x="26" y="26" width="{w-52}" height="{h-52}" rx="12" fill="none" stroke="{ink}" stroke-width="3" opacity=".5"/>'
  s+=''.join(f'<path d="m{45+(i*73)%w} {50+(i*137)%(h-100)} 34 2" stroke="{ink}" opacity=".065" stroke-width="3"/>' for i in range(110))
 elif style=='zine':
  s+=f'<path d="M0 0h{w}v88L0 130Z" fill="{ink}"/>'
  s+=''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="{ink}" opacity=".24"/>' for x in range(25,w,22) for y in list(range(145,235,22))+list(range(h-210,h-100,22)))
 elif style=='pop':
  s+=''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="{b}" opacity=".09"/>' for x in range(28,w,54) for y in range(28,h,54))
 return s

def poster(st,p,kind):
 s=bg(st['id'],p); ink=p['ink']; paper=p['paper']; accent=p['accent']
 serif='Georgia, serif' if st['id']=='varsity' else 'Arial, sans-serif'
 s+=text(100,220,'ENGLISH CLUB / 01',28,ink,700)
 s+=placed({'notebook':'pencil','varsity':'shield','scrapbook':'flower','chalk':'atom','zine':'lightning','pop':'smiley'}[st['id']],p,775,240,170,-8)
 s+=text(100,365,{'hook':'ĐỪNG NÓI','lesson':'GHI NHỚ NHÉ!','quiz':'THỬ SỨC NÀO!'}[kind],66,ink,900,family=serif)
 s+=text(100,446,{'hook':'“I very like it”','lesson':'LIKE + danh từ / V-ing','quiz':'Bạn chọn câu nào?'}[kind],48,ink,700)
 if st['id']=='pop': s+=f'<rect x="112" y="542" width="832" height="650" rx="28" fill="{ink}"/>'
 s+=f'<rect x="100" y="530" width="832" height="650" rx="{28 if st["id"]=="pop" else 3}" fill="{paper}" stroke="{ink}" stroke-width="5"/>'
 if st['id']=='scrapbook': s+=placed('tape',p,400,475,200,-5)
 if st['id']=='varsity': s+=f'<path d="M125 555h782v600H125Z" fill="none" stroke="{ink}" stroke-width="2"/>'
 if kind=='hook':
  s+=text(150,650,'SỬA MỘT CHÚT',25,ink)
  s+=text(150,770,'I very like it.',55,ink)
  s+=f'<path d="m145 745 530 8" stroke="{p["secondary"]}" stroke-width="7"/>'
  s+=f'<rect x="142" y="850" width="745" height="115" fill="{accent}"/>'
  s+=text(165,925,'I really like it.',57,'#262626')
  s+=text(150,1085,'Mình thật sự thích nó.',36,ink,400)
 elif kind=='lesson':
  for y,label,line in [(630,'01 / DANH TỪ','I like music.'),(840,'02 / V-ING','I like reading.')]:
   s+=text(150,y,label,26,ink)+text(150,y+88,line,57,ink)
  s+=text(150,1110,'really → nhấn mạnh mức độ thích',30,ink,400)
 else:
  for y,label,line in [(640,'A','I very like it.'),(900,'B','I really like it.')]:
   s+=f'<rect x="145" y="{y-55}" width="75" height="75" rx="12" fill="{accent}"/>'
   s+=text(182,y,label,42,'#262626',900,'middle')+text(150,y+115,line,54,ink)
 s+=placed('arrow-curve',p,100,1220,160,20)
 s+=text(290,1320,{'hook':'Đổi “very” thành “really”.','lesson':'Lưu lại để ôn bài nhé.','quiz':'Bình luận A hoặc B nhé!'}[kind],34,ink)
 s+=placed('star',p,755,1350,110,12)+placed('underline',p,310,1370,300)
 s+=text(100,1600,st['name'].upper(),23,ink)
 s+=text(100,1650,'HỌC MỘT CHÚT • NHỚ MỘT LÂU',24,ink,400)
 return svg(s,1080,1920)

def write(path,content):
 f=ROOT/path; f.parent.mkdir(parents=True,exist_ok=True); f.write_text(content,encoding='utf-8')

import compositions
import typography
text=typography.text
compositions.setup((text,placed,svg,bg))
poster=compositions.poster
clusters=[]
for p in P:
 for st in styles:
  f=f'compositions/{p["id"]}/{st["id"]}.svg'
  write(f,svg(compositions.cluster(st['id'],p),460,340))
  clusters.append(dict(style=st['id'],palette=p['id'],file=f))
assets=[]
for p in P:
 for n in shape(None):
  file=f'assets/{p["id"]}/{n}.svg'; write(file,svg(art(n,p))); assets.append(dict(name=n,palette=p['id'],file=file))
layouts=[]
for st in styles:
 p=P[st['palette']]
 write(f'backgrounds/{st["id"]}.svg',svg(bg(st['id'],p),1080,1920))
 for kind in ['hook','lesson','quiz']:
  f=f'templates/{st["id"]}-{kind}.svg'; write(f,poster(st,p,kind)); layouts.append(dict(style=st['id'],kind=kind,file=f))
  typography.EDITABLE=True
  editable=poster(st,p,kind).replace('>', '>'+typography.defs(), 1)
  write(f'editable/{st["id"]}-{kind}.svg',editable)
  typography.EDITABLE=False
write('palettes.json',json.dumps(P,ensure_ascii=False,indent=2))
write('manifest.json',json.dumps(dict(version=3,styles=styles,assets=assets,compositions=clusters,templates=layouts,safeArea=dict(x=100,y=200,width=832,height=1460),notes='Outlined SVG in templates; editable embedded-font copies in editable. Independent samples, not installed engine themes. Edge decorations extend beyond the content safe area.'),ensure_ascii=False,indent=2))

cards=''.join(f'<article><img src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"/><div><small>0{i+1} / {s["tag"]}</small><h3>{s["name"]}</h3><p>{s["desc"]}</p><p class="rule">{s["rule"]}</p><a href="templates/{s["id"]}-lesson.svg">Thẻ kiến thức ↗</a> · <a href="templates/{s["id"]}-quiz.svg">Câu hỏi ↗</a></div></article>' for i,s in enumerate(styles))
swatches=''.join(f'<button class="palette" data-id="{p["id"]}"><span>{"".join(f"<i style=\"background:{p[k]}\"></i>" for k in ["paper","ink","primary","accent","secondary"])}</span><b>{p["name"]}</b><small>{" / ".join(p[k] for k in ["paper","ink","primary","accent","secondary"])}</small></button>' for p in P)
icons=''.join(f'<a class="asset" href="assets/{P[0]["id"]}/{n}.svg" download><img src="assets/{P[0]["id"]}/{n}.svg" alt="{n}"/><span>{n}</span></a>' for n in shape(None))
page='''<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>High School Art — Bộ mẫu đồ họa</title><style>
*{box-sizing:border-box}body{margin:0;background:#f5f0e5;color:#272e37;font-family:Arial,sans-serif}header,main,footer{max-width:1440px;margin:auto;padding:56px}header{border-bottom:2px solid #272e37;padding-bottom:42px}.eyebrow{font-size:12px;letter-spacing:3px;font-weight:bold}h1{font-family:Georgia,serif;font-size:clamp(55px,7vw,100px);line-height:.94;letter-spacing:-4px;margin:30px 0}h1 em{color:#316852}header p{max-width:710px;font-size:19px;line-height:1.6}.stamp{display:inline-block;background:#f1cf56;padding:10px 18px;border:2px solid;transform:rotate(-3deg);font-weight:bold}.stats{display:flex;gap:32px;margin-top:32px;font-size:14px}.stats b{font-size:28px;display:block}h2{font-family:Georgia,serif;font-size:38px;margin:0 0 18px}section{margin-bottom:72px}p{line-height:1.65}.intro{display:grid;grid-template-columns:1.2fr 1fr;gap:60px}.note{background:#e3eadc;padding:24px;border-left:4px solid #316852}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}article{background:#fffaf0;border:1px solid #b9b3a7}article>img{width:100%;display:block;aspect-ratio:9/16}article>div{padding:24px}article small{font-size:11px;letter-spacing:1px}h3{font-size:24px;margin:12px 0}article p{font-size:14px}.rule{border-top:1px solid #ddd1bd;padding-top:16px;color:#5a625c}a{color:inherit;text-underline-offset:4px;font-size:13px}.palettes{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.palette{cursor:pointer;text-align:left;background:#fffaf0;border:1px solid #b9b3a7;padding:16px;color:#272e37}.palette.active{outline:3px solid #316852}.palette span{display:flex;margin-bottom:12px}.palette i{height:44px;flex:1}.palette b,.palette small{display:block}.palette small{margin-top:8px;font-size:10px}.assets{display:grid;grid-template-columns:repeat(6,1fr);gap:16px}.asset{padding:16px;text-decoration:none;text-align:center;background:#fffaf0;border:1px solid #d8d0bf}.asset img{width:100%;display:block}.asset span{font-size:12px}.rules{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.rules div{border-top:3px solid;padding-top:16px}.rules p{font-size:14px}code{background:#e7e0d1;padding:3px 6px}footer{border-top:2px solid;font-size:13px}.toolbar{display:flex;align-items:center;gap:18px;margin:20px 0}select{padding:10px;border:1px solid;background:#fffaf0}#contact{display:grid;grid-template-columns:repeat(6,1fr);gap:14px;padding:28px;background:#e7e0d1}#contact img{width:100%;display:block}#contact p{font-size:11px;margin:8px 0 0}.hint{color:#61675f;font-size:14px}@media(max-width:850px){header,main,footer{padding:28px}.grid,.palettes{grid-template-columns:repeat(2,1fr)}.intro,.rules{grid-template-columns:1fr}.assets{grid-template-columns:repeat(3,1fr)}#contact{grid-template-columns:repeat(3,1fr)}.stats{gap:20px;flex-wrap:wrap}}@media(max-width:500px){.grid,.palettes{grid-template-columns:1fr}h1{letter-spacing:-2px}.assets{grid-template-columns:repeat(2,1fr)}}
</style><header><div class="eyebrow">VISUAL STUDY / ORIGINAL ASSET LIBRARY / VOL. 01</div><h1>High school<br><em>art club.</em></h1><span class="stamp">A LITTLE MESS. A LOT OF IDEAS.</span><p>Bộ đồ họa lấy cảm hứng từ sổ tay, báo tường, câu lạc bộ và góc tự học. Giữ tinh thần thủ công của tuổi học trò, với vùng chữ rõ ràng cho nội dung giáo dục.</p><div class="stats"><div><b>06</b>nhánh phong cách</div><div><b>12</b>bảng màu</div><div><b>36</b>hình gốc × 12 màu</div><div><b>18</b>bố cục 9:16</div></div></header><main>
<section class="intro"><div><h2>01 / Ngôn ngữ tạo hình</h2><p>Đây là một hướng mỹ thuật được thiết kế cho bộ mẫu này, không phải tên của một trường phái chuẩn hóa. Điểm chung là cảm giác tự tay làm: hình hơi lệch, đường viền có cá tính, giấy chồng lớp và các dấu ghi chú giàu biểu cảm.</p><p>Hình học đơn giản giữ tài nguyên nhẹ và dễ chỉnh bằng SVG. Sự “ngẫu hứng” nằm ở đồ trang trí; câu bài học vẫn thẳng hàng, tương phản tốt và đọc được trên màn hình nhỏ.</p></div><div class="note"><b>Công thức phối đề xuất</b><p>70% nền giấy + 20% mực/chữ + 10% màu nhấn. Một bố cục dùng một phong cách chính, tối đa hai sticker nổi bật và một kiểu mũi tên.</p><p>Chọn hai nhánh làm nhận diện thường xuyên, dùng các nhánh còn lại cho bài đặc biệt. Sự đa dạng nên hỗ trợ việc nhận ra cùng một kênh.</p></div></section>
<section><h2>02 / Sáu nhánh phong cách</h2><p class="hint">Các mẫu cùng một nội dung để so sánh hình thức. Mỗi nhánh có ba bố cục: mở đầu, ghi nhớ và câu hỏi.</p><div class="grid">CARDS</div></section>
<section><h2>03 / Mười hai bảng màu</h2><p>Thứ tự token: <code>paper</code> → <code>ink</code> → <code>primary</code> → <code>accent</code> → <code>secondary</code>. Bấm bảng màu để đổi thư viện hình ở phần dưới.</p><div class="palettes">SWATCHES</div></section>
<section><h2>04 / Thư viện đồ họa</h2><div class="toolbar"><label for="palette">Bảng màu</label><select id="palette">OPTIONS</select><span id="asset-count">36 SVG nền trong suốt</span></div><p class="hint">Bấm hình để tải SVG. PNG tương ứng nằm trong thư mục png/assets. Nền ô xem mẫu không nằm trong file đồ họa.</p><div class="assets">ICONS</div></section>
<section><h2>05 / Dùng trong video bài học</h2><div class="rules"><div><b>Chữ và phân cấp</b><p>Tiêu đề 66 px, câu chính 48–57 px, giải nghĩa 30–36 px trên khung 1080 × 1920. Chữ Arial hỗ trợ tiếng Việt; Varsity dùng Georgia ở tiêu đề. Kiểm tra font thay thế khi mở trên máy khác.</p></div><div><b>Vùng nội dung và chuyển động</b><p>Vùng chữ mẫu: x=100…932, y=200…1660. Đây là vùng đệm thiết kế, cần kiểm tra với giao diện nền tảng khi đăng. Sticker bật 180–240 ms, mũi tên vẽ 300 ms, giữ thẻ kiến thức ít nhất 4 giây.</p></div><div><b>Đúng / sai và khả năng đọc</b><p>Không truyền đạt đáp án chỉ bằng màu. Kết hợp gạch bỏ, dấu kiểm, nhãn A/B và lời giải. Chữ trên nhãn accent dùng mực #262626; nền tối dùng token ink sáng. Tránh chữ nhỏ trên texture.</p></div></div></section>
<section><h2>06 / Tờ tổng hợp</h2><div id="contact">CONTACT</div></section>
<section><h2>07 / Cấu trúc & tái sử dụng</h2><p><code>assets/</code> 432 SVG · <code>backgrounds/</code> 6 nền dọc · <code>templates/</code> 18 mẫu · <code>png/</code> bản raster · <code>palettes.json</code> token màu · <code>manifest.json</code> danh mục.</p><p>Đổi màu: sửa mã HEX trong SVG hoặc sửa palettes trong <code>build.py</code>, rồi chạy <code>python high-school-art-style/build.py</code>. Xuất lại PNG bằng <code>node high-school-art-style/export.mjs</code> từ thư mục dự án. Trang này chạy offline, không cần server.</p><p>Mẫu SVG giữ chữ dưới dạng text để chỉnh sửa. PNG giữ nguyên hình thức tại lúc xuất. Bộ này là thư viện tài nguyên độc lập; chưa đăng ký thành theme của engine video. Khi ghép vào engine, chọn một nền và từng hình riêng để có thể tạo chuyển động.</p></section>
</main><footer>HIGH SCHOOL ART CLUB / Bộ mẫu gốc tạo bằng vector • Không dùng logo trường, nhân vật thương hiệu hay hình tải từ mạng.</footer><script>
const select=document.querySelector('#palette');function choose(id){select.value=id;document.querySelectorAll('.asset').forEach(a=>{const name=a.querySelector('img').alt;const path='assets/'+id+'/'+name+'.svg';a.href=path;a.querySelector('img').src=path});document.querySelectorAll('.palette').forEach(b=>{b.classList.toggle('active',b.dataset.id===id);b.setAttribute('aria-pressed',b.dataset.id===id)})}select.onchange=()=>choose(select.value);document.querySelectorAll('.palette').forEach(b=>b.onclick=()=>choose(b.dataset.id));choose(select.value);
</script></html>'''
for a,b in [('CARDS',cards),('SWATCHES',swatches),('OPTIONS',''.join(f'<option value="{p["id"]}">{p["name"]}</option>' for p in P)),('ICONS',icons),('CONTACT',''.join(f'<div><img src="templates/{s["id"]}-hook.svg" alt="{s["name"]}"/><p>{s["name"]}</p></div>' for s in styles))]: page=page.replace(a,b)
page=page.replace('<b>12</b>bảng màu',f'<b>{len(P)}</b>bảng màu').replace('hình gốc × 12 màu',f'hình gốc × {len(P)} màu').replace('Mười hai bảng màu',f'{len(P)} bảng màu').replace('432 SVG',f'{len(assets)} SVG')
page=page.replace('VOL. 01</div>','VOL. 02 / COMPOSITION EDITION</div>')
page=page.replace('Các mẫu cùng một nội dung để so sánh hình thức. Mỗi nhánh có ba bố cục: mở đầu, ghi nhớ và câu hỏi.','Phiên bản 02: sáu cách dàn trang riêng — sổ lò xo, poster đội tuyển, collage lưu bút, bảng phấn, báo tường và sticker pop. Đổi loại cảnh bên dưới để xem đủ 18 mẫu.')
page=page.replace('<div class="grid">','<div class="toolbar"><label for="scene">Loại cảnh</label><select id="scene"><option value="hook">Mở đầu / sửa lỗi</option><option value="lesson">Thẻ ghi nhớ</option><option value="quiz">Câu hỏi A/B</option></select></div><div class="grid">',1)
page=page.replace('70% nền giấy + 20% mực/chữ + 10% màu nhấn. Một bố cục dùng một phong cách chính, tối đa hai sticker nổi bật và một kiểu mũi tên.','Dàn theo ba lớp: chất liệu nền → khối nội dung → cụm đồ họa. Mỗi cụm có một hình lớn, hai hình phụ và dấu nhấn nhỏ. Đặt cụm ở góc khối chữ, tạo chồng lớp có chủ đích; giữ vùng câu học thông thoáng.')
page=page.replace('Tiêu đề 66 px, câu chính 48–57 px, giải nghĩa 30–36 px','Tiêu đề 88–119 px, câu chính 66 px, ghi chú 27–42 px').replace('Chữ Arial hỗ trợ tiếng Việt; Varsity dùng Georgia ở tiêu đề.','Chữ Arial hỗ trợ tiếng Việt; Varsity dùng Georgia ở tiêu đề. Font viết tay Patrick Hand được nhúng trong SVG để giữ hình thức khi chuyển máy.')
cluster_cards=''.join(f'<a class="cluster" data-style="{s["id"]}" href="compositions/notebook-blue/{s["id"]}.svg" download><img style="width:100%" src="compositions/notebook-blue/{s["id"]}.svg" alt="{s["name"]}"/><b>{s["name"]}</b></a>' for s in styles)
page=page.replace('<section><h2>05 /', '<section><h2>Cụm đồ họa phối sẵn</h2><p>6 cụm × 13 bảng màu = 78 composition SVG và PNG nền trong suốt. Bảng màu phía trên đồng thời đổi cả cụm. Dùng nguyên cụm làm điểm nhấn, hoặc tách các nhóm SVG để animate.</p><div class="palettes">'+cluster_cards+'</div></section><section><h2>05 /')
page=page.replace("select.value=id;", "select.value=id;document.querySelectorAll('.cluster').forEach(a=>{const path='compositions/'+id+'/'+a.dataset.style+'.svg';a.href=path;a.querySelector('img').src=path});")
page=page.replace('</script>',"document.querySelector('#scene').onchange=e=>{document.querySelectorAll('.grid article>img').forEach(img=>{img.src=img.src.replace(/-(hook|lesson|quiz)\\.svg$/,'-'+e.target.value+'.svg')})};</script>")
page=page.replace('VOL. 02 / COMPOSITION EDITION','VOL. 03 / ART CLUB + VIETNAMESE TYPE')
page=page.replace('<b>06</b>nhánh phong cách','<b>08</b>nhánh phong cách').replace('<b>18</b>bố cục','<b>24</b>bố cục')
page=page.replace('Sáu nhánh phong cách','Tám nhánh phong cách').replace('xem đủ 18 mẫu','xem đủ 24 mẫu').replace('6 nền dọc','8 nền dọc').replace('18 mẫu','24 mẫu')
page=page.replace('6 cụm × 13 bảng màu = 78 composition SVG và PNG nền trong suốt.','8 cụm × 15 bảng màu = 120 composition SVG và PNG nền trong suốt.')
page=page.replace('Phiên bản 02: sáu cách dàn trang riêng','Phiên bản 03: tám cách dàn trang riêng')
page=page.replace('Chữ Arial hỗ trợ tiếng Việt; Varsity dùng Georgia ở tiêu đề. Font viết tay Patrick Hand được nhúng trong SVG để giữ hình thức khi chuyển máy. Kiểm tra font thay thế khi mở trên máy khác.','Toàn bộ chữ dùng Be Vietnam Pro (FretWise Sans) và Literata (FretWise Editorial), đóng gói cục bộ kèm giấy phép. Bản hiển thị chuyển chữ thành path nên không bị thay font. Bản editable nhúng font và giữ chữ để chỉnh sửa; tiếng Việt được chuẩn hóa NFC trước khi xuất.')
page=page.replace('Mẫu SVG giữ chữ dưới dạng text để chỉnh sửa. PNG giữ nguyên hình thức tại lúc xuất.','SVG trong templates/ đã chuyển chữ thành đường nét để giữ nguyên dấu tiếng Việt. SVG trong editable/ giữ text và nhúng font. PNG được xuất từ bản đường nét. Bộ tạo mẫu dùng Python + fontTools; chạy pip install fonttools nếu môi trường chưa có.')
page=page.replace('HIGH SCHOOL ART CLUB / Bộ mẫu gốc tạo bằng vector • Không dùng logo trường, nhân vật thương hiệu hay hình tải từ mạng.','HIGH SCHOOL ART CLUB / Artwork guitar và bộ font Art Club được dẫn nguồn từ MobileProject. Xem sources.json và licenses/ để biết nguồn, phiên bản và giấy phép. Những đồ họa học tập còn lại được dựng bằng vector.')
for st in styles:
 target=f'<a href="templates/{st["id"]}-lesson.svg">'
 page=page.replace(target,f'<a href="editable/{st["id"]}-hook.svg">SVG sửa chữ ↗</a> · '+target)
new_section='''<section><h2>Tham khảo / Art Club Sessions</h2><p>Hai biến thể mới dựa trên <a href="https://github.com/DongDucNguyen/MobileProject">MobileProject</a>: bố cục tạp chí, trắng lạnh hoặc xanh mực, cobalt + một màu phụ, collage photocopy 3–5 lớp. Chữ và nội dung tách khỏi vùng ảnh. Nguồn đối chiếu: <a href="https://github.com/DongDucNguyen/MobileProject/blob/main/docs/ui-design.md">tài liệu thiết kế</a>, tokens.dart, theme.dart và ArtRecipes trong art.dart.</p><p>Giữ lại ảnh guitar như một ví dụ của câu lạc bộ âm nhạc; các mẫu giáo dục tiếng Anh và các bảng màu cũ vẫn có trong bộ.</p></section><section><h2>Kiểm tra font tiếng Việt</h2><p>Đã bỏ phụ thuộc font hệ thống và bỏ font viết tay quá hẹp ở phần nội dung. Tất cả glyph thực tế được kiểm tra trước khi tạo mẫu. Bản SVG đường nét hiển thị giống nhau ngay cả khi máy không cài font.</p><a href="font-proof.svg"><img style="width:100%;border:1px solid #d5dae6" src="font-proof.svg" alt="Bảng thử dấu tiếng Việt và độ đậm font"/></a><p class="hint">templates/ = SVG đường nét · editable/ = SVG text có font nhúng · fonts/ = font cục bộ · font-audit.json = kết quả kiểm tra glyph.</p></section>'''
page=page.replace('<section><h2>07 /',new_section+'<section><h2>07 /')
page=page.replace('</style>',typography.css()+'''body{font-family:Sans400,sans-serif}h1,h2{font-family:Editorial500,serif}h3,b,strong,.eyebrow,.stamp{font-family:Sans800,sans-serif;font-weight:400}button,select{font-family:Sans400,sans-serif}#contact{grid-template-columns:repeat(4,1fr)}@media(max-width:850px){#contact{grid-template-columns:repeat(2,1fr)}}'''+ '</style>')
write('index.html',page)
proof='<rect width="1440" height="1250" fill="#F4F6FB"/>'
proof+=text(70,100,'TIẾNG VIỆT / FONT PROOF',48,'#20263A',800,max_width=1300)
samples=[('Be Vietnam Pro / Regular',400,'Sans','Tiếng Việt: Đường đến trường, một ngày đầy cảm hứng.'),('Be Vietnam Pro / Semibold',600,'Sans','Ắ Ằ Ẳ Ẵ Ặ   Ế Ề Ể Ễ Ệ   Ố Ồ Ổ Ỗ Ộ'),('Be Vietnam Pro / Bold',700,'Sans','Ớ Ờ Ở Ỡ Ợ   Ứ Ừ Ử Ữ Ự   Ý Ỳ Ỷ Ỹ Ỵ'),('Be Vietnam Pro / ExtraBold',800,'Sans','ĐỪNG NÓI SAI. HỌC MỘT, NHỚ HAI.'),('Literata / Medium',500,'Editorial','Một chút mỗi ngày. Hiểu một lần, nhớ lâu hơn.'),('Literata / Italic',500,'EditorialItalic','Chọn A hay B? Để lại câu trả lời nhé!')]
for i,(label,weight,family,sample) in enumerate(samples):
 y=185+i*170
 proof+=text(70,y,label,22,'#3457D5',600,max_width=1300)+text(70,y+65,sample,40,'#20263A',weight,family=family,max_width=1300)
write('font-proof.svg',svg(proof,1440,1250))
typography.save_audit()
write('sources.json',json.dumps({
 'reference':{'url':'https://github.com/DongDucNguyen/MobileProject','commit':'7f88c8174741e56d39624f673214b2189c964198','reviewed':['docs/ui-design.md','app/lib/app/tokens.dart','app/lib/app/theme.dart','app/lib/ui/art.dart']},
 'reused':[{'files':'fonts/FretWiseSans-*.ttf','source':'app/assets/interface_assets/fonts/runtime','license':'licenses/bevietnampro-OFL.txt'},{'files':'fonts/FretWiseEditorial-*.ttf','source':'app/assets/interface_assets/fonts/runtime','license':'licenses/literata-OFL.txt'},{'file':'artwork/guitar-photocopy.webp','source':'app/assets/interface_assets/artwork/runtime/guitar-photocopy.webp','license':'licenses/MobileProject-MIT.txt','note':'AI-generated decorative artwork as documented in source licenses/README.md; not a guitar technique guide.'}],
 'adaptation':'New light/night educational compositions adapted from the reference art direction, with separate artwork and text regions. Existing six styles use locally bundled Vietnamese fonts; all delivery text is outlined.'
},ensure_ascii=False,indent=2))
print(f'Generated {len(assets)} assets, {len(layouts)} templates, {len(styles)} backgrounds, {len(clusters)} clusters and font proof.')
