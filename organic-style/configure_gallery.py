"""One-time adaptation of the copied local gallery shell to this organic kit."""
from pathlib import Path
import re
root=Path(__file__).resolve().parent
p=root/'gallery.html';s=p.read_text(encoding='utf-8')
s=s.replace('Geometric — Shape Studies','Organic — Nature Notes').replace('GEOMETRIC','ORGANIC').replace('SHAPE STUDIES','NATURE NOTES')
s=s.replace('Simple shapes.<br><em>Living stories.</em>','Soft forms.<br><em>Quiet growth.</em>')
s=s.replace('Hình tròn, tam giác, đường thẳng và cung cong — ghép thành cảnh quan, nhịp điệu và những trang bài học có cấu trúc.','Những đường cong mềm, tán lá có gân, mảng nước và sắc đất — tạo nên một bộ đồ họa gần gũi, có khoảng thở cho nội dung học tập.')
s=s.replace('compositions/forest/mountain-village.svg','compositions/sage/botanical-study.svg').replace('Cảnh làng núi ghép từ hình học phẳng','Cụm lá organic với đường gân và màu sage')
intro='''<section class="intro"><div><h2>01 / Phân tích mẫu tham khảo</h2><p>Phong cách organic dùng đường cong mềm, hình bất đối xứng và nhịp điệu gợi thiên nhiên. Mẫu bạn gửi còn có ngôn ngữ collage: cây lá kết hợp chân dung và các mảng màu nắng.</p><p>Bộ này phát triển hai hướng: minh họa thực vật / vật liệu tự nhiên và collage thực vật trừu tượng. Lá có gân, thân uốn, cánh hoa lệch nhẹ, đá có đường bao riêng; mọi hình được vẽ mới bằng vector.</p></div><div class="note"><b>Cảm giác tự nhiên đến từ cách phối</b><p>Một cụm chủ đạo, các lớp phụ nhẹ hơn và vùng chữ sạch. Dùng xanh lá, đất, cát, nước làm họ màu; màu hoa hoặc hoàng hôn chỉ đóng vai trò nhấn.</p><p>Chất liệu gỗ, sợi và gốm được gợi bằng đường nét, không phải ảnh chụp vật liệu. Chân dung collage là một hình mặt trừu tượng mới, không chép người trong ảnh tham khảo.</p></div></section>'''
s=re.sub(r'<section class="intro">.*?</section>',intro,s,flags=re.S)
s=s.replace('16 mô-đun trừu tượng, 16 hình thiên nhiên, 16 biểu tượng kể chuyện.','16 hình lá và cành, 16 hình hoa / vật thể tự nhiên, 16 hình mềm / nước / chất liệu.').replace('6 cảnh quan và 6 cấu trúc minh họa/trừu tượng','12 cụm thực vật, gốm, nước, cảnh quan và collage')
rules='''<section><h2>06 / Đặt hình, đặt chữ, tạo nhịp</h2><div class="rules"><div><b>Đường cong có chủ đích</b><p>Cho hình biến thiên nhẹ về độ rộng, độ nghiêng và nhịp gân. Mỗi nhóm nên có một đường hướng chung. Tránh ngẫu nhiên quá nhiều khiến cây lá rối hoặc mất silhouette.</p></div><div><b>Vật liệu & sắc độ</b><p>Giữ chi tiết gân, sợi và đường đồng mức ở phần đồ họa. Bề mặt bài học dùng nền phẳng. Chênh lệch sáng tối giúp phân biệt các lớp; không phủ texture lên câu chính.</p></div><div><b>Video & chuyển động</b><p>Đề xuất: thân lá đung đưa rất nhẹ, nước trôi chậm, cụm hình mở dần 300–500 ms. Hạn chế chuyển động lặp trong lúc đọc. Bộ này cung cấp hình tĩnh và mã nguồn, chưa có animation dựng sẵn.</p></div></div></section>'''
s=re.sub(r'<section><h2>06 /.*?</section>',rules,s,flags=re.S)
s=s.replace('geometric-style','organic-style').replace("choose('forest')","choose('sage')")
s=s.replace('ORGANIC / SHAPE STUDIES','ORGANIC / NATURE NOTES')
s=s.replace('Hình vector gốc dựng bằng code theo hướng mỹ thuật từ ảnh tham khảo của bạn.','Minh họa organic gốc dựng bằng đường cong vector theo hướng mỹ thuật từ ảnh tham khảo của bạn.')
s=s.replace('</style>','body{background:#f6f2ea;color:#29463b}h1,h2{font-family:Editorial500,serif;letter-spacing:-1px}h1 em{color:#6d8b76}.asset{background:#e7ebe1;border-radius:18px}.swatch,article{border-radius:14px;overflow:hidden}.cluster{border-radius:18px}.note{border-radius:0 24px 24px 0}.hero img{border-radius:48% 41% 35% 42%}.swatch span{border-radius:8px;overflow:hidden}</style>')
p.write_text(s,encoding='utf-8')
preview=root/'preview.py';t=preview.read_text(encoding='utf-8').replace('Geometric — Shape Studies','Organic — Nature Notes').replace('range(8765, 8785)','range(8785, 8805)').replace('8765–8784','8785–8804');preview.write_text(t,encoding='utf-8')
