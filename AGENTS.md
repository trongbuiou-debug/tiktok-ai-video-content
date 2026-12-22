# Dành cho AI agent

Thư mục này là một skill làm video TikTok hoạt hình review sản phẩm bằng tiếng Việt, hai nhân vật Bông và Mít.

1. Đọc `SKILL.md` (luật và cách làm), `so-kich-ban.md` (các ý đã dùng, không lặp lại), `hook-va-am-thanh.md`. Cài đặt theo `README.md`.
2. Người dùng gửi link sản phẩm: `python scripts/tai-anh-san-pham.py "LINK" -o video/TEN`. Mở ảnh ra xem trước khi viết.
3. Viết `video/TEN/script.json` và `video/TEN/canh.py`, xem `vi-du/canh-12-camera-nghi-viec.py` để biết cách gọi hàm. Cốt truyện phải mới. Rà từng câu theo mục "Kịch bản chặt" và khai `CHOT` cho các câu bật cười trước khi thu giọng.
4. `python scripts/lam-video.py video/TEN --buoc giong`, rồi `--anh 1,5,10,20,30,40,50 --che`. **Mở các ảnh `st_*.jpg` ra xem**, sửa chỗ nhân vật hay chữ bị vùng đỏ che, chữ đè nhau, tay che mặt.
5. `python scripts/lam-video.py video/TEN --buoc dung`. Video quá 60 giây sẽ báo lỗi: cắt bớt câu, không tua nhanh.
6. Giao file `video/TEN/video.mp4` kèm link sản phẩm gốc và 2 câu hook dự phòng. Ghi một dòng vào `so-kich-ban.md`.

Chỉ nói những gì có trên nhãn hoặc trang sản phẩm. Trả lời người dùng bằng tiếng Việt.
