---
name: tiktok-toi-uu-dang-bai
description: Chọn hook trước khi dựng và soạn gói đăng bài TikTok (caption, hashtag, giờ đăng, mẹo giỏ hàng). Dùng cùng skill tạo video khi người dùng gửi link sản phẩm, và khi nhờ viết caption, hashtag hay tối ưu đăng bài.
---

# Tối ưu đăng bài TikTok

Skill này lo hai đầu: chọn hook **trước** khi dựng, và gói đăng bài **sau** khi video xong. Phần dựng ở giữa do skill tạo video `tiktok-hoat-hinh-review-san-pham` làm.

## Quy trình khi người dùng gửi link sản phẩm
1. **Phân tích sản phẩm, một lần dùng chung.** Lấy tên, ảnh, thông tin theo cách của skill tạo video. Từ đó ghi thêm: ai mua, họ khó chịu chuyện gì, họ gõ chữ gì để tìm.
2. **Đưa 2 hook rồi DỪNG chờ người dùng chọn.** Chưa viết kịch bản, chưa thu giọng, chưa dựng. Kèm 2 đến 3 dòng tóm tắt sản phẩm và nói nghiêng về hook nào, vì sao. Người dùng được đổi, trộn, hoặc xin 2 câu khác.
3. **Chọn xong thì lên kịch bản và dựng trọn video** bằng skill tạo video, theo mọi luật của skill đó. Hook đã chọn giữ nguyên câu. Phải đổi vì từ nhạy cảm hay giọng đọc không rõ thì báo.
4. **Video xong thì đưa luôn gói đăng bài** cùng video: caption, hashtag, giờ đăng, mẹo giữ chân, mẹo giỏ hàng. Không đưa hook nữa.

- Người dùng nói "làm luôn, khỏi hỏi" thì tự chọn hook và ghi rõ đã chọn câu nào.
- Người dùng chỉ đưa video đã xong: bỏ qua bước 1 đến 3, chỉ soạn gói đăng bài. Chỉ đưa hook khi được hỏi.
- Gửi nhiều link thì đưa hook của tất cả trong một tin, để chọn một lượt.

## Ranh giới
- Skill này đứng riêng. Không sửa file của skill tạo video (`SKILL.md`, `scripts/`, `vi-du/` ở gốc repo) và không sửa video đã giao. Chỉ được đọc.
- Việc dựng hoặc sửa video làm theo skill tạo video. File của từng video mới do skill đó tạo ra như bình thường.
- Không tự đăng bài. Không đẩy GitHub, không đóng gói khi chưa được nhờ.

## Lấy dữ kiện cho gói đăng bài
1. Đọc kịch bản (`script.json`) hoặc lời thoại. Chỉ có file video thì trích khung hình và chép lời. Không đoán nội dung từ tên file.
2. Ghi ra: tên sản phẩm, vấn đề, câu mắc cười nhất, cú lật, câu kêu gọi, thông tin shop ghi, hạn chế và lưu ý an toàn.
3. Chỉ dùng thông tin có trong video, trên nhãn hoặc trang sản phẩm. Không có giá thì không viết giá, không có khuyến mãi thì không viết khuyến mãi.
4. Đọc `so-dang-bai.md` nằm cạnh file này nếu có, để không lặp caption và biết hook nào từng thắng.
5. Thiếu thứ gì mà vẫn viết được thì viết, rồi ghi rõ chỗ cần kiểm tra. Chỉ hỏi khi không biết sản phẩm là gì.

## Cách làm từng phần

### Caption
- Đưa 1 caption chính và 1 caption dự phòng khác hướng. Giọng miền Nam, vui, hợp trò đùa của video.
- Khoảng 80 đến 150 ký tự chưa tính hashtag. Ý chính nằm ở dòng đầu, vì phần sau có thể bị thu gọn.
- Có 1 đến 2 cụm từ người mua sẽ gõ khi tìm món này ("cờ vua nam châm mini"), viết thành câu tự nhiên. Cụm đó phải đúng với nội dung video.
- Caption thêm một ý mới hoặc một câu hỏi dễ trả lời. Không chép lại lời thoại, không làm lộ cú lật cuối.
- Không xin tương tác kiểu "thả tim để được may mắn".

### Hashtag: 3 đến 5 cái
TikTok được ghi nhận là giới hạn 5 hashtag mỗi bài [1]. Chia như sau:
- 1 đến 2 thẻ đúng tên sản phẩm (`#covuanamcham`).
- 1 đến 2 thẻ nhóm người xem hoặc tình huống (`#covua`, `#dodulich`).
- 1 thẻ dạng nội dung (`#reviewsanpham`, `#hoathinh`).
- Thẻ rộng như `#xuhuong`, `#fyp`: tối đa 1, bỏ cũng được. Không có bằng chứng là chúng tự kéo lượt xem.
- Thẻ viết liền, không dấu, không gạch nối. Không gắn thẻ thương hiệu hay trend không dính tới video.
- Tra web để tìm thẻ mới khi thẻ đã ghi trong sổ cũ hơn 1 tháng. Bài tổng hợp trên blog thường không có số liệu, nên chỉ gọi là "gợi ý". Không đọc được lượt xem của thẻ thì nói vậy và nhờ người dùng gõ thử trong ô tìm kiếm TikTok.

### Hai hook để chọn (trước khi dựng)
- Tra `so-kich-ban.md` của skill tạo video (ở gốc repo), không lặp kiểu hook của 5 video gần nhất. Nghĩ 5 câu, chỉ đưa 2 câu hay nhất.
- Hai câu phải khác **kiểu**, không chỉ đổi vài chữ. Ví dụ một câu là tin nóng, một câu là hỏi ngược.
- Mỗi hook ghi đủ: câu nói, chữ trên màn hình (dưới 10 chữ), hình ở khung 0, vì sao người ta dừng lại xem.
- Hook hứa gì thì video phải có đó.
- Câu không được chọn thì ghi vào sổ để dành.
- **Thử A/B chỉ khi người dùng nhờ:** dựng thêm bản khác 3 đến 5 giây đầu, giữ caption, hashtag, khung giờ giống nhau, đăng cách nhau vài ngày. So sau 48 giờ: tỷ lệ còn xem ở giây thứ 3, thời gian xem trung bình, tỷ lệ xem hết, lượt bấm giỏ hàng. Hai video chưa đủ để kết luận.

### Giờ đăng
Ưu tiên theo thứ tự:
1. **Số liệu của chính kênh:** mục Người theo dõi trong phần phân tích của TikTok cho biết lúc nào họ hoạt động nhiều nhất [2]. Đăng trước giờ cao điểm khoảng 30 đến 60 phút (kinh nghiệm, chưa kiểm chứng).
2. **Chưa có số liệu:** thử 2 khung, 11h30 đến 13h và 19h đến 21h giờ Việt Nam, chọn theo người mua (món cho dân văn phòng thì trưa, đồ gia đình thì tối).
- Đây là điểm khởi đầu để thử, không phải "giờ vàng" đã chứng minh. Các nghiên cứu lớn cho kết quả lệch nhau, bản tổng hợp đã xem không có số riêng cho Việt Nam [3].
- Đưa 1 khung chính, 1 khung phụ, nói lý do trong một câu. Gần ngày sale thì tra lịch campaign mới.

### Mẹo giữ chân người xem
Đưa 3 mẹo **riêng cho video này**, mỗi mẹo chỉ đúng giây và đúng việc cần làm. Xem các điểm sau:
- TikTok xếp việc xem hết video là tín hiệu mạnh [9], nên ưu tiên chỗ người xem dễ bỏ đi.
- Khung 0 đã có chuyện chưa, có đoạn chào hỏi nào không.
- Giây nào không có gì mới trên hình quá 2 giây.
- Câu hỏi mở ở đầu có được giữ tới gần cuối không.
- Tắt tiếng có hiểu không. Chữ có bị nút và thẻ sản phẩm che không.
- Câu cuối nối được về khung đầu để xem lại không.
- Bình luận ghim: một câu hỏi vui, dễ trả lời.

### Mẹo cho video gắn giỏ hàng
- Gắn **đúng** sản phẩm trong video, đúng mẫu, đúng màu. Tên hiện trên giỏ hàng ngắn, đúng tên hàng.
- Lời kêu gọi chỉ một việc, gắn với trò đùa của video.
- Bình luận ghim trả lời thắc mắc hay gặp nhất (kích thước, dùng cho máy nào) bằng thông tin shop ghi.
- Kiểm tra shop: đánh giá, tỷ lệ hoàn, còn hàng.
- Nhạc chọn trong thư viện nhạc thương mại của TikTok.
- Kênh hoạt hình: cho thấy ảnh thật của sản phẩm. Nếu quay được vài giây món hàng thật thì nên thêm.
- Không viết "tui xài rồi", "xài cả tháng" nếu người dùng chưa dùng thật.

## Việc phải bật và phải tránh khi đăng
- **Công khai nội dung thương mại:** bật khi video giới thiệu sản phẩm. TikTok nói bật không làm đổi cách đề xuất, còn không công khai thì video có thể mất quyền lên Dành cho bạn [4].
- **Nói rõ là quảng cáo:** từ 01/01/2026, theo LuatVietnam, người có ảnh hưởng phải thông báo ngay trước và trong khi quảng cáo [5]. Đề xuất chữ nhỏ "Quảng cáo, có gắn link sản phẩm" trong video hoặc caption. Đây không phải tư vấn pháp lý.
- **Nhãn nội dung AI:** TikTok bắt buộc với nội dung AI trông như thật [6]. Trang chính sách TikTok Shop hướng dẫn bật nhãn cho nội dung AI [7]. Video hoạt hình có giọng máy chưa thấy quy định nói rõ, nên khuyên bật cho chắc. TikTok nói nhãn này không ảnh hưởng phân phối nếu video đúng quy tắc [6].
- **Nội dung kém tương tác hoặc gây hiểu lầm:** từ 5 video gắn sản phẩm bị xếp loại này trong 7 ngày thì 7 ngày sau chỉ được đăng tối đa 7 video có link [8]. Đừng đăng dồn khi vừa bị nhắc.
- **Thực phẩm bảo vệ sức khỏe, sữa trẻ nhỏ:** kiểm tra giấy xác nhận nội dung quảng cáo trước khi đăng. Mỹ phẩm, giảm cân: không dùng ảnh trước và sau, không hứa kết quả.

## Từ cấm và lời hứa
Soát caption, hook, chữ bìa, bình luận ghim, hashtag:
- Khẳng định quá mức: tuyệt đối, tốt nhất, số một, duy nhất, 100%, cam kết, vĩnh viễn, rẻ nhất, trị dứt điểm, khỏi bệnh.
- Tạo khan hiếm giả: "sắp hết hàng", "chỉ hôm nay" khi không có thật.
- Dẫn ra ngoài: số điện thoại, tên nền tảng khác, "inbox mua rẻ hơn".
- Chết chóc, thương tích, vũ khí, cờ bạc, chất cấm, chuyện hở hang, chê ngoại hình, vùng miền, bệnh tật. Tên thương hiệu lớn khi không được phép.
- Không viết lách kiểu "ch.ết". Đổi hẳn câu khác.
- TikTok không công bố danh sách từ đầy đủ, nên không nói "chắc chắn không bị gắn cờ".

**Không hứa với người dùng** là lên xu hướng, đạt bao nhiêu lượt xem hay ra đơn. TikTok không cam kết phân phối cho video nào, và nói các tín hiệu đề xuất luôn thay đổi [10].

## Gắn mức độ tin cậy
Mỗi lời khuyên về giờ đăng, giữ chân, giỏ hàng mang một nhãn:
- **[Chính thức]** có trang của TikTok hoặc văn bản luật. Kèm link.
- **[Có số liệu]** nghiên cứu có cỡ mẫu. Kèm link, nói rõ không phải số liệu Việt Nam nếu đúng vậy.
- **[Kinh nghiệm]** chưa kiểm chứng, cần tự thử.

Không chắc thì xếp vào [Kinh nghiệm].

## Mẫu đầu ra
Viết ngắn, phần chép dán để trong khung riêng. Nhiều video thì mỗi video một gói, không dùng lại caption.

```
CHỌN HOOK: [tên sản phẩm]
Sản phẩm: ai mua, khó chịu chuyện gì, shop ghi gì
HOOK 1: câu nói | chữ màn hình | khung 0 | vì sao dừng lại xem
HOOK 2: câu nói | chữ màn hình | khung 0 | vì sao dừng lại xem
Tôi nghiêng về: ...
```

```
GÓI ĐĂNG BÀI: [tên video]

1. CAPTION CHÍNH (chép dán, kèm hashtag)
2. CAPTION DỰ PHÒNG
3. GIỜ ĐĂNG: khung chính, khung phụ, lý do [nhãn]
4. GIỮ CHÂN: 3 mẹo có số giây [nhãn]
5. GIỎ HÀNG: tên hiện trên giỏ, bình luận ghim, 2 mẹo [nhãn]
6. TRƯỚC KHI BẤM ĐĂNG: công khai thương mại, chữ quảng cáo, nhãn AI, đúng sản phẩm, nhạc thương mại
7. CẦN BẠN KIỂM TRA: chỗ còn thiếu hoặc chưa chắc
```

Lưu gói vào `goi-dang-bai/` cạnh file này và thêm một dòng vào `so-dang-bai.md` (chưa có thì tạo): ngày, video, hook đã chọn và hook để dành, caption, hashtag, giờ đăng, kết quả. Khi người dùng gửi số liệu thì điền kết quả, rồi ưu tiên thứ đã thắng trên chính kênh này hơn mọi mẹo trên mạng.

## Soát trước khi giao
- Hai hook khác kiểu và đã được chọn trước khi dựng.
- Có tối đa 5 hashtag, thông tin sản phẩm đúng nguồn.
- Không còn từ cấm, không hứa kết quả, mỗi mẹo có nhãn.
- Đọc caption lên nghe như người nói, không như quảng cáo.

## Nguồn (xem ngày 22/12/2026)
Quy định đổi nhanh. Quá 1 tháng kể từ ngày trên thì tra lại mục nào cần dùng rồi ghi nguồn mới trong gói.
1. [Social Media Today, giới hạn 5 hashtag](https://www.socialmediatoday.com/news/tiktok-implements-five-hashtag-limit-per-post/757857/) (08/2025, khi đó TikTok chưa xác nhận chính thức)
2. [TikTok Creator Academy, phần phân tích](https://www.tiktok.com/creator-academy/en/article/tool-analytics-intro)
3. [Upload-Post tổng hợp nghiên cứu giờ đăng](https://www.upload-post.com/vi/best-time-to-post/tiktok/) (bên bán công cụ lên lịch)
4. [TikTok, công khai nội dung thương mại](https://ads.tiktok.com/help/article/about-the-content-disclosure-setting-for-creators)
5. [LuatVietnam, quy định mới cho KOL từ 01/01/2026](https://luatvietnam.vn/linh-vuc-khac/kols-quang-cao-san-pham-can-luu-y-04-quy-dinh-moi-tu-01-01-2026-883-106335-article.html)
6. [TikTok, nội dung do AI tạo](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content)
7. [TikTok Shop Việt Nam, chính sách AIGC](https://seller-vn.tiktok.com/university/essay?knowledge_id=6832782790018833)
8. [TikTok Shop Việt Nam, cập nhật chính sách](https://seller-vn.tiktok.com/university/essay?knowledge_id=8831988245645057)
9. [TikTok, cách đề xuất video](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/): xem hết video là tín hiệu mạnh; caption, âm thanh, hashtag là thông tin video được dùng để đề xuất
10. [TikTok, hệ thống đề xuất](https://www.tiktok.com/transparency/recommendation-system/): tín hiệu thay đổi liên tục
