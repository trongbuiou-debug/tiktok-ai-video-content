---
name: "tiktok-hoat-hinh-review-san-pham"
description: Tự tải và phân tích video từ link TikTok, viết kịch bản và dựng video TikTok hoạt hình review sản phẩm có giỏ hàng, giọng miền Nam, hai gấu Bông và Mít kiểu D. Dùng khi người dùng gửi link TikTok hoặc đưa sản phẩm cần làm video.
---

# Video TikTok hoạt hình review sản phẩm

Học từ 7 video mẫu của một kênh affiliate TikTok Shop. Mỗi video gắn 1 sản phẩm, 1 vấn đề, 1 thói quen sai.

**Luật từ góp ý của người dùng (bắt buộc cho mọi video):**
1. Mỗi video một kịch bản và một hook khác hẳn, bựa, không theo khuôn. Tra `so-kich-ban.md` trước khi viết.
2. Tối đa 1 phút, tốc độ giữ nguyên 1x.
3. Có hướng dẫn dùng sản phẩm nhanh, 3 bước.
4. Hài bựa chứ không giảng bài, giọng vui tươi.
5. Lời thoại luôn to hơn hiệu ứng âm thanh.
6. Ảnh sản phẩm thật có mặt xuyên suốt video.
7. Nền đậm chất Việt Nam, sinh động, hợp nội dung.
8. Không dùng từ nhạy cảm (mục Từ nhạy cảm).
9. Khung hình cận, nhân vật và chữ không bị giao diện TikTok che (mục Khung an toàn).

10. Kịch bản chặt: bỏ mọi tình tiết thừa, lặp, không dính tới sản phẩm (mục Kịch bản chặt).
11. Câu bật cười phải nổi bật, có khoảng dừng riêng, không lướt qua (mục Nhấn câu bật cười).

Ngân hàng câu hook và cách chọn âm thanh: `hook-va-am-thanh.md`.

## Khi người dùng gửi link TikTok: tự tải về rồi phân tích
- Không yêu cầu người dùng tải tay. Chạy ngay: `python scripts/tai-video-tiktok.py "LINK"`. Nhận nhiều link một lúc. Với link kênh, thêm `-n 5` để lấy 5 video mới nhất. Đổi nơi lưu bằng `-o THU_MUC`.
- Mặc định lưu ở `tiktok-tai-ve/` trong thư mục đang đứng: `.mp4`, `.json` (tiêu đề, lượt xem, thích, chia sẻ) và `.vtt` (lời thoại TikTok tự nhận dạng, nếu có).
- Lấy lời thoại từ `.vtt`, không có thì chép lời bằng máy. Trích khung hình bằng ffmpeg khoảng 2 giây một ảnh để xem hình, nhãn chữ và nhịp cắt cảnh. Lời `.vtt` là máy nghe nên có thể sai chữ, đối chiếu với chữ trên màn hình.
- Script thử tải thẳng từ TikTok trước. Video gắn sản phẩm thường bị TikTok ẩn file hình trên web, khi đó script lấy qua tikwm.com (chỉ gửi link công khai).
- Chỉ khi mọi cách đều lỗi mới nhờ người dùng gửi file mp4.
- Video của người khác chỉ dùng để phân tích và học cách làm, không đăng lại hay cắt ghép vào video của mình.

## Khi người dùng gửi link sản phẩm: lấy thông tin và ảnh thật trước khi viết kịch bản
- Chạy ngay: `python scripts/tai-anh-san-pham.py "LINK" -o video/ten-san-pham`. Ra `anh/sp_01.png` và `san-pham.json` (tên, mã, link gốc, mã video liên quan).
- Link chia sẻ TikTok Shop mang sẵn tên và ảnh bìa. Trang sản phẩm Việt Nam thường trống khi mở từ máy chủ nước ngoài, nên muốn thêm ảnh hay thông số thì hỏi người dùng.
- Máy chủ ảnh (`p16-oec-sg.ibyteimg.com`) bị chặn thì xin mở mạng. Vẫn không được thì nói rõ là chưa có ảnh thật và nhờ người dùng gửi ảnh, không tự vẽ thay.
- Video liên quan chỉ dùng để hiểu sản phẩm, không cắt hình từ đó khi chưa có quyền.
- Mở ảnh ra xem kỹ: chữ trên bao bì, đời máy, dung tích, màu. Chỉ nói những gì có trên ảnh hoặc trong tên sản phẩm, kèm "shop ghi".
- **Ảnh thật phải có mặt ở mọi cảnh, có lý do trong truyện.** Trước khi viết `canh.py`, lập bảng: cảnh nào, món hàng nằm ở đâu, đang làm gì. Các cách đã dùng tốt:
  - Bông bán món đó: hàng treo trên `sap()`, cầm trên tay, chìa ra mời và bị Mít từ chối.
  - Món hàng cứu nguy: chặn kẻ gây rối, che chắn, giải quyết ngay trên màn hình.
  - Tách từng bộ phận từ ảnh thật (`anh_sp` với `cat`) để gắn lên vật vẽ. Sau cảnh lắp, vật đó giữ nguyên món hàng tới hết phim.
  - Cảnh lộ hàng: ảnh thật cao 450 đến 500 điểm, đứng giữa. Cảnh chốt đơn: cao khoảng 370.
- `anh_sp("sp_01.png", cao, [(x, y), ...])` tách món hàng theo đa giác, `("tron", x, y, r, r_trong)` tách món tròn; `dan_sp(im, L, x, y, rot, k)` dán lên hình. Lấy tọa độ bằng cách phóng ảnh kèm lưới số.
- Không sửa hình món hàng, không vẽ thêm tính năng. Đồ vật vẽ tay (điện thoại, bàn ghế) chỉ làm nền cho món hàng thật.
- Hàng là thực phẩm chức năng, thuốc, mỹ phẩm: kiểm tra nhãn cảnh báo bắt buộc trước khi dựng.

## Dựng video bằng gói này
Đường dẫn tính từ thư mục chứa SKILL.md. Cài đặt: xem README.md.
Nếu cạnh SKILL.md không có thư mục `scripts/`: lấy bộ đầy đủ ở https://github.com/trongbuiou-debug/tiktok-ai-video-content (hoặc `skill-nguon/` trong project).
1. Tạo thư mục cho video, ví dụ `video/ten-san-pham/`.
2. Viết `script.json` trong đó: danh sách cảnh, mỗi cảnh là danh sách `["B", "M" hoặc "A", "câu thoại"]` (B là Bông, M là Mít, A là nhân vật phụ). Câu nào cần đọc khác chữ hiện thì thêm phần tử thứ ba: `["M", "Shop ghi phủ sapphire", {"doc": "Sốp ghi phủ sa phia", "kieu": "la"}]`. Thêm `"ten": "Màn hình"` để đổi tên người nói riêng câu đó. Mẫu: `vi-du/kich-ban-12-camera-nghi-viec.json`.
3. Viết `canh.py` trong đó: mỗi cảnh một hàm `S0(t, ss)`, `S1(t, ss)`... trả về ảnh; `t` là giây trong cảnh, `ss` là giờ bắt đầu từng câu. Số hàm trong `SC` phải bằng số cảnh. Giữ nguyên các dòng đặt GOI, VD, dòng `exec` và dòng `run()` cuối. Chép phần đồ vật và cách gọi hàm từ `vi-du/canh-12-camera-nghi-viec.py` (mẫu đúng chuẩn mới nhất), không chép cốt truyện, rồi thay đồ vật, nền, nhãn cho sản phẩm mới. Hàm có sẵn: `B()`, `M()` vẽ gấu, `label()`, `small_caption()`, `bg()`, `chu_hook()` vẽ chữ hook to, `TIENG` và `MEME` rải âm thanh và hiệu ứng meme; xem `scripts/engine.py`, `scripts/dien_xuat.py` (diễn xuất, chuyển cảnh), `scripts/ve_co_ban.py`, `scripts/props2.py`, `scripts/nen_viet.py` (nền Việt Nam), `scripts/props3.py` (dép má, nón lá, sạp hàng, điện thoại có mặt mũi, tấm ảnh chụp).
4. `python scripts/lam-video.py video/ten-san-pham --buoc giong` tạo giọng đọc.
5. `python scripts/lam-video.py video/ten-san-pham --anh 3,20,35` xuất ảnh tĩnh tại các giây đó để kiểm tra hình. Thêm `--che` để thấy vùng bị giao diện TikTok che.
6. `python scripts/lam-video.py video/ten-san-pham --buoc dung` dựng `video.mp4`. Bỏ `--buoc` thì chạy cả hai bước.

## Việc cần hỏi người dùng trước
- Tên sản phẩm, 3 đến 5 tính năng thật trên nhãn, cách dùng, và vấn đề sản phẩm giải quyết.
- Không tự bịa tính năng. Nếu không đọc được trang sản phẩm thì ghi rõ chỗ nào là đoán và nói theo dạng "hãng công bố".
- Luôn kèm 1 hạn chế thật của sản phẩm và 1 lưu ý an toàn hoặc khi nào nên đi khám.

## Phân chia model để tiết kiệm token
- Model nhỏ (Haiku, Flash...): việc nặng nhưng đơn giản như chép lời thoại, tách caption, mô tả khung hình.
- Model vừa (Sonnet...): phân tích phong cách từng video, viết lại lời đọc.
- Model mạnh (Opus, Pro...): so sánh các kênh, đúc kết skill, viết kịch bản cuối.

## Một kiểu cốt truyện: hạn chót đời thường
Một trong nhiều cách kể, không áp cho mọi video. Chọn kiểu này thì viết 5 dòng sau rồi mới viết thoại.
1. **Muốn gì, sợ gì:** nhân vật cần một việc xong trước một hạn chót đời thường (má sắp qua, sắp trễ xe, khách tới). Nói ra ngay sau hook.
2. **Kẻ gây rối:** biến vấn đề thành nhân vật mini có mặt mũi (băng vụn bánh, mảng bám, sóng wifi lười). Nó xuất hiện, chọc quê, rồi bị dẹp ngay trên màn hình.
3. **Hai lần thử sai, lần sau tệ hơn lần trước:** mỗi lần thử sinh ra rắc rối kế tiếp. Nối các cảnh bằng "nên" hoặc "nhưng", không nối bằng "rồi".
4. **Cao trào ở khoảng 35 đến 45% video:** kẹt nhất, hết giờ. Sản phẩm bước vô đúng lúc này và tự tay giải quyết, không đứng yên cho đọc thông số.
5. **Cú lật cuối:** sau khi tưởng xong, một chuyện nhỏ làm mọi thứ quay lại đầu. Cú lật phải dính tới thói quen xấu ở hook, để câu "gửi đứa bạn..." tự nhiên.
- Giữ một sợi dây hồi hộp chạy qua nhiều cảnh, ví dụ đồng hồ đếm ngược `dong_ho()`.
- Tình huống phải có thật ngoài đời. Phóng đại nằm ở nét mặt và hành động, không nằm ở chuyện kể.
- Mẫu hoàn chỉnh: `vi-du/canh-06-ma-qua-choi.py` và `vi-du/kich-ban-06-ma-qua-choi.json`.

## Hook 3 giây đầu (phần quan trọng nhất)
Viết 5 câu hook theo 5 kiểu khác nhau (bảng ở mục Mỗi video một kịch bản khác hẳn và `hook-va-am-thanh.md`), rồi chọn câu làm người ta vừa quê vừa mắc cười.
- **Khung hình số 0 đã phải có chuyện:** dép bay vô mặt, đôi môi nứt chu sát màn hình. Không chào, không dẫn dắt, không "Bông ơi". Khung này cũng là ảnh bìa nên chữ phải đọc được ngay.
- **Câu đầu ngắn, tối đa khoảng 9 chữ một vế,** nghe là tò mò hoặc bật cười. Cà khịa thẳng mặt chỉ là một kiểu ("Môi như giấy nhám mà đòi hôn ai?", "Câu ba tiếng, được có chiếc dép! Ra chợ mua cá đi ba!"), các kiểu khác ở mục Mỗi video một kịch bản khác hẳn.
- Chữ hook dùng `chu_hook()`, chữ to viền đen, vế gây cười màu vàng. Giấu phụ đề câu đó bằng `AN_PHU_DE`.
- Ngay sau câu hook: `boom` cùng `MEME` "dap" hoặc "xam", chừa 0,4 giây cho người xem cười, rồi Mít cãi lại ("Xúc phạm nhau hả?").
- Hook phải dính tới vấn đề của sản phẩm. Cú lật cuối và câu kêu gọi nhắc lại đúng trò đùa của video đó, mỗi video một kiểu.
- **Giới hạn của "toxic":** chê thói quen, tay nghề, sự lì lợm. Không chê ngoại hình bẩm sinh, cân nặng, vùng miền, giới tính, nghèo khó, bệnh tật. Không dọa sai sự thật về sức khỏe, không nói quá công dụng.

## Mỗi video một kịch bản khác hẳn (bắt buộc)
Người dùng đã chốt: hook phải bựa và không video nào giống video nào. Trước khi viết:
1. Mở `so-kich-ban.md`, xem các video đã làm. **Không dùng lại kiểu hook của 5 video gần nhất,** không lặp bối cảnh, câu đùa, cú lật và câu kêu gọi đã có trong sổ.
2. Nghĩ 5 ý tưởng thuộc 5 kiểu khác nhau trong bảng dưới, mỗi ý một dòng. Bỏ ý nào nghe quen, nghe giống quảng cáo, hoặc phải giải thích mới hiểu. Chọn ý vừa mắc cười vừa làm lộ đúng vấn đề của sản phẩm.
3. Làm xong thì ghi thêm một dòng vô sổ.

| Kiểu | Cách làm | Ví dụ |
|---|---|---|
| Đồ vật nổi loạn | Món đồ bị hành quá nên nghỉ việc, kiện, bỏ nhà đi, đòi ly thân | Camera nộp đơn nghỉ việc với sếp Mít |
| Người ngoài hiểu lầm | Tiếng động hay dáng vẻ bị tưởng thành chuyện khác, người đó làm theo | Lau camera rột rột, dì Sáu tưởng cạo vảy cá, xách rổ qua mua |
| Nghi lễ lố | Chuyện nhỏ xíu mà làm như đám cưới, lễ trao giải, họp báo, thi hoa hậu | Lễ trao giải "Miếng kính dơ nhất năm" |
| Phóng viên hiện trường | Tường thuật trực tiếp một chuyện vặt như tin nóng | Trực tiếp từ đáy túi quần |
| Tính tiền sòng phẳng | Lập hóa đơn, bảng giá, hợp đồng cho thói quen xấu | Hóa đơn: phí chịu đựng 3 năm |
| Đảo vai | Đồ vật làm chủ, người thành đồ vật; thú cưng dạy người | Cái gối đi mua người mới |
| Phim lệch thể loại | Kể chuyện vặt bằng giọng phim trinh thám, cổ trang, cải lương, thể thao | Bình luận viên bóng đá tả cảnh lau nhà |
| Khoe sai chỗ | Nhân vật tự hào hết cỡ về một chuyện quê | "Ba năm chưa rửa bình nước, tui giữ hương vị!" |
| Người mua khó tính | Trả giá, hỏi câu trời ơi, sản phẩm phải ứng biến | "Có loại nào xài một mắt thôi hông?" |
| Thư từ, tin nhắn | Món đồ nhắn tin, viết thư, để lại lời nhắn trên tủ lạnh | Tin nhắn thoại của cái nồi cơm |

Hết bảng thì tự nghĩ kiểu mới rồi thêm vô bảng. Không cứ phải có hàng xóm, chiếc dép hay má.

**Sáu điều video nào cũng cần, kể theo kiểu gì cũng được:**
1. Khung hình 0 có chuyện và chữ hook đọc được ngay. Sản phẩm có mặt trong khung hình này.
2. Vấn đề thật mà người xem thấy mình trong đó, kể bằng tình huống cụ thể (áo dính nước mắm), không nói chung chung.
3. Lộ hàng ở giây 18 đến 24 bằng ảnh thật nguyên bản.
4. **Hướng dẫn dùng nhanh,** xem mục dưới.
5. Một đến hai thông tin chỉ thẳng trên ảnh thật (phóng to, khoanh đỏ bằng `khoanh()`), và một điều món này không làm được. Hay nhất là cho điều đó thành cú lật cuối (màn hình cũng xin nghỉ vì kính không che nó).
6. Câu kêu gọi gắn với trò đùa của riêng video đó.

## Kịch bản chặt: mỗi câu phải có việc để làm
Người dùng đã chê bản đầu của ví dụ 13: đoạn "gấu đời cũ, hơi lì, ba ngàn, có kèm cái nón" mắc cười một chút nhưng không dính gì tới sợi cáp. Viết xong thì rà từng câu trước khi thu giọng:
1. **Câu này làm việc gì?** Chỉ giữ câu lộ ra vấn đề, đẩy chuyện đi tiếp, giới thiệu sản phẩm, hoặc là câu bật cười về chính vấn đề hay sản phẩm đó.
2. **Bỏ thử câu đó.** Chuyện vẫn hiểu và không bớt cười thì bỏ luôn.
3. **Nối cảnh bằng "nên" hoặc "nhưng".** Cảnh nào chỉ nối được bằng "rồi" là cảnh rời, bỏ hoặc viết lại. Viết mạch truyện ra một dòng trước khi viết thoại. Ví dụ 13: khoe cổ vật → thử vô pin mới được 1% → hở lõi nên định giá không đồng → đổi sợi mới → chỉ cách xài thì lộ ra Mít làm hư sợi cũ → sợi mới cũng bị đem quấn băng keo.
4. **Không nói lại.** Một chuyện, một trò đùa, một cảnh chỉ xuất hiện một lần. Đã cho xem thì khỏi kể. Chỉ được nhắc lại khi nhắc để lật.
5. **Cú lật cuối phải mọc ra từ sản phẩm** (dây mới cũng đem quấn băng keo, vua nam châm dính vô muỗng), không lôi chuyện ngoài vô.
6. **Đoạn giới thiệu sản phẩm là đoạn phải mắc cười nhất.** Mỗi thông tin gói trong một câu ví von đời thường: "Có áo sẵn, khỏi quấn băng keo!", "Quân bám bàn như Mít bám má!". Hình phải diễn đúng câu ví von đó.

## Nhấn câu bật cười
- Mỗi video chọn 4 đến 6 câu mắc cười nhất, khai trong `canh.py`: `CHOT = {(cảnh, câu): (giây dừng, cx, cy)}`. Sau câu đó máy tự zoom vô (cx, cy) rồi giữ, phụ đề hiện trọn câu chữ to màu vàng, nhạc im, nhãn khác ẩn đi.
- Dừng 0,6 đến 1 giây, cú lật cuối 1 đến 1,3 giây. (cx, cy) là mặt người vừa nói hoặc món đồ gây cười, kiểm tra để mặt không lọt ra ngoài khung.
- Rải một tiếng đập ở `("cuoi", .05)` rồi một tiếng dư âm ở `("cuoi", .4)`. Mặt nhân vật giữ nguyên vẻ tỉnh rụi hay sốc trong lúc dừng.
- Giờ dành cho khoảng dừng lấy từ câu thừa đã bỏ, không lấy bằng cách đọc nhanh hơn. Không nhấn quá 6 câu, nhấn hết thì không còn câu nào nổi.

**Sản phẩm là một nhân vật:** có mặt mũi, phản ứng theo chuyện. Chỉ thêm mắt miệng vô chỗ trống của ảnh thật (`the_mat()`), không che chữ. Lúc lộ hàng và đọc thông tin thì dùng ảnh không mặt.
**Kiểm tra nguyên nhân trước khi viết,** con số dẫn từ ngoài phải ghi rõ là nói về cái gì, chỗ shop không ghi thì nói là không ghi.
Phân tích video mẫu người dùng khen: `phan-tich/phan-tich-video-7-toner-danh-ghen.md`.

## Hướng dẫn dùng nhanh (video nào cũng phải có)
- Ngay sau lúc lộ hàng, dài 6 đến 10 giây, **3 bước**, tối đa 4. Mỗi bước một câu dưới 6 chữ, một hành động nhìn là làm theo được, một nhãn "1. LAU SẠCH BỤI".
- Có thanh 1, 2, 3 trên màn hình, bước xong thì đánh dấu xanh (`buoc()` trong ví dụ 12). Mở bằng nhãn "HƯỚNG DẪN NHANH".
- Quay cận: tay gấu, sản phẩm thật và chỗ cần dùng chiếm phần lớn khung hình.
- Bước phải đúng với nhãn, trang sản phẩm hoặc cách dùng thông thường của loại đồ đó. Không chắc thì hỏi người dùng. Đồ ăn, thuốc, mỹ phẩm, đồ điện thì kèm một lưu ý an toàn.
- Sau 3 bước có thể thêm một câu của Mít, nhưng chỉ khi nó dính tới bước vừa nói ("Rút thì cầm đầu, đừng giật dây!" rồi Mít: "Trời! Tui giật ba năm nay!"). Không có câu hay thì qua cảnh luôn.

## Độ dài: tối đa 1 phút
- Thành phẩm **50 đến 60 giây**, không bao giờ quá 60. `lam-video.py` báo lỗi khi quá.
- Tốc độ 1x nên phải cắt chữ: cả kịch bản khoảng 150 đến 170 chữ, 16 đến 18 câu, 8 cảnh, chừa 4 đến 6 giây cho các khoảng dừng. Dài quá thì bỏ bớt câu, không tua nhanh.
- Chia giờ: hook 5 giây, vấn đề 12, lộ hàng 6, hướng dẫn 8, thông tin 10, cú lật 8, kêu gọi 8.

## Khung tham khảo (chỉ dùng khi bí, không áp cho mọi video)
Khung này là thứ tự thông tin. Cốt truyện ở trên quyết định chuyện gì xảy ra trong từng cảnh.
1. Hook cà khịa 0 đến 3s, Mít cãi lại tới giây 5.
2. Thử sai lần 1: Mít chống chế, làm ẩu, Bông khen đểu ("Ừ, bóng được ba giây. Giỏi ghê!").
3. Vì sao sai: đúng **một câu**, nói như chửi yêu ("Nước miếng bay hơi, kéo khô môi luôn đó cha nội!"). Hình tự giải thích phần còn lại. Chỉ dẫn nguồn khi có nguồn thật, đưa lên nhãn chữ chứ không đọc.
4. Thử sai lần 2, tệ hơn, hết giờ.
5. Bông giật việc, lộ sản phẩm như rút bảo bối. Mít hiểu lầm một câu ngớ ngẩn.
6. Sản phẩm ra tay, kẻ gây rối bị dẹp.
7. 2 đến 3 thông tin trên nhãn ("shop ghi..."), chen một câu phá đám của Mít, rồi lưu ý an toàn gói trong câu đùa ("Hông ai muốn thành gấu nướng đâu!").
8. Cú lật cuối: thói quen xấu quay lại, vật trong hook quay lại.
9. CTA: "[Sản phẩm] tui để ở giỏ hàng đó. Gửi cho đứa [hình ảnh ở hook] liền đi!"

## Từ nhạy cảm (bắt buộc, lọc trước khi thu giọng)
- Áp dụng cho lời thoại, chữ hook, nhãn, bong bóng, câu chêm âm thanh, cả hình vẽ và mô tả khi đăng.
- Né hẳn: chuyện hở hang, cởi đồ, dù là đùa với đồ vật; chết chóc, ma quỷ, thương tích ("chết cha", "bất tử", "hết cứu"); đánh đập, vũ khí, cờ bạc, chất cấm; xúc phạm người; khẳng định quá mức ("tuyệt đối", "tốt nhất", "100%"); tên nền tảng khác (Zalo, Facebook, Shopee...); tên thương hiệu lớn (nói "điện thoại", không nói "iPhone").
- `lam-video.py` tự chạy `scripts/loc_tu.py` và dừng nếu còn từ cấm. Chạy riêng: `python scripts/loc_tu.py video/ten-san-pham`. Không sửa bộ lọc để cho qua, hãy đổi câu. Thấy từ mới bị gắn cờ thì thêm vào `CAM`.
- Không viết lách kiểu "ch.ết", "f@cebook".
- Máy chỉ bắt từ, không hiểu ý. Tự đọc lại cả kịch bản và xem hình coi có ý nào hiểu sang chuyện nhạy cảm được không.
- Cách đổi mà vẫn bựa: mượn chuyện đời thường vô hại. Camera chưa có kính là "chưa đội nón bảo hiểm"; "Chết cha!" thành "Trời ơi!"; "nhát ma" thành "treo quán chè".
- TikTok không công bố danh sách từ chính thức, nên không hứa với người dùng là chắc chắn không bị gắn cờ.

## Lời đọc: cãi nhau, không giảng bài
- Kiểu miền Nam: nè, nha, á, ba, cha nội, hông, dữ thần, trời ơi, ủa, vô, xài.
- Mỗi câu tối đa khoảng 12 chữ. Một người không nói quá 2 câu liền. Sau mỗi thông tin phải có một câu cãi, chọc hoặc hỏi ngớ ngẩn.
- **Phép thử giảng bài:** đọc riêng từng câu. Nếu nghe như sách giáo khoa hay tờ hướng dẫn ("X giúp Y nhờ Z") thì viết lại thành câu cà khịa, câu than hoặc câu cãi. Cấm mở câu bằng "Bạn có biết", "Thực ra", "Theo nghiên cứu", "Đầu tiên".
- Thông tin sản phẩm vẫn phải đúng nhãn. Hài nằm ở câu trước và câu sau, không nằm ở con số.
- Câu trend chỉ dùng tối đa 1 câu mỗi video và chỉ khi hợp cảnh, vì trend cũ rất nhanh.
- Bông cà khịa và giới thiệu sản phẩm. Mít làm ẩu, cãi cùn, lãnh hậu quả.

## Tốc độ 1x
- `NHIP = 1.0`, không tua nhanh video. Người dùng đã chốt, không tự đổi lại.
- Muốn lẹ thì cắt chữ, cắt khoảng lặng, cho hai đứa cãi chan chát. Khoảng ngập ngừng trong câu tự được rút còn 0,2 giây.
- Khoảng nghỉ giữa hai câu 0,16 giây. Chỉ chừa lặng bằng `NGHI` khi có hành động lấp vô.

## Hiệu ứng âm thanh: nhiều loại nhưng nhỏ hơn lời thoại
- **Lời thoại là chính.** Máy trộn tự hạ hiệu ứng và in ra mức chênh: phải nhỏ hơn lời thoại từ 12 dB lúc có người nói, từ 6 dB lúc nghỉ. Chưa đạt thì giảm `LUC_NOI`, `LUC_NGHI`, `TRAN` trong `scripts/sfx_mix4.py`, đừng vặn to từng tiếng.
- Không dùng `loudnorm` động khi xuất vì nó kéo to đoạn nghỉ, làm hiệu ứng át lời.
- Kho hơn 50 tiếng trong `scripts/am_thanh.py`, tự tạo bằng code nên không dính bản quyền, cộng câu chêm giọng máy `g_...` ("Quê chưa!", "Trời đất ơi!"; không dùng `g_het_cuu`). Xem danh sách: `python scripts/am_thanh.py`. Xuất mp3 để dùng trong CapCut: `python scripts/am_thanh.py THU_MUC`.
- Rải bằng `TIENG = [(cảnh, câu, mốc, "tên", độ to)]`. Mốc là giây trong câu, `"cuoi"`, `("cuoi", .1)`, hoặc một chữ trong câu để tiếng rơi đúng chữ đó.
- Mỗi cảnh 3 đến 6 tiếng tự đặt, ngoài tiếng nhãn chữ tự kêu. Cả video ít nhất 25 loại khác nhau. 3 giây đầu ít nhất 3 tiếng.
- Công thức cú đập: dồn (`don`, 1,1 giây) → im → đập (`boom`, `gay`, `tat`) → dư âm (`g_que`, `ngo`, `de`). Tiếng đập rơi **sau** chữ gây cười, không đè lên chữ.
- `boom` tối đa 5 lần mỗi video, câu chêm `g_` tối đa 4 lần, nhiều hơn là lờn.
- `MEME = [(cảnh, câu, mốc, "dap" | "xam" | "chop", dài, x, y)]` đi kèm tiếng: "dap" đập zoom với `boom`, "xam" đứng hình trắng đen với `g_que`, "chop" chớp trắng với `set`.
- Trang myinstants.com người dùng gửi: nghe để biết tiếng nào đang hot rồi chọn tiếng tương đương trong kho. Trang không ghi giấy phép cho từng tiếng, nhiều tiếng cắt từ phim, game, giọng người thật, nên không tải về ghép vô video gắn giỏ hàng.

## Nhân vật: Bông và Mít, kiểu D (đã chốt, dùng cho mọi video)
- Không vẽ lại nhân vật có bản quyền của người khác (như Bubu, Dudu). Chỉ làm nếu người dùng chứng minh có giấy phép.
- Gấu tròn lùn mập ú, thân giọt nước liền với đầu, tai tròn nhỏ, bàn chân tròn. Vẽ bằng SVG bezier rồi rasterize cho viền mượt.
- Viền nâu đậm #4E3229 dày 5, tô gradient mềm, mắt đen to có 2 đốm sáng, mũi bầu dục, má hồng gradient.
- Bông: gấu trắng, nơ đỏ trên tai phải, giọng nữ miền Nam. Mít: gấu nâu, mũ len xanh lá có quả bông, tàn nhang, giọng nam miền Nam.
- Nhân vật phụ cùng khung thân, cùng viền và gradient, chỉ đổi màu lông và phụ kiện.
- Mỗi lần đổi hoặc vẽ lại nhân vật: làm vài kiểu cho người dùng chọn trước khi dựng video.
- Cử động: miệng 4 mức theo độ to giọng đúng người đang nói, chớp mắt khoảng 3,7 giây, thở nhẹ, nghiêng đầu, nhún khi hào hứng. Danh sách tâm trạng ở mục Chuyển cảnh và diễn xuất.
- Tay luôn ở trước thân, không băng qua mặt, không chồng tay giữa hai nhân vật. Vật cầm gắn đúng bàn tay. Khi có bàn, vẽ gấu trước rồi bàn sau, đồ vật nằm trên mặt bàn.

## Chuyển cảnh và diễn xuất
**Chuyển cảnh phải có lý do trong truyện.** Đặt `CHUYEN` trước dòng `exec` trong `canh.py`:
| Kiểu | Khi nào dùng |
|---|---|
| `"cat"` | Mặc định khi đổi ý. Cắt đúng chữ đầu câu, đổi hẳn cỡ cảnh (toàn cảnh sang cận cảnh) |
| `("lao", {"x":..,"y":..})` | Chui vô bên trong một vật: khe ghế, chân răng, sợi tóc |
| `"lia"` | Có người lao tới, đổi thế trận |
| `("hut", {...})`, `("phu", {"ve": ham})` | Chuyển bằng chính sản phẩm hay đồ vật: máy hút nuốt cảnh, bọt tràn màn hình |
| `("tron", {...})` | Trở về chuyện chính sau đoạn giải thích |
| `"truot"` | Kiểu cũ, hạn chế dùng |
- Không dùng một kiểu quá 2 lần liền nhau, trừ `cat`. Nhãn chữ tự co lại trước khi hết cảnh.
- `NGHI = {(cảnh, câu): giây}` chừa khoảng lặng trước câu đó cho hành động. `(cảnh, "cuoi")` thêm giây cuối cảnh. Cú lật cần 1 đến 1,5 giây không lời.
- `NHAC = {cảnh: "bua" | "vui" | "cang" | "hung" | "im"}` đổi nhạc theo cảm xúc. Cảnh hook dùng "bua" (tuba nhí nhố).

**Diễn xuất**
- Mỗi câu thoại có một hành động với đồ vật (cầm, thổi, kéo, ngã, chỉ), không đứng nói. Người không nói vẫn phải phản ứng.
- Mỗi hành động đủ 3 nhịp: lấy đà, làm, dư âm. Dùng `nhay()`, `di()`, tham số `sq` (co giãn), `rot` (nghiêng), `step` (bước chân).
- 12 tâm trạng: happy normal shock worry angry brave smug laugh love dizzy panic cry. Đổi tâm trạng ít nhất 1 lần mỗi cảnh. Mắt nhìn đúng chỗ có chuyện bằng `look`, `turn`.
- Phụ kiện mặt `acc`: `vun` (dính vụn), `kinh` (kính đen), `phong` (phồng má).
- Biểu cảm phụ: `mo_hoi`, `sao_quay`, `cham_than`, `bui_dat`, `tia_nhan` (tia sốc), `bong_noi` (bong bóng thoại). Nhân vật mini: `mini()`.
- Máy quay `may_quay(im, zoom, cx, cy, rung(...))`: cận mặt lúc sốc, lùi ra để hé lộ, rung khi va chạm. Gọi trước khi vẽ nhãn.
- **Quay cận:** một nhân vật thì cao 420 đến 500, hai nhân vật thì 330 đến 400, chân chìm dưới thẻ sản phẩm cũng được. Mặt phải nằm ở y 700 đến 1100 của cảnh, x 90 đến 610. Gấu đứng trong vùng trống ở mục Khung an toàn. Không để gấu nhỏ dưới đáy với khoảng trống lớn ở giữa.
- Nhân vật phụ dùng chữ `"A"` trong `script.json`, vẽ bằng `A()`. Có sẵn má: tóc uốn, khăn rằn, giọng Kim Thanh. Đổi tên bằng `TEN_PHU`.
- Gắn tiếng vào hành động trong hàm cảnh: `once("khóa", "tên", t, giây)`. `luc(câu, "chữ")` cho biết giây nói tới chữ đó, dùng để canh hành động và nhãn khớp lời.

## Nền Việt Nam (chọn theo nội dung từng cảnh)
Gọi `nen(im, "loại", t)` ở đầu hàm cảnh. Nền tự vẽ, có vật cử động sẵn (xe máy chạy ngang, đèn nháy, lá rơi, gà đi dạo). Tham số thứ tư làm nhạt nền, tăng lên 0,3 khi cảnh có nhiều đồ vật nhỏ.
| Loại | Cảnh gì | Hợp với |
|---|---|---|
| `hem` | Hẻm Sài Gòn, nhà ống, dây điện, đồ phơi | đồ công nghệ, chuyện hàng xóm, sạp hàng |
| `cho` | Chợ, dù bạt, sạp trái cây, nón lá | đồ bếp, đồ ăn, ham rẻ, trả giá |
| `caphe` | Cà phê cóc, tường vàng, ghế nhựa | tám chuyện, đồ cá nhân, chờ người |
| `nha` | Sân nhà mái ngói, dừa, chuối, mai vàng | chuyện với má, đồ gia dụng, Tết |
| `loto` | Sân khấu hội chợ lô tô | lộ sản phẩm, tấu hài |
| `vanphong` | Công ty nhỏ, tủ hồ sơ, bằng khen, bình nước, mèo thần tài | sếp và nhân viên, tăng ca, phỏng vấn |
| `dalat` | Đồi thông, sương trôi, nhà gỗ | đi chơi, trời lạnh, sương mờ |
| `coxua` | Trường quay định giá đồ cổ, tủ gốm, lồng đèn | khoe đồ cũ, họp báo, trao giải |
| `xedo` | Trong xe đò, cảnh chạy ngoài cửa sổ | đi đường xa, về quê, xe xóc |
| `hutieu` | Quán hủ tiếu, tủ kính, nồi nước lèo bốc khói | ăn uống, tin nóng, tám chuyện |
| `phong` | Phòng trọ, cửa sổ song sắt, lịch bloc, quạt máy, thằn lằn | thói quen xấu khi ở một mình, hàng xóm nghe qua vách |
| `song` | Miền sông nước, ghe chợ nổi | đồ câu, đi chơi |
- Mỗi video ít nhất 4 nền khác nhau. Không dùng nền trơn hay nền tia sáng trống cho quá 1 cảnh.
- Cần chỗ khác (bếp, quán lẩu, bến xe) thì vẽ thêm một loại trong `scripts/nen_viet.py`, cùng viền nâu và bảng màu.
- Trang nền như magnific.com chỉ xem để lấy ý bố cục và màu. Không tải hình của họ khi chưa có giấy phép.
- Chữ bảng hiệu tự đặt, không dùng tên quán có thật. Nhãn chữ không đè lên bảng hiệu và phụ đề.

## Khung an toàn: không để giao diện TikTok che (bắt buộc cho mọi video)
Khi đăng, TikTok đè ô tìm kiếm lên đầu video, cột nút bên phải, thẻ sản phẩm cùng tên kênh và mô tả ở dưới. Điện thoại dài còn xén mỗi bên khoảng 34 điểm. Số đo từ ảnh chụp thật của người dùng, tính trên khung 720x1280:
| Vùng bị che | Vị trí |
|---|---|
| Ô tìm kiếm | y dưới 134 |
| Cột nút (tim, bình luận, lưu, chia sẻ) | x trên 596, y từ 585 |
| Thẻ sản phẩm, tên kênh, mô tả | y trên 980 |
| **Vùng trống để diễn** | **x 40 đến 592, y 138 đến 975** |
- Mặt nhân vật, bàn tay đang làm việc, sản phẩm, nhãn, phụ đề, dòng chú thích phải nằm trong vùng trống. Bên dưới chỉ để sàn nhà, mặt bàn, bàn chân gấu.
- Đầu mỗi hàm cảnh dùng `im = khung()` thay cho `Image.new("RGBA", (W, H))`. Vẫn vẽ theo tọa độ 720x1280 như cũ, máy tự thu cảnh còn 0,8 rồi dồn lên trên, sang trái, nền tự tràn ra phần bị che. Phụ đề và tên người nói đã nằm sẵn dưới ô tìm kiếm.
- Tọa độ trong cảnh khi dùng `khung()`: chân gấu ở y 1130 đến 1255, gấu cao 250 đến 350; x của gấu bên phải tối đa khoảng 575; nhãn chữ ở y 360 đến 480; `chu_hook()` ở y khoảng 205; dòng chú thích ở y 425 đến 440, không để dưới đáy.
- Cảnh trung và cận: phóng máy quay dưới 1,1 lần khi có nhãn ở trên, vì phóng to sẽ đẩy nhãn đè lên phụ đề. Muốn cận mặt thì tâm máy quay đặt đúng mặt.
- Mũi tên chỉ giỏ hàng đặt bên trái, ngay trên thẻ sản phẩm (tọa độ cảnh 70, 1075).
- **Kiểm tra:** `python scripts/lam-video.py video/ten-san-pham --anh 3,20,35 --che` phủ đỏ các vùng bị che. Xem ít nhất 2 ảnh mỗi cảnh; mặt nào dính vùng đỏ thì dời lại.
- TikTok đổi giao diện thì xin ảnh chụp mới, sửa `VUNG_CHE` và `AN_TOAN` trong `scripts/ve_co_ban.py`.

## Hình ảnh và dựng
- Hoạt hình 2D phẳng, dọc 720x1280. Trong mỗi cảnh luôn có chuyển động mới mỗi 1 đến 2 giây.
- Giữ một sân khấu chung cho phần khoa học. Trong cùng sân khấu thì đổi màu nền, đồ vật đi vào đi ra. Sang chỗ khác thì xem bảng chuyển cảnh.
- Nhãn từ khóa in hoa, đặt dưới phụ đề: đỏ là cảnh báo, xanh lá là đúng, vàng là ý chính. Phụ đề chạy từng chữ (karaoke) ở trên, có thẻ tên người nói (Bông đỏ, Mít xanh).
- Cảnh sản phẩm có dòng chú thích "Ảnh thật, thông tin theo mô tả của shop", vẽ sau cùng để gấu không che.
- Nhạc nền tự nhỏ lại khi có người nói và khi có hiệu ứng âm thanh.

## Giọng đọc (VieNeu-TTS, mã nguồn mở)
- Bông: "Mỹ Duyên". Mít: "Đức Trí". Má: "Kim Thanh". Cao độ và nhịp nói đã chốt nằm trong `scripts/post_vo.py` (`CAO`, `LE`), không cộng thêm tua nhanh.
- **Giọng phải bựa, không đều đều như giảng bài.** Mỗi cảnh ít nhất một câu có `kieu`:
  - `la`: la làng, hoảng hồn, quát yêu. `treu`: nhõng nhẽo, chọc quê. `xiu`: tỉnh rụi, nói ngang. `loa`: rao hàng hội chợ. `nhi`: giọng tí hon cho đồ vật biết nói.
- Lời viết để diễn: câu cụt, dấu chấm than, hỏi ngược, tiếng đệm (Ủa? Ê! Á! Trời đất ơi!). Chèn được `[cười]`, `[thở dài]`, `[hắng giọng]` vô `doc`, nhiều nhất 3 lần mỗi video vì tính năng này còn thử nghiệm.
- Từ tiếng Anh viết theo cách đọc trong `doc` ("ca mê ra", "sốp"), phụ đề vẫn hiện chữ gốc.
- Máy in số "lên xuống" (nửa cung) cho từng câu. Dưới 10 là đang đọc bài, viết lại câu cho có cảm xúc rồi thu lại.
- Chỉ chạy một lượt thu giọng tại một thời điểm, chạy chồng nhau sẽ rất chậm.
- Câu không đổi chữ thì giữ giọng cũ. Mỗi câu tạo 5 bản với temperature 1,2, giữ bản lên xuống giọng nhiều, nhấn nhá mạnh và rõ chữ. Nếu có cài `faster-whisper`, máy tự nghe lại và ưu tiên bản rõ chữ.
- Câu hook phải nghe rõ từng chữ. Chưa rõ thì xóa file `vo_raw/0_0.txt` rồi chạy lại `--buoc giong` để thu lại riêng câu đó.
- Khi tải model đặt HF_HUB_DISABLE_XET=1. Cần cho phép huggingface.co.

## Kiểm tra trước khi giao
- Xem riêng 3 giây đầu: khung hình 0 có chuyện chưa, chữ hook đọc được chưa, có thấy mắc cười hay bị chọc quê không. Chưa thì viết lại hook.
- Đọc to cả kịch bản, câu nào nghe như thầy cô thì sửa.
- Giao kèm 2 câu hook dự phòng để người dùng thử A/B khi đăng.
- Chạy lại máy chép lời để chắc giọng đọc đúng chữ.
- So với `so-kich-ban.md`: không trùng kiểu hook, trò đùa, cú lật nào.
- Dài không quá 60 giây, có hướng dẫn dùng nhanh 3 bước.
- Xem video tắt tiếng: vẫn hiểu chuyện gì xảy ra thì đạt.
- Xem vài ảnh tĩnh để chắc tay chân không bị cắt nhau.
- Kiểm tra ảnh sản phẩm thật có mặt ở mọi cảnh, mức chênh âm thanh đạt, nhãn không đè phụ đề, không mặt nào bị giao diện TikTok che (`--che`).
- Tin nhắn giao hàng luôn có: file video để bấm mở, và **link sản phẩm gốc** người dùng đã gửi.
- Chỉ đóng gói zip khi người dùng nhờ.