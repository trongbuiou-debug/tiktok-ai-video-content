# Hồ sơ hai nhân vật chính (người dùng chốt 24/12/2026, thay gấu Bông và Mít)
| | Nợ | Đời |
|---|---|---|
| Là ai | bé gái, áo hồng in vịt, dép mèo và dép thỏ | cậu trai, hoodie xanh ngọc in củ khoai, dép tông |
| Mã trong code | `"G"` | `"T"` |
| Giọng | Hoài My kiểu 2 (nhanh, cao hơn) | Nam Minh kiểu 3 (trẻ hơn) |

Gọi chung: "Nợ Đời". Tính cách dưới đây là đề xuất, người dùng chưa duyệt riêng:
- Nợ: thấy gì cũng đòi mua, lanh chanh, la làng.
- Đời: tỉnh rụi, cà khịa, than hết tiền, cuối cùng lén xài ké.

- Hình và động tác: `ma-nguon-khop/` (đọc HUONG-DAN.md).
- Giọng: `giong/giong_edge.py`, ghi chú cảm xúc trong [ ] chỉ để chỉnh giọng, không bao giờ được đọc hay hiện trên phụ đề (dùng `loi_sach`).
- Bộ dựng video cho Nợ và Đời: `bo-dung/no_doi.py`, mẫu đầy đủ ở `videos/src/video-16-goi-cong-thai-hoc/` (giọng thu bằng `thu.py`). Chưa cập nhật skill và GitHub, hai nơi đó vẫn ghi Bông và Mít.

## Quy tắc Sài Gòn (người dùng yêu cầu 24/12/2026, áp dụng cho mọi video)
Nợ và Đời sống ở TP.HCM. Quang cảnh, đồ vật và thói quen phải đậm chất Sài Gòn. Danh sách cụ thể dưới đây là đề xuất của Claude.

**Mỗi video cần có:** một bối cảnh Sài Gòn rõ ràng, ít nhất một thói quen Sài Gòn gắn với tình huống bán hàng, lời thoại miền Nam. Không dùng tuyết, lá vàng, lò sưởi, phố Tây, áo ấm mùa đông.

**Bối cảnh** (mã trong ngoặc)
- Vẽ mới, `boi-canh-sai-gon/nen_sai_gon.py`, hàm `nen_sg`: trước chợ Bến Thành (`benthanh`), cơm tấm vỉa hè (`comtam`), bờ sông buổi tối (`bensong`). Ba nền này đang là hình tĩnh.
- Có sẵn trong bộ dựng, `nen_viet.py`, hàm `nen`: hẻm (`hem`), chợ (`cho`), cà phê cóc (`caphe`), phòng trọ (`phong`), nhà (`nha`), xe hủ tiếu đêm (`hutieu`), văn phòng (`vanphong`).
- Mưa rào phủ lên nền nào cũng được: `mua(ảnh, giây)`.
- Nền `dalat` chỉ dùng khi kịch bản là đi chơi xa.

**Thói quen, theo loại sản phẩm**
- Đồ bếp, đồ ăn: sáng ăn cơm tấm, khuya ăn hủ tiếu gõ, trà đá miễn phí, cuối tháng ăn mì gói.
- Đồ mặc, chống nắng: chạy xe máy trùm kín giữa trưa nắng, quên áo mưa, mưa ập xuống năm phút rồi tạnh.
- Đồ nhà, đồ điện: phòng trọ nóng hầm hập, quạt quay cả ngày, sợ tiền điện, chủ trọ nhắc tiền nhà.
- Đồ công nghệ, phụ kiện: ngồi cà phê cóc lướt điện thoại, shipper gọi í ới đầu hẻm, kẹt xe.
- Đồ chơi, quà, làm đẹp: tối ra bờ sông hóng mát ăn bánh tráng trộn, đi chợ trả giá, hụi cuối tháng.

**Lời ăn tiếng nói**
- Nên dùng: hông, nha, nghen, hen, dữ thần, quá trời quá đất, mắc quá, rẻ rề, lẹ lên, xài, hết trơn, trời đất ơi, má ơi, thiệt hả, kỳ cục.
- Không dùng: không ạ, nhé, đắt thế, vãi, thế à, cơ mà, đấy.
- Gọi: "ly" chứ không "cốc", "chén" chứ không "bát", "muỗng" chứ không "thìa", "nón" chứ không "mũ", "heo" chứ không "lợn", "mền" chứ không "chăn".

**Bộ dựng mới 1080x1920** (24/12/2026): `bo-dung/xuong_phim.py`, cách dùng và luật đặt khung, zoom, chuyển cảnh ở `bo-dung/HUONG-DAN-DUNG.md`. Video sau dùng bộ này, `no_doi.py` là bộ cũ.
