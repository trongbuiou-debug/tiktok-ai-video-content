# Gói skill tạo video TikTok: Bông và Mít

**Phiên bản: 1.7** (đẩy lên ngày 27/12/2026)

Gói này là bản sao độc lập, giúp một AI khác (Antigravity, Cursor, Codex...) làm được video cùng phong cách. Xóa lúc nào cũng được, không ảnh hưởng đến Claude hay project gốc.

## Ba skill trong repo

Mỗi skill nằm riêng, sửa cái này không đụng cái kia. Mới vào thì đọc [BAN-GIAO.md](BAN-GIAO.md) trước.

| Skill | Nằm ở | Việc |
|---|---|---|
| `tiktok-hoat-hinh-review-san-pham` | gốc repo (`SKILL.md`, `scripts/`, `vi-du/`) | Viết kịch bản và dựng video |
| `tiktok-toi-uu-dang-bai` | [cac-skill-khac/tiktok-toi-uu-dang-bai](cac-skill-khac/tiktok-toi-uu-dang-bai/SKILL.md) | Chọn hook trước khi dựng, soạn caption, hashtag, giờ đăng |
| `tiktok-san-loc-san-pham-viral` | [cac-skill-khac/tiktok-san-loc-san-pham-viral](cac-skill-khac/tiktok-san-loc-san-pham-viral/SKILL.md) | Tìm và chấm điểm 10 sản phẩm mỗi ngày |

## Bộ dựng Nợ và Đời (đang dùng)

| Thư mục | Có gì |
|---|---|
| `characters/nhan-vat-moi/` | Hồ sơ nhân vật, giọng, bối cảnh Sài Gòn |
| `characters/nhan-vat-moi/bo-dung/` | Bộ dựng video, kho tiếng động. Đọc `HUONG-DAN-DUNG.md` |
| `videos/src/` | Kịch bản và mã cảnh từng video, để tham khảo cách vẽ |
| `analysis/` | Bài học từ các video mẫu |

Cài thêm: `pip install skia-python numpy pillow edge-tts` và ffmpeg. Linux cần `apt-get install libegl1 libgl1`.

**Sau khi clone, chạy một lần:** `python3 doi-duong-dan.py`. Lệnh này đổi các đường dẫn trong mã cho đúng máy của bạn.

Thu giọng mới cần mạng tới `speech.platform.bing.com`. Giọng cũ nằm sẵn trong `videos/src/*/vo/`.

**Bản quyền:** ảnh trong `videos/src/*/anh/` là của shop bán hàng, không thuộc về repo này.

**Không có trong repo:** video thành phẩm, bảng hoa hồng, lời thoại chép từ kênh khác, lớp hình nháp `ma-nguon/` (đã thay bằng `ma-nguon-khop/`).

## Trong gói có gì (skill tạo video, bản gấu cũ)

| Thư mục, file | Dùng để làm gì |
|---|---|
| `SKILL.md` | Hướng dẫn chính cho AI: công thức kịch bản, nhân vật, cách dựng |
| `scripts/tai-video-tiktok.py` | Tải video từ link TikTok |
| `scripts/tai-anh-san-pham.py` | Tải tên và ảnh thật của sản phẩm từ link TikTok Shop |
| `scripts/loc_tu.py` | Lọc từ nhạy cảm trong lời thoại và chữ trên hình, tự chạy trước khi dựng |
| `scripts/nen_viet.py` | 12 nền Việt Nam có chuyển động, tự vẽ |
| `scripts/lam-video.py` | Tạo giọng đọc, vẽ hình, ghép âm thanh thành video |
| `scripts/` (các file còn lại) | Phần vẽ gấu, giọng đọc, nhạc, hiệu ứng mà `lam-video.py` gọi tới |
| `nghien-cuu-san-pham.md` | Cách tìm hiểu trên mạng trước khi viết kịch bản, chọn nguồn đáng tin |
| `so-hoc.md` | Sổ học hằng ngày: học từ video nào, đổi gì, kết quả ra sao |
| `scripts/phan-tich-video.py` | Đo nhịp video mẫu hoặc video của mình, xuất bảng ảnh để xem |
| `scripts/soat_kich_ban.py` | Soát kịch bản: phần có ích, chữ sách vở, độ dài |
| `scripts/giai_thich.py` | Hình giải thích: thẻ đố, kính lúp, bảng hợp hay không hợp, cột so sánh |
| `so-kich-ban.md` | Sổ các kịch bản đã làm, để video sau không lặp hook và trò đùa |
| `AGENTS.md` | Lời dặn ngắn cho AI agent khi mở thư mục này |
| `hook-va-am-thanh.md` | Ngân hàng câu hook cà khịa, âm thanh đang trend, nguồn và bản quyền |
| `scripts/am_thanh.py` | Kho hiệu ứng âm thanh tự tạo. Chạy không kèm gì để xem danh sách, kèm tên thư mục để xuất mp3 |
| `am-thanh/giong/` | Câu chêm hài bằng giọng máy |
| `vi-du/` | 10 kịch bản và 10 bộ cảnh. Bộ 12, 13, 14 đúng chuẩn mới nhất (dưới 1 phút, có hướng dẫn dùng nhanh, khung cận, ảnh thật). Chỉ chép cách vẽ và cách gọi hàm, không chép cốt truyện. Kịch bản 15 (chỉ có lời) là mẫu lời thoại chuẩn mới nhất. Bộ 11 dài 80 giây nên phải thêm `--toi-da 90` khi dựng. Các bộ cũ hơn viết trước bộ lọc từ nhạy cảm, có thể phải đổi vài câu |
| `nhan-vat/kieu-D.png` | Hình chuẩn của nhân vật kiểu D |
| `phan-tich/` | Báo cáo phong cách kênh mẫu |
| `giong-mau/` | Giọng mẫu: Mỹ Duyên (Bông), Đức Trí (Mít) |
| `fonts/` | Font Baloo 2 và Nunito (giấy phép OFL) |

## Cài đặt (làm một lần)

Cần Python 3.10 trở lên, ffmpeg và thư viện cairo.

**Mac** (đã có [Homebrew](https://brew.sh)):
```
brew install python ffmpeg cairo
```
**Windows:** cài Python từ python.org và ffmpeg (`winget install Gyan.FFmpeg`). Thư viện cairo đi kèm bản GTK3 runtime cho Windows.
**Ubuntu:** `sudo apt install python3-venv ffmpeg libcairo2`

Sau đó mở terminal trong thư mục gói này:
```
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
Mỗi lần mở terminal mới, chạy lại dòng `activate`.

Nên cài thêm `pip install faster-whisper`: máy tự nghe lại và chọn bản đọc rõ chữ nhất. Không cài vẫn chạy được.

Nếu Mac báo "no library called cairo": chạy `export DYLD_FALLBACK_LIBRARY_PATH="$(brew --prefix)/lib"` rồi thử lại.

## Mạng cần mở

Máy cá nhân thường không phải làm gì. Nếu AI chạy trong môi trường chặn mạng, cho phép:
- `huggingface.co` và `*.hf.co`: tải model giọng đọc VieNeu ở lần chạy đầu.
- `www.tiktok.com`, `*.tiktok.com`, `*.tiktokcdn-us.com`: đọc thông tin và tải video.
- `p16-oec-sg.ibyteimg.com`: tải ảnh thật của sản phẩm TikTok Shop.
- `www.tikwm.com`: tải các video gắn sản phẩm mà TikTok không cho tải thẳng. Đây là dịch vụ bên thứ ba, chỉ nhận link công khai của video.

## Chạy thử

```
mkdir -p video/thu
cp vi-du/kich-ban-12-camera-nghi-viec.json video/thu/script.json
cp vi-du/canh-12-camera-nghi-viec.py video/thu/canh.py
python scripts/tai-anh-san-pham.py "https://vt.tiktok.com/ZS9apfHyLWMvM-JCQFY/" -o video/thu
python scripts/lam-video.py video/thu
```
Kết quả là `video/thu/video.mp4`, dài gần 1 phút. Tạo giọng và dựng hình mất vài phút tùy máy.

Tải video TikTok:
```
python scripts/tai-video-tiktok.py "LINK"
python scripts/tai-video-tiktok.py -n 5 https://www.tiktok.com/@ten-kenh
```

## Dùng với AI khác

Lấy bộ này về máy:
```
git clone https://github.com/trongbuiou-debug/tiktok-ai-video-content.git tiktok-hoat-hinh-review-san-pham
```
Khi có bản mới: vào thư mục đó, chạy `git pull`.

**Claude Code:** clone vào đâu cũng được, rồi chạy `./cai-skill.sh`. Lệnh này nối cả 3 skill vào `~/.claude/skills/`, về sau chỉ cần `git pull`. Đã clone thẳng vào `~/.claude/skills/tiktok-hoat-hinh-review-san-pham` từ trước thì `git pull` rồi chạy lệnh đó để có thêm 2 skill mới.

**Antigravity:** chép cả thư mục `tiktok-hoat-hinh-review-san-pham` vào `.agents/skills/` trong thư mục dự án. Muốn dùng ở mọi dự án thì chép vào `~/.gemini/config/skills/`. Antigravity tự đọc `SKILL.md` khi bạn nhờ làm video.

**AI khác có quyền đọc file và chạy lệnh:** mở thư mục này rồi dán câu sau:

> Đọc AGENTS.md, SKILL.md và so-kich-ban.md, rồi làm video cho sản phẩm này: [link sản phẩm]. Kịch bản phải khác hẳn các video trong sổ.

**AI chỉ chat, không chạy được lệnh:** gửi kèm `SKILL.md` và `phan-tich/phan-tich-4-video.md`. AI đó viết được kịch bản, còn dựng video thì cần máy chạy lệnh.

## Lưu ý

- Ví dụ 10 đến 14 cần ảnh thật: chạy `tai-anh-san-pham.py` với link trong `vi-du/kich-ban-10-den-14-nguon.txt` trước khi dựng. Các ví dụ cũ dùng hình vẽ minh họa. Thông số phải lấy từ nhãn thật, không để AI tự nghĩ ra.
- Video tải từ kênh khác chỉ để học cách làm, không đăng lại.
- Mỗi lần tạo giọng cho kết quả hơi khác nhau, nên nghe lại trước khi đăng.

## Lịch sử phiên bản

- **1.7** (27/12/2026): Nhân vật Nợ và Đời thay Bông và Mít (luật, giọng, bộ dựng 1080x1920, kho 59 tiếng thật CC0, mã cảnh các video mới). Món hàng ra ở giây 3 đến 6. Thêm khung "Để vậy thì sao", "Bạn thuộc loại nào".
- **1.6** (23/12/2026): Có ích là xương sống: tìm hiểu trên mạng trước khi viết (`nghien-cuu-san-pham.md`), 4 khung kịch bản, 7 nhịp, bớt cắt cảnh, lời thoại nối nhau như người nói với người. Thêm sổ học hằng ngày, máy soát kịch bản, máy đo nhịp video, hình giải thích, kịch bản mẫu 15. Kèm thêm 2 skill riêng: tối ưu đăng bài và săn lọc sản phẩm.
- **1.5** (22/12/2026): Luật kịch bản chặt (bỏ tình tiết thừa, lặp, không dính sản phẩm) và cách nhấn câu bật cười bằng CHOT: dừng, zoom, phụ đề to, nhạc im. Viết lại ví dụ 13 và 14 theo luật này.
- **1.4** (22/12/2026): Thêm 3 nền: trường quay đồ cổ, trong xe đò, quán hủ tiếu. Thêm ví dụ 13 (cáp sạc, định giá cổ vật) và 14 (cờ vua nam châm, tin nóng vua rớt vô tô hủ tiếu).
- **1.3** (22/12/2026): Tốc độ 1x, tối đa 1 phút, mỗi video một hook và kịch bản khác hẳn, có hướng dẫn dùng nhanh 3 bước, ảnh sản phẩm thật xuyên suốt, 9 nền Việt Nam, khung hình né giao diện TikTok, bộ lọc từ nhạy cảm, hiệu ứng nhỏ hơn lời thoại, ví dụ 10, 11, 12.
- **1.2** (22/12/2026): Theo góp ý người xem: hook cà khịa 3 giây đầu, lời cãi nhau thay cho giảng bài, nhịp 1.2x, kho hơn 50 hiệu ứng âm thanh tự tạo và 10 câu chêm, hiệu ứng meme, ngân hàng câu hook kèm nguồn, ví dụ 07 và 09.
- **1.1** (22/12/2026): Học thêm kênh chamdacungtom: cốt truyện 5 dòng, 7 kiểu chuyển cảnh, 12 biểu cảm, máy quay, nhân vật mini, nhân vật má, nhạc theo cảm xúc, dựng hình nhanh hơn nhờ chạy song song, ví dụ 06.
- **1.0** (22/12/2026): Bản đầu tiên: skill, tải link TikTok, giọng đọc, dựng video, 2 ví dụ.
