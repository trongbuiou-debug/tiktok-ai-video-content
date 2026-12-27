# Hướng dẫn dựng video cho Nợ và Đời (bản 2, 24/12/2026)

Nguồn: 3 video mẫu của kênh @chamdacungtom, quy trình và phần "đặt khung, góc nhìn, zoom" do người dùng gửi. Chỉ học cách dựng, không cắt ghép hình của kênh khác. Video đầu tiên làm theo cách này: `videos/src/video-16c-goi-cong-thai-hoc/canh.py`, chép file đó làm khung cho video sau.

## Học được từ 3 video mẫu
Độ dài 67, 58 và 44 giây. Mỗi cảnh giữ khoảng 3 đến 5 giây.
- Cắt thẳng là chính. Vui nhờ món chính bật vô khung trong 0,3 giây ngay sau cắt, phóng quá cỡ rồi co về.
- Trong cùng một chỗ thì không cắt, máy lao từ cảnh rộng vô một món trong khoảng 0,25 giây.
- Zoom vô mặt chỉ để dành cho cú đùa. Số đếm x1, x2, x3 bật lên từng cái.
- Mỗi cảnh một món to giữa khung, nền mờ hoặc nền một màu, mỗi cảnh một tông.
- Lộ hàng: bục trưng, tia sáng xoay, lấp lánh, máy lao vô từng chỗ đáng khoe, mỗi chỗ một nhãn ngắn.
- Phụ đề hiện từng chữ theo lời, chữ đang nói màu vàng.

## Quy trình
1. Kịch bản ngắn: 35 đến 45 giây, khoảng 140 đến 160 chữ. Mỗi câu một trò trên hình.
2. Thu giọng, rồi viết `canh.py`. Mốc giờ lấy theo chữ: `luc(câu, "chữ")`.
3. Phác ảnh tĩnh trước: `SS=1 python3 canh.py - 1.2,3,4.6`. Thêm `CHE=1` để thấy vùng TikTok che. Sửa cho ưng mới dựng.
4. Dựng thật: vẽ 2160x3840 rồi thu về 1080x1920, 30 khung mỗi giây, libx264 crf 18. Chia 4 phần chạy cùng lúc bằng `dung.sh 4`.
5. Âm thanh: `python3 canh.py gio` ra `timeline.json`, rồi `music4.py`, `tron_am.py`, cuối cùng `ghep.sh` (âm lượng -14 LUFS).

## Có sẵn trong `xuong_phim.py`
- Máy quay ba lớp: `m = May(c, zoom, x, y, nghiêng, rung)`, `with m.lop(.5)` hậu cảnh, `m.lop(1)` nhân vật, `m.lop(1.7)` tiền cảnh mờ. Lớp gần tự trôi nhanh hơn lớp xa.
- Nhịp: `kf(t, (giây, giá trị[, hàm]), ...)`. Mặc định nhanh đầu chậm cuối, `em` êm hai đầu, `nay` phóng quá cỡ rồi co về, `rot_nay` rơi rồi nảy.
- Nhân vật: `nv(c, "G" Nợ hoặc "T" Đời, x, y chân, cao, t, tư thế tay, mat=nét mặt)`; tự chớp mắt, thở, nhép miệng đúng người đang nói. `dau_nam` đầu nằm trên gối, `tay_minh` hai tay góc nhìn thứ nhất.
- Lớp PNG: `lop_svg`, `lam_lop` (vệt sáng mép trên trái, bóng đổ mềm xuống phải), `nhan`, `chu_to`, `no_sao`, `bong_san`.
- Chuyển cảnh khai ở `CHUYEN`: cắt thẳng (không khai), `quet` quét ngang có nhòe, `chui` lao xuyên vô, `bay` tự vẽ.
- Bảng 5 màu: đỏ #F0525A, vàng #FFC93C, ngọc #35B5AC, tím than #22264B, kem #FFF6E4. Viền #33211F dày 7. Hai font: Baloo 2, Nunito.

## Đặt khung
- Mắt nhân vật ở khoảng 1/3 trên. Ngực trở lên là chính, toàn thân chỉ khi cần.
- Hai đứa thì một to gần, một nhỏ xa. Không để đầu đứa này che mặt đứa kia.
- Mặt, sản phẩm, nhãn nằm trong x 60 đến 888, y 207 đến 1460. Phụ đề y 290 và 378, nhãn từ y 480.
- Mỗi video đổi ít nhất 4 kiểu góc: nhìn ngang, nhìn thẳng ống kính, từ trên xuống có hai tay mình, cận sản phẩm.
- Cảnh sau giữ hướng nhìn hoặc hướng đi của cảnh trước.
- Zoom giật tối đa 1 đến 2 lần mỗi cảnh, chỉ ở chữ gây cười. Còn lại máy trôi rất chậm, không đứng im.

## Soát trước khi giao
- Thu nhỏ khung hình bằng ngón cái, vẫn biết món chính là gì.
- Nhãn không đè phụ đề, không che mắt. Không nhắm mắt đúng lúc đang sốc (nét `soc` đã tự tắt chớp mắt).
- Sản phẩm luôn chạm vô thứ gì đó (tay, bục, bàn), có bóng tiếp xúc.

## Đủ 6 mục người dùng dạy (24/12/2026)
**1. Đặt nhân vật 9:16.** Chia 3 cột, 3 hàng, mắt ở 1/3 trên. Ngực trở lên là chính, toàn thân khi cần thấy động tác. Nhân vật lệch một bên và nhìn về phía món đồ, bên trống để đồ hoặc chữ. Hai người thì một to gần, một nhỏ xa. Chừa mép trên, dưới, phải.

**2. Chiều sâu.** Ba lớp: tiền cảnh hơi mờ (mép bàn, lá cây), nhân vật, hậu cảnh nhạt và mờ. Lớp gần chạy nhanh, lớp xa chạy chậm. Chân người và đồ cùng một mặt sàn, có bóng. Chọn nơi món đồ được dùng thật, thêm 2 đến 3 chi tiết đời thường.

**3. Góc nhìn**
- Thứ nhất: hai tay mình từ mép dưới. Cảnh cầm, cắm, bôi, mở hộp.
- Thứ hai: nhìn thẳng ống kính. Lúc hỏi, khuyên, trêu.
- Thứ ba: đứng ngoài nhìn. Kể chuyện, nhiều người.
- Qua vai: thấy vai nhân vật và thứ họ đang nhìn (màn hình, trang vở).
- Từ trên xuống: bàn học, bàn ăn, bày nhiều món.
- Từ dưới lên: làm nhân vật hay món đồ to, oai, buồn cười.

**4. Zoom.** In chậm: dồn vào chi tiết, cảm xúc. In giật: câu bất ngờ, dùng ít. Xuyên vào: đi vô bên trong vật để giải thích cách hoạt động. Out: lùi ra để lộ khung cảnh hoặc cú lật.

**5. Nối cảnh.** Đổi cỡ liên tục: rộng để biết ở đâu, vừa để thấy hành động, cận để thấy chi tiết. Hai cảnh liền nhau khác rõ về cỡ hoặc góc. Giữ hướng nhìn, hướng đi.

**6. Theo loại sản phẩm**
- Sạc, cáp, điện tử: góc thứ nhất lúc cắm, zoom vào đầu cắm.
- Bút, đồ học tập: từ trên xuống, qua vai, cận ngòi bút.
- Mỹ phẩm: nhìn thẳng như soi gương, cận chỗ da đang thoa.
- Quần áo, tất, nón: toàn thân trước, rồi cận chất vải.
- Đồ ăn: cận từ trên xuống, góc ngang lúc đưa lên miệng.
- Đồ gia dụng: cảnh rộng thấy căn phòng, rồi cận tay thao tác.
- Đồ thể thao: từ dưới lên, chuyển động mạnh.

**Mẫu có sẵn cho từng góc** (`videos/src/video-16c-goi-cong-thai-hoc/canh.py`): qua vai ở S2 (`_lung_no`), từ dưới lên ở S3 và S4 (`ngua_len`), cảnh rộng căn phòng ở đầu S1, chui vô bên trong gối ở S3 (`goi_cat`), hai tay mình ở S5. Muốn nhân vật liếc về món đồ thì truyền `nx`, `ny` (từ -2 đến 2) và `quay`.

## Tiếng động
Học từ 3 video mẫu (máy nghe phân loại, chưa có tai người kiểm): nhạc nền rất nhỏ hoặc gần như không có, nên tiếng động nổi lên. Hay dùng tiếng đời thật, ngắn: máy ảnh tách, ly leng keng, dây kéo, cắn giòn, búng tay, hít hà, thở dài. Mỗi món hiện ra có một tiếng.

- Kho `tieng-that/`: 59 tiếng thu thật, tất cả giấy phép CC0. Tên, lúc dùng và nguồn từng tiếng ở `tieng-that/NGUON.md`. Tạo lại hoặc thêm tiếng: sửa bảng `KHO` rồi chạy `lam_kho_tieng.py`.
- Khai trong `canh.py`: `TIENG = [(cảnh, câu, mốc, "tên", độ to, lệch trái phải)]`. Tên có dấu `~` lấy từ kho tiếng máy tạo cũ. `NEN_TIENG` là tiếng nền từng nơi (đêm dế kêu, xe cộ, quán đông).
- Trộn bằng `tron_am.py THU_MUC`, thay cho `sfx_mix4.py`. Tiếng động nhỏ hơn lời từ 12 dB lúc nói, từ 6 dB lúc nghỉ. Không để hở quá 1,5 giây.
- Một việc trên hình thì một tiếng đúng chất liệu: vải thì tiếng vải, nệm thì tiếng nệm, giấy thì tiếng giấy. Cú gây cười thì chồng hai tiếng (một tiếng thật, một tiếng trầm).
- Không lấy tiếng cắt từ phim, bài hát, meme trên mạng vì không rõ ai giữ bản quyền.

## Rút ra từ loạt 10 video (24/12/2026)
- **Hook:** khung 0 phải là một chuyện vô lý nhìn là hiểu (úp bàn phím rớt ra dĩa cơm tấm), chưa cần nghe lời. Mỗi video một kiểu hook, không lặp trong 5 video gần nhất.
- **Khép vòng:** câu cuối trả lại đúng trò đùa của khung 0 (năm sao thành một sao). Câu kêu gọi "Gửi đứa..." cũng lấy từ trò đùa đó.
- **Độ dài:** 28 đến 34 giây, 8 đến 9 cảnh, mỗi cảnh một ý. Có một mẹo khỏi mua và một điều món này không làm được.
- **Hai đứa cùng khung:** phóng tối đa 1,2 lần, phóng hơn là bị cắt mặt ở mép.
- **Hình:** sau khi đặt cảnh, soi `soi.sh THU_MUC giây,giây` ở lúc máy quay đã phóng xong, vì nhân vật đứng gần mép hay bị cắt mặt. Món hàng không che mặt. Đồ đeo trên mặt phải soi riêng. Ảnh món hàng bị cắt ở mép ảnh gốc thì vẽ nối dài.
- **Dựng:** `lam.sh THU_MUC` dựng trọn, `kiem.sh` giải mã lại, đo âm lượng và ra bảng khung hình. Bóng đổ chỉ vẽ phần có bóng nên cảnh nhiều vật nhanh hơn trước.

## Rút ra từ đợt 2 (5 video, 25/12)
- Tiếng động: khai trong `TIENG` theo **từ trong lời** (cảnh, câu, "từ", "tên_tiếng", to). Sau khi có `timeline.json`, in các khoảng hở trên 1,3 giây rồi chèn thêm theo từ ở đúng câu đó. Chỉ cần chạy lại `canh.py gio`, `music4.py`, `tron_am.py`, `ghep.sh`, không phải xuất lại hình.
- `chu_to` chữ tối (MUC) trên nền tối thành vệt đen: dùng KEM_ hoặc DO.
- Đồ trắng nhạt trên nền sáng thì rembg hỏng: dùng ảnh shop nguyên khung (`tam_hinh`) và vẽ minh họa bằng SVG.
- `giao.py` tính số thứ tự trang kho là `n - 16`; loạt mới cần thêm dòng vào `videos.json` trước.
- Trang kho có trần 256 MiB: video cũ trên trang nén lại (x264 crf 25, ~8 MB); bản gốc vẫn ở `/mnt/project-files/videos/`.

## Rút ra từ đợt 3 (video 32 đến 42, 25/12)
- Mỗi cảnh một nền hoa văn riêng (`hoa_nen` trong `loat/bo/phu.py`: cham, soc, luc, o, tia, song, sao, sach, kim_cuong), hai cảnh liền nhau không dùng cùng bảng màu. Luật mới học từ 3 video mẫu: đổi cả thế giới mỗi 2 đến 4 giây.
- Mỗi video một kiểu lộ hàng khác nhau: màn sân khấu, hộp bật nắp, đĩa nhạc quay, bong bóng xà phòng vỡ, cú chớp sáng, tấm bạt, túi phao phồng.
- Màu có kênh alpha dạng `#RRGGBBAA` trong SVG của skia bị vẽ thành màu ĐEN. Dùng màu thường, hoặc `them='fill-opacity=".35"'` với `p_`, hoặc vẽ trực tiếp bằng `c.drawCircle` với `_skc(hex, alpha)`.
- `luc(dòng, "từ")` tìm không phân biệt hoa thường và lấy lần xuất hiện đầu tiên: từ lặp trong câu (ví dụ "giặt" và "Giặt") phải chọn từ khác ("sau") hoặc trừ độ lệch.
- Chỗ hở tiếng: chạy `bo/dien_ho.py NN --ap` rồi `bo/am.sh NN` (dựng lại âm, không vẽ lại hình). Phải có ≥25 loại tiếng và hở ≤1,5 giây.
- Kho trang: nén video về khoảng 6 đến 8 MB bằng `bo/nen.sh N` trước khi đưa lên artifact (giới hạn 256 MiB).
- Hình ảnh sản phẩm là ảnh nguyên (không tách nền): đặt trong khung có viền, không cố cắt.

## Luật mới từ góp ý "nhàm, giống nhau" (25/12/2026, tối), ưu tiên hơn các mục trên
Mẫu: `videos/src/video-32b-den-led-xoay/`. Phân tích: `analysis/hoc-3-video-meohaycungtom-25-12.md`.
- **Trả lời hai câu trước khi viết thoại:** không có món này thì khổ chỗ nào (cảnh cụ thể, nhìn là thấy) và vì sao món này gỡ được (cơ chế, có nguồn).
- **Một ẩn dụ sống suốt video**, có mặt ở hook, nguyên nhân, cách giải quyết và cảnh cuối. Không thay ẩn dụ giữa chừng.
- **Khung 0 cận cực gần.** Trong 5 giây đầu phải có một cú đổi thế giới.
- **Mỗi lần chuyển cảnh một kiểu, sinh ra từ vật trong cảnh** (ủi ép, công tắc, cúp điện, chui vô bóng đèn, giấy lật). `CHUYEN` không khai cùng một kiểu hai lần liền nhau, quét ngang tối đa một lần mỗi video.
- **Không để hai đứa đứng dưới đáy khung tán chuyện.** Nhân vật phải đang làm hoặc đang chịu chuyện gì đó. Có cảnh chỉ có món hàng, có cảnh chỉ có bàn tay.
- **Vật chính chiếm 60 đến 80% khung.** Nhãn 1 đến 3 chữ, không đè lên vật.
- **Món hàng tách nền, nằm trong cảnh** và làm đúng việc của nó. Hết đóng khung ảnh. Tách nền hỏng thì cắt tay theo đường viền như `cat_den.py`.
- **Có một cảnh chui vô bên trong** để giải thích, ghi "Hình minh họa".
- **Đổi hẳn phong cách và bảng màu giữa các video.** Trước khi vẽ, mở lại bảng khung hình của 3 video gần nhất để né.
- **Cảnh cuối trùng khung 0** để xem lặp không thấy vết nối.
- `anh_sang.py` (nạp qua biến BO_ANH_SANG): đốm đèn xoay `dom`, quầng `quang`, chùm `chum`, chữ neon `neon`, người thành miếng giấy `lop_nguoi` với `dan_giay`, đèn trần có mặt `tuyp`, chuyển cảnh lia dọc `("doc", 1)` và mở vòng tròn `("tron", x, y, màu)`.

## Bộ dựng loạt nhiều phong cách (33b đến 42b, 25/12/2026, đêm)
- `dau_phim.py`: đầu phim chung. `canh.py` chỉ khai `NGHI`, rồi `exec` file này, khai `CHUYEN`, vẽ `S0..Sn`, gọi `het([...])`. Mẫu: `videos/src/video-3*b-*/canh.py` và `video-4*b-*/canh.py`.
- Chuyển cảnh mức ảnh: `("pha", hàm(A, B, p), trước, sau)`. Có sẵn `lat_trang, xe_doi, loe, vo_o, chay_nuoc, dai_cheo, cua_cuon, xoay_vong`. Trong từng video có thêm: bụi cuốn (36b), ô màu lật (37b), khung truyện (38b), bong bóng (39b), sóng âm (40b), mái hiên và màn camera rè (41b), bản khắc gỗ, quạt giấy, mây cuộn (42b).
- `loat/`: `am.sh` trộn tiếng, `soi2.sh` soi cảnh, `ve.sh` xuất hình, `khuc.sh` dựng lại vài khúc, `kiem.sh` kiểm bản cuối, `nghe.py` chép lại lời. Các file này trỏ vô `/home/user/lo`, sửa đường dẫn khi dùng ở máy mới.
- Lỗi đã gặp: cảnh cuối gọi lại `S0` thì mọi `luc()` trong `S0` phải ghi rõ cảnh 0 (`luc(0, "từ", 0)`); đừng đặt biến tên `p_, c_, r_, g_` vì trùng hàm vẽ; cục kem ba tầng nhìn ra thứ khác, vẽ vũng thấp; nhãn đặt y 480 đến 520 che đỉnh vật, nên để vật bắt đầu từ y 600.
- Sau khi xuất hình luôn chạy `grep LOI ve.log`: khúc lỗi bị bỏ im lặng làm video cụt và lệch tiếng (41b hụt 3 giây). Nguyên nhân hay gặp là `d.rectangle` có cạnh âm ở đầu và cuối chuyển cảnh, nên kẹp bằng `max(0, ...)`. Sửa xong dùng `loat/khuc.sh NN "17 18"`.

## Bản bán hàng "c" (26/12/2026): món hàng ra ở giây 3 đến 6
- `loat/kich3.py`: khai thứ tự cảnh mới và câu thoại đổi. `loat/rap3.py NN`: ghép bản c từ bản b và `loat/moi/NN.py` (cảnh hook M0, cảnh lộ hàng M1, chuyển cảnh, tiếng). `loat/rap32.py` dành riêng cho đèn xoay.
- `loat/chung3.py`: viên tên món ghim ở y 226, phụ đề y 314, nhãn dài tự thu nhỏ cho lọt vùng trống.
- Cảnh cuối gọi `M0(c, 0.0x)` để khép vòng. `loat/doi3.sh NN ten` chờ xuất xong, kiểm rồi chép video và nguồn.

## Loạt 43c đến 52c (26/12/2026): dựng thẳng bản "c", không qua bản b
- Quy trình: `loat/kich4.py` (lời), `loat/moi/NN.py` (hình), `NNc/tieng.py` (tiếng), `loat/dotieng.py NN` (dò chữ gắn tiếng có thật trong lời, chạy TRƯỚC khi xuất), `loat/thu4.sh NN a 0.02,1.5,...` (xem thử), `echo NN >> doi.txt` với `loat/hang_cho2.sh` chạy nền (xuất lần lượt), `loat/ktra.sh NN giây` (kiểm), `loat/giao3.sh NN ten` (chép).
- `loat/chung4.py`: mặt to `dau_to`, mắt miệng cho đồ vật `mat_vat`, nền `nen_doc, tia_xoay, cham_nen, soc_nen`, ba bước `buoc`, nút `gio_goc`, `anh_shop`, `tan_ra`, chữ viết tay `viet`, giấy kẻ `giay_ke`.
- `NNc/XONG` chỉ báo chạy hết, không báo thành công: 49c từng hỏng vì gắn tiếng vô một chữ không có trong câu. Phải thấy `video.mp4` rồi mới kiểm.
- Trong `moi/NN.py` đừng đặt hàm tên `vo, em, ra, nay, lac, tat, kf` vì trùng hàm nhịp. `gio(SC, j, "từ", lần)` đếm lần từ 1. `sv` không có `mo`, muốn mờ thì `them='fill-opacity=".1"'`.
- Cắt nhiều món từ một ảnh: ghi ra tên file mới, đừng ghi đè ảnh nguồn. Cây dài thì xoay đứng và đưa về cùng khung (`loat/cat3.py`), nếu không mỗi cây một cỡ.
