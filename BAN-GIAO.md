# Bàn giao project TIKTOK-VIDEO

Cập nhật ngày 23/12/2026. Viết cho người, hoặc Claude Code, làm tiếp trên máy mà chưa đọc cuộc trò chuyện cũ.

Repo này công khai, nên bản bàn giao không ghi hoa hồng, số liệu tài khoản hay mật khẩu. Những thứ đó nằm trong gói `du-lieu-rieng.zip` ở thư mục project trên Claude (xem mục 5).

> **Cập nhật 27/12/2026:** nhân vật nay là **Nợ và Đời**, bộ dựng ở `characters/nhan-vat-moi/bo-dung/`, món hàng phải ra ở giây 3 đến 6. Đã làm tới video 52. Phần bên dưới viết ngày 23/12, chỗ nào khác thì theo `SKILL.md`, `so-hoc.md` và `so-kich-ban.md`.

## Bắt đầu nhanh trên máy

```
git clone https://github.com/trongbuiou-debug/tiktok-ai-video-content.git
cd tiktok-ai-video-content
./cai-skill.sh          # nối 3 skill vào ~/.claude/skills
```

1. Cài Python, ffmpeg, cairo và các gói theo [README.md](README.md), mục Cài đặt.
2. Giải nén `du-lieu-rieng.zip` vào thư mục `du-lieu-rieng/` trong repo. Git đã được dặn bỏ qua thư mục này.
3. Mở `claude` ngay trong thư mục repo. Claude Code tự đọc `CLAUDE.md`, rồi được dẫn tới file này.
4. Thử bằng câu: `Đọc BAN-GIAO.md. Làm video cho sản phẩm này: [link]. Đưa 2 hook cho tôi chọn trước khi dựng.`

---

## 1. Mục tiêu của project

Làm video TikTok hoạt hình ngắn để bán hàng affiliate (gắn giỏ hàng, ăn hoa hồng) cho thị trường Việt Nam, bằng một quy trình AI lặp lại được mỗi ngày:

1. **Săn hàng:** mỗi ngày chọn khoảng 10 sản phẩm có tiềm năng, có hoa hồng.
2. **Làm video:** từ link sản phẩm ra video dọc 720x1280, dưới 1 phút, hai gấu Bông và Mít nói giọng miền Nam.
3. **Đăng bài:** soạn sẵn caption, hashtag, giờ đăng, mẹo giỏ hàng. Chủ kênh tự đăng.
4. **Học hằng ngày:** học thêm từ video mẫu và số liệu thật của kênh, rồi sửa skill.

Tiêu chí mới nhất chủ kênh nhấn mạnh (22/12/2026): **nội dung phải có ích cho người coi và người mua**, lời thoại như người nói với người, vẫn bựa và mắc cười.

---

## 2. Những gì đã làm xong

### Ba skill

| Skill | Nằm ở | Tình trạng |
|---|---|---|
| `tiktok-hoat-hinh-review-san-pham` | gốc repo | Bản 1.6. Đã dựng video cho 9 sản phẩm (đánh số 01 đến 14). **Cách viết mới của bản 1.6 chưa dựng ra video hoàn chỉnh nào** |
| `tiktok-toi-uu-dang-bai` | `cac-skill-khac/tiktok-toi-uu-dang-bai/` | Đã soạn thử gói đăng bài cho video 14. Chưa chạy trọn quy trình từ link tới bài đăng |
| `tiktok-san-loc-san-pham-viral` | `cac-skill-khac/tiktok-san-loc-san-pham-viral/` | Đã quét thử trên web ngày 22/12 và ra 2 bảng top 10. Phần điều khiển iPhone chưa chạy trên máy thật |

### Công cụ dựng video (`scripts/`)

- Tải video từ link TikTok, tải tên và ảnh thật của sản phẩm.
- Tạo giọng, vẽ hình bằng code Python, trộn nhạc và hơn 50 hiệu ứng tự tạo, xuất mp4. Không cần card đồ họa.
- 12 nền Việt Nam, 12 biểu cảm, 7 kiểu chuyển cảnh, hình giải thích (kính lúp, thẻ đố, cột so sánh).
- Tự soát: từ nhạy cảm, vùng bị giao diện TikTok che, độ dài, phần có ích, độ to của hiệu ứng so với lời.

### Video đã làm

File mp4 nằm ở thư mục `videos/` của project trên Claude, không có trong repo. Cột "bản mới nhất" là bản nên dùng.

| Số | Sản phẩm | Bản mới nhất | Link sản phẩm | Ghi chú |
|---|---|---|---|---|
| 01 đến 03 | Dầu sáp ong lau gỗ LOXUS | `video-03-loxus-bong-va-mit-kieu-D` | [link](https://vt.tiktok.com/ZS9aqaace4fMe-CoGf5/) | Các bản thử giọng và nhân vật, hàng vẽ minh họa |
| 04 | Kích sóng Wifi 6 | `video-04-kich-song-wifi-6-bong-va-mit` | [link](https://vt.tiktok.com/ZS9abrmfpvJ17-WKnIW/) | Hàng vẽ minh họa |
| 05, 06 | Máy hút thổi bụi BFJ | `video-06-may-hut-bui-ma-qua-choi` | [link](https://vt.tiktok.com/ZS9abhBY2HdqS-XC2Fd/) | Hàng vẽ minh họa |
| 07 | Son dưỡng vitamin E | `video-07b-son-duong-hook-ca-khia` | [link](https://vt.tiktok.com/ZS9ap2Q99SvcY-sGASn/) | Nhịp 1.2x (cách cũ), hàng vẽ minh họa |
| 08 | Viên uống FlexGo | `video-08-vien-uong-flexgo` | [link](https://vt.tiktok.com/ZS9ap2t6Dw3NK-474fh/) | **Khoan đăng**, xem mục 4 |
| 09 | Cần câu Guide Sát Thủ 3 | `video-09b-can-cau-hook-ca-khia` | [link](https://vt.tiktok.com/ZS9apjRyWMys1-HefQf/) | Nhịp 1.2x (cách cũ), hàng vẽ minh họa |
| 10 đến 12 | Kính bảo vệ camera iPhone | `video-12-kinh-camera-nghi-viec-1-phut` | [link](https://vt.tiktok.com/ZS9apfHyLWMvM-JCQFY/) | Ảnh thật, 57,8 giây |
| 13 | Cáp sạc nhanh bọc dù | `video-13b-cap-sac-dinh-gia-co-vat` | [link](https://vt.tiktok.com/ZS9apfpn8PqXf-g067a/) | Ảnh thật, 56,7 giây |
| 14 | Cờ vua nam châm mini | `video-14b-co-vua-vua-rot-to-hu-tieu` | [link](https://vt.tiktok.com/ZS9apPerLtaDd-u6A0l/) | Ảnh thật, 53,9 giây, có gói đăng bài mẫu |
| 15 | Cáp sạc, viết theo cách mới | chưa dựng | như số 13 | Chỉ có kịch bản và nghiên cứu trong `vi-du/` |

Ảnh chụp ngày 22/12 cho thấy ít nhất video máy hút bụi và video cần câu đã đăng. Các video khác chưa rõ, và chưa có số liệu đầy đủ của video nào.

---

## 3. Các quyết định đã chốt và lý do

Chi tiết từng luật nằm trong `SKILL.md`. Bảng này ghi điều gì đã chốt và vì sao, để không ai đổi ngược lại do không biết.

### Nội dung

| Đã chốt | Lý do |
|---|---|
| **Có ích là xương sống, mắc cười là gia vị.** Luật khác chỏi thì theo luật này | Chủ kênh yêu cầu ngày 22/12. Trong 4 video mẫu, 3 video dành hơn nửa đầu cho kiến thức xài được |
| Tìm hiểu trên mạng trước khi viết, ghi nguồn vào `nghien-cuu.md` | Thông tin shop không đủ hay, còn thông tin của kênh khác có chỗ sai |
| Giới thiệu hàng ở khoảng 40 đến 65% video | Ba video 12 đến 14 khoe hàng từ giây 18 đến 24, hơi sớm |
| Mỗi video một hook và một cốt truyện khác hẳn, tra `so-kich-ban.md` trước khi viết | Chủ kênh không muốn video nào giống video nào |
| Kịch bản chặt: bỏ mọi tình tiết không dính tới sản phẩm | Chủ kênh chê đoạn "gấu đời cũ 3.000 đồng, kèm cái nón" ở video 13 |
| Nhấn 2 đến 3 câu bật cười bằng dừng hình, zoom, phụ đề to | Chủ kênh thấy câu mắc cười bị lướt qua. Bản trước nhấn 4 đến 6 câu làm nhịp bị khựng |
| Video nào cũng có hướng dẫn dùng nhanh 3 bước | Chủ kênh yêu cầu |
| Né từ nhạy cảm (hở hang, chết chóc, bạo lực...), kể cả khi đùa | Chủ kênh yêu cầu. `loc_tu.py` tự chặn trước khi dựng |
| Không bịa tính năng, nói "shop ghi", nêu một hạn chế thật | Đây là quảng cáo có gắn giỏ hàng, nói sai dễ bị khiếu nại |

### Hình, tiếng, độ dài

| Đã chốt | Lý do |
|---|---|
| Hai gấu tự thiết kế **Bông** (trắng, nơ đỏ) và **Mít** (nâu, mũ len xanh), vẽ **kiểu D** | Chủ kênh chọn sau khi xem 7 kiểu. Hình chuẩn: `nhan-vat/kieu-D.png` |
| Giọng VieNeu-TTS: Bông là "Mỹ Duyên", Mít là "Đức Trí", má là "Kim Thanh" | Giọng miền Nam, miễn phí, chạy được trên CPU. Hai giọng chính đọc rõ chữ nhất khi thử |
| Tốc độ giữ **1x**, dài 50 đến 60 giây, không quá 1 phút | Từng thử 1.2x theo góp ý người xem, chủ kênh nghe xong bảo giữ 1x. Dài quá thì cắt câu, không tua |
| Ảnh sản phẩm thật có mặt xuyên suốt | Chủ kênh yêu cầu, thay cho hình vẽ minh họa ở các video đầu |
| Mặt nhân vật và chữ nằm trong x 40 đến 592, y 138 đến 975 | Video đăng lên bị ô tìm kiếm, cột nút và thẻ sản phẩm che. Số đo lấy từ hai ảnh chụp video đã đăng |
| Hiệu ứng âm thanh nhỏ hơn lời ít nhất 12 dB khi đang nói | Chủ kênh thấy hiệu ứng át lời thoại |
| Nền đậm chất Việt Nam, tự vẽ | Chủ kênh yêu cầu, và tự vẽ thì không vướng bản quyền |

### Quy trình

| Đã chốt | Lý do |
|---|---|
| **Ba skill tách riêng**, sửa cái nào chỉ đụng thư mục cái đó | Chủ kênh sợ sửa skill mới làm hỏng skill cũ |
| Có link sản phẩm: đưa **2 hook rồi dừng chờ chọn**, sau đó mới dựng, xong thì gửi kèm gói đăng bài | Video xong rồi mới đưa hook thì không còn tác dụng |
| Giao video luôn kèm chỗ mở file và link sản phẩm gốc | Chủ kênh muốn bấm mở được ngay |
| Chỉ đóng gói zip khi được nhờ. Không tự đăng bài, không tự thêm món vào giỏ | Chủ kênh giữ quyền quyết định các bước này |
| Săn hàng trên web TikTok Shop là cách mặc định | Dễ hơn điều khiển iPhone nhiều, và tra được hoa hồng |
| Việc nặng mà đơn giản dùng model nhỏ, viết kịch bản dùng model mạnh | Chủ kênh muốn tiết kiệm token |

---

## 4. Việc đang làm dở, bước tiếp theo

### Làm tiếp theo thứ tự này

1. **Chọn sản phẩm cho video kế tiếp.** Đã có 10 món tra được hoa hồng, đang chờ chủ kênh chọn. Đề nghị làm trước [máy ép tóc ZLIFE](https://shop.tiktok.com/vn/pdp/1734053588834550942): dễ diễn, hoa hồng khá. Bảng đầy đủ kèm link và ý tưởng: `du-lieu-rieng/san-loc/top-co-hoa-hong-2026-12-22.md`. Chưa món nào được thêm vào giỏ.
2. **Dựng video đầu tiên theo bản 1.6.** Đây là lần thử thật đầu tiên của cả cách viết "có ích" lẫn quy trình chọn hook trước. Nếu muốn thử nhanh hơn thì dựng kịch bản 15 (cáp sạc): lời đã có, còn thiếu `canh.py`.
3. **Xin số liệu các video đã đăng:** lượt xem, thời gian xem trung bình, tỷ lệ xem hết, lượt bấm giỏ. Ghi vào `so-hoc.md` và `so-dang-bai.md`. Hiện mới có lượt xem của hai video lúc vừa đăng, nên mọi luật vẫn là suy từ kênh khác và góp ý.
4. **Xử lý chuyện video gắn giỏ lên view chậm** (chủ kênh báo ngày 22/12). Chưa rõ nguyên nhân. Các mẹo đã đưa đều chưa kiểm chứng, cần số liệu ở bước 3.
5. **Quét sản phẩm lần hai.** Điểm "tốc độ tăng" chỉ có từ lần quét thứ hai. Chép `du-lieu-rieng/san-loc/lich-su.json` vào `cac-skill-khac/tiktok-san-loc-san-pham-viral/ket-qua/` trước khi chấm.

### Cần chủ kênh trả lời hoặc kiểm tra

- **FlexGo (video 08), khoan đăng:** tên của shop ghi lẫn lộn detox, canxi và dáng gọn. Cần xem nhãn thật và giấy xác nhận nội dung quảng cáo thực phẩm bảo vệ sức khỏe.
- **Cáp sạc (13):** hỏi shop về đầu Type-C và công suất 20W. Đầu Type-C trong video là hình minh họa.
- **Cờ vua (14):** chuyện quân cờ bám bàn khi xe lắc là theo lời shop, chưa ai thử.
- **Kính camera (12):** đối chiếu 3 bước dán với tờ hướng dẫn trong hộp.
- **Nghe lại giọng trước khi đăng.** AI chỉ kiểm tra bằng máy chép lời và ảnh tĩnh, không nghe được.
- **Repo đang công khai.** Muốn giữ riêng thì đổi trong [Settings](https://github.com/trongbuiou-debug/tiktok-ai-video-content/settings), mục Danger Zone.

### Dễ vấp

- Mỗi lần tạo giọng cho kết quả hơi khác, nên giữ lại thư mục `vo_raw/` và `vo/` của video đã ưng.
- Thư mục `video/` không lên git. Video và kịch bản mới chỉ nằm trên máy, nhớ tự sao lưu. Kịch bản đáng giữ thì chép vào `vi-du/`.
- Xong mỗi video thì ghi một dòng vào `so-kich-ban.md`, rồi commit.
- Skill lưu trong tài khoản Claude là bản rút gọn. Riêng skill săn lọc trong tài khoản là bản cũ, chưa có phần quét trên web. **Lấy bản trong repo làm chuẩn.**
- Khi đăng video gắn giỏ: bật "công khai nội dung thương mại" và ghi rõ là quảng cáo.

---

## 5. Công cụ, repo, link, tài khoản

### Tài khoản và nơi lưu

| Thứ | Ở đâu |
|---|---|
| GitHub | tài khoản `trongbuiou-debug`, repo [tiktok-ai-video-content](https://github.com/trongbuiou-debug/tiktok-ai-video-content), nhánh `main` |
| Project trên Claude | [TIKTOK-VIDEO](https://claude.ai/code/project/chan_01RB9MZhaxMZ84mnHAAeWddW), chứa toàn bộ video và lịch sử trò chuyện |
| TikTok của kênh | Đăng nhập sẵn trong Chrome của chủ kênh. Tên hiển thị của kênh ghi trong `du-lieu-rieng/DOC-TRUOC.md` |
| Giỏ hàng affiliate | [Trang trưng bày](https://shop.tiktok.com/streamer/showcase/product/list), cần đăng nhập |

Không có mật khẩu hay khóa API nào được lưu trong project. Các công cụ đang dùng đều chạy không cần khóa.

### Dữ liệu không nằm trong repo

| Thứ | Lấy ở đâu |
|---|---|
| `du-lieu-rieng.zip`: bảng săn hàng có hoa hồng, sổ lịch sử quét, ảnh sản phẩm, mã dựng của mọi video, lời thoại chép từ kênh mẫu, các kiểu nhân vật đã bỏ, giọng thử, kho mp3, ảnh góp ý | thư mục `ban-giao/` của project trên Claude |
| Video thành phẩm (khoảng 226 MB) | thư mục `videos/` của project |
| Video mẫu của kênh khác | thư mục `tiktok-tai-ve/` và các file `snaptik...` của project. Chỉ để học, không đăng lại |

### Máy của chủ kênh

- Mac, có Xcode (chưa rõ phiên bản), Chrome có tiện ích Claude.
- PC Xeon E3-1220 v3, RAM 16 GB, GT 730 2 GB: đủ để dựng video, không đủ chạy model AI viết kịch bản.
- iPhone 8, iOS 16.7.11.

### Công cụ và dịch vụ

| Tên | Dùng để |
|---|---|
| [VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS) | Giọng đọc miền Nam, tải model từ huggingface.co ở lần đầu |
| ffmpeg, cairosvg, Pillow | Vẽ hình và ghép video |
| faster-whisper (tùy chọn) | Máy nghe lại, chọn bản đọc rõ chữ |
| yt-dlp và tikwm.com | Tải video TikTok. tikwm là dịch vụ bên thứ ba, chỉ gửi link công khai |
| [mobile-mcp](https://github.com/mobile-next/mobile-mcp) | Để Claude Code trên Mac điều khiển iPhone. Chưa thử thật. Đúng tên gói là `@mobilenext/mobile-mcp` |
| [TikTok Shop Việt Nam](https://shop.tiktok.com/vn/c) | Đọc tên, giá, số sao, số đã bán theo ngành |

**Tra hoa hồng một món:** mở trang trưng bày, bấm "Add new products", dán link, bấm "Product URLs". Hoa hồng hiện ra trước khi thêm. Món không có tiếp thị liên kết thì TikTok báo ngay.

### Kênh mẫu đã học

| Kênh | Học được | Báo cáo |
|---|---|---|
| [@sangxinne](https://www.tiktok.com/@sangxinne) | Khung kịch bản, câu chữ | `phan-tich/phan-tich-4-video.md` |
| [@chamdacungtom](https://www.tiktok.com/@chamdacungtom) | Cốt truyện, chuyển cảnh, diễn xuất | cùng file trên |
| Video toner "đánh ghen" | Hook hiểu lầm, sản phẩm là nhân vật | `phan-tich/phan-tich-video-7-toner-danh-ghen.md` |
| @tetzlnzw1mg | Nội dung có ích, nhịp, lời nối nhau | `phan-tich/phan-tich-kenh-tetzlnzw1mg.md` |

---

## 6. Những ý đã thử nhưng bỏ, và vì sao

### Video

| Đã thử hoặc xem xét | Vì sao bỏ |
|---|---|
| Dùng nhân vật Bubu và Dudu | Có bản quyền, mà video là quảng cáo, dễ bị gỡ hoặc khiếu nại |
| Các kiểu gấu A, B, C, E, F, G và bộ vẽ đầu tiên | Chủ kênh chưa ưng, chọn kiểu D |
| Một người kể chuyện, không có nhân vật cố định | Thay bằng hai gấu nói chuyện với nhau |
| Giọng máy miễn phí ban đầu | Cứng và đều, không phải giọng miền Nam |
| Công cụ tạo video AI (Veo, Kling, Sora...) | Chưa nối công cụ nào. Vẽ bằng code miễn phí và giữ được nhân vật y nhau |
| Tua nhanh 1.2x | Chủ kênh bảo giữ 1x |
| Video 70 đến 80 giây | Chủ kênh muốn tối đa 1 phút |
| Trò "camera cởi đồ" (video 10) | Từ nhạy cảm, đổi thành "đội nón bảo hiểm" |
| Hook lúc nào cũng cà khịa thẳng mặt | Dễ lặp. Giờ có 10 kiểu, ưu tiên câu hỏi có ích |
| Câu cụt như khẩu hiệu, đổi cảnh mỗi 2 giây | Rời rạc, rối mắt so với kênh mẫu |
| Âm thanh từ myinstants.com | Không ghi giấy phép từng tiếng. Đã tự tạo tiếng tương đương |
| Hình nền từ magnific.com | Trang chặn công cụ tự động, và cần giấy phép. Đã tự vẽ |
| Vẽ minh họa thay ảnh sản phẩm | Không giống hàng thật. Nay tải được ảnh từ link |
| Chạy model AI trên PC | Card 2 GB và RAM 16 GB quá yếu cho model viết code tốt |

### Đăng bài và săn hàng

| Đã thử hoặc xem xét | Vì sao bỏ |
|---|---|
| Gộp phần đăng bài vào skill tạo video | Sợ ảnh hưởng skill đang chạy tốt |
| Đưa 2 hook sau khi video đã xong | Hook đã nằm trong video, đưa lúc đó không còn ích |
| Điều khiển iPhone 8 để quét sàn sản phẩm | Chủ kênh thấy làm trên app không được. Cài khó, Apple ID miễn phí phải ký lại mỗi 7 ngày, TikTok có thể khóa tài khoản. Bộ cài vẫn giữ làm dự phòng |
| Appium làm cách chính | mobile-mcp dễ cài hơn, Appium còn là dự phòng |
| Jailbreak, chuột giả lập ESP32 | Rủi ro bảo mật. Dự án ESP32 đã xem cần iOS 18 |
| Sàn sản phẩm trong TikTok Studio web | Chỉ hiện mã QR để mở app |
| Kalodata, FastMoss | Khoảng 46 đến 50 USD mỗi tháng, chưa chắc có dữ liệu Việt Nam |
| Nhóm đồ chơi giá rẻ | Hoa hồng mỗi đơn quá thấp, nhiều món dính nhân vật có bản quyền. Bàn phím mini móc khóa không có tiếp thị liên kết |

Dù quét bằng web hay iPhone, để máy tự đọc TikTok vẫn có thể vướng điều khoản cấm công cụ tự động. Chỉ đọc vài trang mỗi ngày, và dừng khi TikTok hỏi xác minh.
