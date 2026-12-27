# Mã nguồn hai nhân vật có khớp
Cài: `pip install skia-python numpy pillow` và ffmpeg. Trên Linux cần thêm `apt-get install libegl1 libgl1`.

- `khop.py`: bộ xương và cách vẽ. `ve(can, "G" hoặc "T", tu_the(...), x, y, co)`. Mọi thông số khớp nằm trong `MAC_DINH`.
- `dong_tac.py`: kho động tác (dung, thu_khop, chao, di, nhay, nhun, cam, giat, cuoi, goc) và `dung_phim` để ghép.
- `net_ve.py`: nét mắt, mày, miệng, bàn tay. `lop/`: các khúc hình tách từ ảnh gốc.
- `demo.py ra.mp4`: dựng lại video mẫu (chưa có tiếng). `tieng.py ra.wav`: tiếng, cần thư mục am-thanh/mp3 của dự án.
- `kiem.py`: đo độ nhảy từng khớp giữa hai khung và độ trượt chân.
- `dung-lai/`: hai tập lệnh tạo ra `lop/` và `net_ve.py`, chỉ cần khi muốn cắt lại hình.

Nói: đưa `noi` 0..1 theo âm lượng giọng. Cầm sản phẩm: truyền `cam=ham(can, x, y)` cho `ve`.
