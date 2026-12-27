"""Đợt 43 tới 52 (26/12/2026): mỗi cảnh một khối câu, cách nhau dòng trống."""
import json,os,sys
from kich3 import cau
P={}
P['43']="""M sốc: Á á á! Sợi dây sạc cũ sắp đứt rồi! Cứu tui!

B phấn khích: Chụp lấy nè! Cáp sạc iPhone bọc dù, hai chục oát! ## Chụp lấy nè! Cáp sạc ai phôn bọc dù, hai chục oát!

B vui: Vỏ dù đan chéo như dây leo núi. Trong bụng, shop ghi có năm lõi.

M buồn: Sợi cũ của tui, quấn ba lớp băng keo rồi mà vẫn lòi ruột.

B thường: Tại dây nào cũng hay đứt ở cái cổ. Đầu cắm thì cứng, thân dây thì mềm, gập hoài một chỗ.

B vui: Muốn bền: nắm đầu trắng mà rút, cuốn vòng lỏng, và đừng gập cổ.

B thường: Dây này cho iPhone cổng Lightning. Muốn sạc nhanh, phải có củ sạc cổng Type C. ## Dây này cho ai phôn cổng Lai ninh. Muốn sạc nhanh, phải có củ sạc cổng Tai xi.

M vui: Một mét để bàn, hai mét là nằm giường bấm luôn!

B vui: Cáp ở giỏ hàng góc trái. Mà đừng có đu thiệt nha!
M sốc: Trễ rồi! Á á á!"""
P['44']="""B sốc: Trời ơi! Ngủ gục một chút, nguyên bài văn in lên mặt ông rồi kìa!

B phấn khích: Đổi bút lẹ! Bút gel Deli khô nhanh nè! ## Đổi bút lẹ! Bút gel Đê li khô nhanh nè!

M vui: Hộp ghi khô trong một giây. Viết nè, đếm một, quẹt thử coi! Hông lem!

M buồn: Hồi trước, tay đi tới đâu là chữ lem tới đó. Thuận tay trái còn khổ dữ nữa!

B thường: Mực gel là nước chở theo hạt màu. Nước chưa kịp thấm vô giấy mà tay đi ngang, là hạt màu chạy theo tay.

B vui: Ngòi nhỏ nửa li, chỗ cầm có đệm êm, thân trong suốt nên ngó là biết còn nhiêu mực.

M vui: Bấm ngòi ra, viết xong đếm một, rồi nhớ bấm ngòi vô.

B thường: Giấy bóng thì thấm chậm, đợi thêm chút. Còn chữ xấu thì bút nào cũng chịu thua.

B vui: Bút ở giỏ hàng góc trái, có xanh với đen.
M sốc: Cô ơi, sao cô chấm điểm lên mặt em?"""
P['45']="""M sốc: Ui da, ui da! Ai bắt tui lết bằng mắt vầy nè?
B tỉnh rụi: Thì ngày nào ông cũng đặt điện thoại xuống bàn y vậy đó!

B phấn khích: Đeo kính cho nó đi! Kính bảo vệ camera iPhone nè! ## Đeo kính cho nó đi! Kính bảo vệ ca mê ra ai phôn nè!

B vui: Ba mắt ba vòng. Đặt xuống bàn, cái vòng chịu trầy trước.

B thường: Cụm camera lồi nhất cái máy. Hạt cát trên bàn cứng hơn vành kim loại, nên nó chà chỗ đó đầu tiên. ## Cụm ca mê ra lồi nhất cái máy. Hạt cát trên bàn cứng hơn vành kim loại, nên nó chà chỗ đó đầu tiên.

M vui: Shop ghi kính hai tầng: một tầng bớt chói, một tầng bớt mờ.

B vui: Lau sạch bụi, canh đúng mắt, rồi ấn nhẹ từng vòng.

M phấn khích: Ủa, cái khoét trên đầu vỉ để chi? À, để nạy vòng ra!

B thường: Chụp đêm mà thấy lóa thì lau kính, còn lóa nữa thì gỡ ra. Và nhớ chọn đúng đời máy.

B vui: Kính ở giỏ hàng góc trái nha.
M vui: Tui đeo luôn hai vòng rồi! Kéo tui đi!"""
P['46']="""B sốc: Trời đất! Mặc áo thun đi Đà Lạt, giờ ông thành cục nước đá rồi!

B phấn khích: Khoác lẹ! Áo phao gile Zutee cổ cao nè! ## Khoác lẹ! Áo phao di lê Du ti cổ cao nè!

M vui: Đã quá! Có hai túi bên hông, thọc tay vô là ấm liền.

B thường: Trong người bạn có một cái bếp lò, nằm ngay ngực với bụng. Giữ ấm chỗ này trước.

B vui: Mấy múi phồng này nhốt không khí lại. Hơi ấm muốn trốn cũng hết đường!

M vui: Mà hông có tay áo, nên chạy xe, chụp hình, gặm bắp nướng, khỏi vướng!

B vui: Cách mặc: áo nỉ ở trong, kéo khóa tới cổ, nóng thì mở ra.

B tỉnh rụi: Nói thiệt nha, hai cánh tay thì nó hông lo đâu. Nhớ mặc áo dài tay, rồi coi bảng size. ## Nói thiệt nha, hai cánh tay thì nó hông lo đâu. Nhớ mặc áo dài tay, rồi coi bảng sai.

B vui: Áo ở giỏ hàng góc trái. Gửi cho đứa sắp đi Đà Lạt mà vali toàn áo thun!"""
P['47']="""B sốc: Á! Chữ của ông nó bò ra khỏi vở rồi kìa!
M sốc: Đứng lại! Tui chưa nộp bài mà!

B phấn khích: Bắt tụi nó về bằng cây này! Bút Minions Hồng Hà, ngòi kim nè! ## Bắt tụi nó về bằng cây này! Bút Mi ni ần Hồng Hà, ngòi kim nè!

B vui: Ngòi nhỏ nửa li, nên chữ nào ra chữ đó, đứng ngay hàng thẳng lối!

M buồn: Hồi xài ngòi to, chữ e chữ o dính chùm, cô đọc mà tưởng tiếng nước ngoài.

B thường: Nét to thì mấy cái lỗ trong chữ bị mực lấp hết. Nét nhỏ thì lỗ còn, mắt mới đọc ra.

M vui: Rút nắp, viết nhẹ tay, xong đậy nắp cái cụp cho khỏi khô ngòi!

B tỉnh rụi: Mà nói thiệt, chữ xấu là do tay, bút hông có phép đâu. Phải luyện!

B vui: Mực có xanh, đen, tím. Nộp bài thì chọn cho đúng màu nha.

B vui: Bút ở giỏ hàng góc trái, có combo năm, mười, mười lăm cây. ## Bút ở giỏ hàng góc trái, có com bô năm, mười, mười lăm cây.
M sốc: Ê ê! Con chữ o trốn nữa kìa!"""
P['48']="""B sốc: Nhẹ tay thôi! Ông chà mạnh quá, cái răng nó tuột quần rồi kìa!

B phấn khích: Đổi qua bàn chải lông mềm Papoo nè, vỉ ba cây luôn! ## Đổi qua bàn chải lông mềm Pa pu nè, vỉ ba cây luôn!

B vui: Đầu chải ba tầng lông mềm, ôm vô thân răng, len vô kẽ răng.

M sốc: Ủa, tui tưởng chà mạnh mới sạch?

B thường: Nướu là cái quần của răng đó. Chà mạnh hoài, nó tụt xuống, lộ chân răng, uống nước đá là ê tới óc!

B vui: Chải đúng nè: nghiêng bốn lăm độ, đưa nhẹ từng khúc ngắn, đủ hai phút.

B thường: Xong dựng đứng cho ráo nước. Ba, bốn tháng thì thay cây mới.

B tỉnh rụi: Còn nướu lỡ tụt rồi, thì bàn chải nào cũng hông kéo lên được. Đi nha sĩ nha!

B vui: Bàn chải ở giỏ hàng góc trái, ba màu khỏi cầm lộn.
M tỉnh rụi: Ủa, vậy hồi sáng tui xài cây màu hồng là của ai?"""
P['49']="""B giận: Trời ơi, tui là ca sĩ mà! Sao nhốt tui vô cái lu?
M tỉnh rụi: Tại tai nghe cũ của tui đó. Nghe ai cũng như hát trong lu.

M phấn khích: Đổi liền! Tai nghe dây Halfsun, bốn củ loa nè! ## Đổi liền! Tai nghe dây Háp săn, bốn củ loa nè!

B thường: Một củ loa mà ôm hết tiếng trầm với tiếng cao, thì dễ đuối lắm.

B vui: Ở đây mỗi bên có hai củ, chia việc cho nhau!

M vui: Nút cao su phải vừa khít nha. Hở một chút là tiếng trầm lọt ra ngoài hết.

B vui: Có mic gọi điện, khỏi sạc pin, khỏi dò bluetooth! ## Có mai gọi điện, khỏi sạc pin, khỏi dò bờ lu tút!

M vui: Coi lỗ cắm trên máy, chọn đúng loại dây, rồi cắm vô là nghe.

B thường: Có dây thì phải chịu vướng chút. Và mở cỡ sáu chục phần trăm thôi, cho tai khỏe.

B vui: Tai nghe ở giỏ hàng góc trái. Giờ nghe tui hát nè! La la la!
M tỉnh rụi: Ủa, hết lu rồi mà sao vẫn dở vậy?"""
P['50']="""B sốc: Trời ơi! Ai bỏ cái quần jean vô nồi hấp vậy? ## Trời ơi! Ai bỏ cái quần din vô nồi hấp vậy?
M buồn: Có ai hấp đâu. Tui mới chạy xe giữa trưa về á!

M phấn khích: Thay lớp trong liền! Boxer thun lạnh Kevin Man nè! ## Thay lớp trong liền! Bóc xơ thun lạnh Ke vin Men nè!

M vui: Vải trơn, mỏng, kéo bốn chiều đều giãn. Leo xe, ngồi xổm khỏi bó.

B thường: Mồ hôi phải bay đi được thì mới mát. Vải dày ôm nước lại, y như cái nồi đậy nắp.

B thường: Mà vải càng ướt, cọ vô da càng rát. Bởi vậy đi đường xa hay bị rát đùi.

B vui: Coi bảng số đo, giặt trước khi mặc, rồi mỗi ngày thay một cái.

M tỉnh rụi: Kháng khuẩn là shop ghi nha. Vẫn phải giặt đó mấy ông.

B tỉnh rụi: Và thun lạnh chớ hông phải máy lạnh. Trưa nắng vẫn đổ mồ hôi à.

B vui: Combo ở giỏ hàng góc trái. Còn cái nồi, trả lại cho bánh bao! ## Com bô ở giỏ hàng góc trái. Còn cái nồi, trả lại cho bánh bao!"""
P['51']="""B tỉnh rụi: Nhìn vô đây. Bạn sẽ trả cây bút bạn mượn hôm qua.
M tỉnh rụi: Dạ. Tui trả liền.

B phấn khích: Thôi khỏi trả! Hộp bút bi Joyko, hai chục cây lận! ## Thôi khỏi trả! Hộp bút bi Gioi cô, hai chục cây lận!

B vui: Vòng xoắn nằm ngay trên thân bút, đủ màu, ngó cái là nhận ra liền.

M buồn: Hồi trước tui mua bút, mà toàn người khác xài. Cho mượn cái là biến mất!

B thường: Đầu bút có viên bi nhỏ xíu. Nó lăn tới đâu, kéo mực ra tới đó.

M vui: Bút tắc hả? Quẹt vài vòng ra giấy nháp, xài xong đậy nắp, cắm chúc đầu xuống.

B thường: Nói trước, bút bi hông êm bằng bút gel đâu. Và xoắn là màu vỏ, nhớ hỏi màu mực nha.

B vui: Hộp bút ở giỏ hàng góc trái.
B tỉnh rụi: Giờ nhìn vô đây. Bạn sẽ bấm vô giỏ hàng.
M tỉnh rụi: Dạ. Bấm liền."""
P['52']="""B vui: Đố bạn nha, đôi giày này màu gì?
M vui: Dễ ẹc! Màu cà phê sữa!
B vui: Sai rồi! Màu trắng mà!

B phấn khích: Nhờ chai GrePower này nè, có cọ gắn sẵn trên đầu! ## Nhờ chai Gờ rê pao này nè, có cọ gắn sẵn trên đầu!

B vui: Úp chai bóp nhẹ, chà vòng tròn cho nổi bọt, rồi lấy khăn lau. Khỏi xả nước!

M buồn: Hồi trước tui bỏ vô máy giặt, nó ra tới nơi là há mỏ luôn!

B thường: Vết dơ có dầu, nên nước trượt qua. Chất tẩy thì một tay nắm dầu, một tay nắm nước, dắt nó ra ngoài.

M vui: Chai một trăm mi li, bỏ balo, dơ đâu chà đó. ## Chai một trăm mi li, bỏ ba lô, dơ đâu chà đó.

B thường: Giày ố vàng lâu năm thì đừng mong trắng lại nha. Da lộn thì né, giày màu thử góc khuất trước.

B vui: Chai tẩy ở giỏ hàng góc trái. Câu tiếp theo: đôi vớ này màu gì?
M sốc: Thôi thôi, câu đó cho tui qua!"""
if __name__=="__main__":
    for n in sys.argv[1:] or P:
        D=n+"c"; os.makedirs(D+"/vo",exist_ok=True); os.makedirs(D+"/anh",exist_ok=True); O=[cau(b) for b in P[n].split("\n\n")]
        json.dump(O,open(D+"/script.json","w"),ensure_ascii=False); print(n,len(O),"cảnh",sum(len(x[1].split()) for c in O for x in c),"chữ")
