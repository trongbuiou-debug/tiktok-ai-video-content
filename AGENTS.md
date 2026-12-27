# Dành cho AI agent

Gốc repo là skill làm video TikTok hoạt hình review sản phẩm bằng tiếng Việt, hai nhân vật Nợ và Đời (`characters/nhan-vat-moi/`). Phần nói về Bông và Mít bên dưới là bộ cũ. Hai skill khác nằm riêng trong `cac-skill-khac/`: tối ưu đăng bài và săn lọc sản phẩm. Sửa skill nào chỉ đụng thư mục của skill đó.

Làm tiếp project này: đọc `BAN-GIAO.md` trước (đã xong gì, đã chốt gì, bước tiếp theo).

Người dùng gửi link sản phẩm thì đưa 2 hook và chờ chọn trước khi dựng, theo `cac-skill-khac/tiktok-toi-uu-dang-bai/SKILL.md`. Sau đó:

1. Đọc `SKILL.md` (luật và cách làm), `so-kich-ban.md` (các ý đã dùng, không lặp lại), `hook-va-am-thanh.md`. Cài đặt theo `README.md`.
2. Người dùng gửi link sản phẩm: `python scripts/tai-anh-san-pham.py "LINK" -o video/TEN`. Mở ảnh ra xem trước khi viết.
3. Tìm hiểu trên mạng theo `nghien-cuu-san-pham.md`, ghi `video/TEN/nghien-cuu.md`. Rồi theo mục "Viết kịch bản có ích" trong SKILL.md: viết `video/TEN/script.json` và `video/TEN/canh.py`, xem `vi-du/canh-12-camera-nghi-viec.py` để biết cách gọi hàm. Cốt truyện phải mới. Rà từng câu theo mục "Kịch bản chặt" và khai `CHOT` cho 2 đến 3 câu bật cười, chạy `python scripts/soat_kich_ban.py video/TEN` trước khi thu giọng. Mẫu lời thoại: `vi-du/kich-ban-15-cap-sac-co-ich.json`.
4. `python scripts/lam-video.py video/TEN --buoc giong`, rồi `--anh 1,5,10,20,30,40,50 --che`. **Mở các ảnh `st_*.jpg` ra xem**, sửa chỗ nhân vật hay chữ bị vùng đỏ che, chữ đè nhau, tay che mặt.
5. `python scripts/lam-video.py video/TEN --buoc dung`. Video quá 60 giây sẽ báo lỗi: cắt bớt câu, không tua nhanh.
6. Giao file `video/TEN/video.mp4` kèm link sản phẩm gốc và 2 câu hook dự phòng. Ghi một dòng vào `so-kich-ban.md`.

Về món hàng chỉ nói những gì có trên nhãn hoặc trang sản phẩm. Kiến thức bên ngoài phải có nguồn trong `nghien-cuu.md`. Trả lời người dùng bằng tiếng Việt.
