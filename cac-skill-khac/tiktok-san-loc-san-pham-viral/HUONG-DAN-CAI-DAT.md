# Cài bộ săn sản phẩm trên máy Mac

Có hai cách. **Làm Cách A trước**, vì dùng được ngay hôm nay.

## Cách A: quay màn hình, không cài gì
1. iPhone: Cài đặt → Trung tâm điều khiển → thêm **Ghi màn hình**.
2. Bật ghi, mở TikTok, vào sàn sản phẩm affiliate. Lướt 2 đến 3 phút, mỗi lần vuốt dừng khoảng 1 giây.
3. Tắt ghi, gửi video vào project và nói "chấm điểm sản phẩm hôm nay".

Tắt thông báo trước khi quay để không lộ tin nhắn riêng.

## Cách B: máy Mac tự cuộn và chụp (mobile-mcp)

Dùng bộ công cụ của https://github.com/mobile-next/mobile-mcp. **mobilecli** là lệnh cuộn và chụp, **mobile-mcp** là cầu nối để Claude Code trên Mac tự điều khiển iPhone, **DeviceKit** là app trợ lý nằm trên iPhone.

**Rủi ro:** bản điều khoản TikTok tôi đọc được (bản Mỹ) cấm "use automated scripts to collect information from or otherwise interact with the Services" và cho phép TikTok khóa tài khoản [1]. Bộ này không che giấu việc tự động. Đừng dùng nếu bạn không muốn liều tài khoản đang bán hàng.

### Bước 1. Xcode: xem số phiên bản trước
Mở Xcode → About Xcode. iPhone 8 dừng ở iOS 16, nên:

| Xcode | Dùng được không |
|---|---|
| 16 đến 26.6 | Được, Apple ghi hỗ trợ iOS 15 trở lên [2] |
| 27 trở lên | **Không**, chỉ hỗ trợ iOS 17 trở lên [2] |

Đang có Xcode 27 thì tải thêm bản cũ ở https://developer.apple.com/download/all/ (đăng nhập Apple ID), đổi tên thành `Xcode-26.app` trong Applications để giữ cả hai, rồi chạy:
```
sudo xcode-select -s /Applications/Xcode-26.app
```
Apple ghi Xcode 26.6 chạy trên macOS 26.2 đến 26.x, còn 26.3 chạy trên macOS 15.6 đến 26.x [2]. Máy đã lên macOS 27 thì có thể không mở được Xcode 26, khi đó dùng Cách A.

### Bước 2. iPhone
1. Cắm cáp, mở khóa, bấm **Tin cậy**.
2. Mở Xcode → Window → Devices and Simulators, chờ iPhone hiện ra.
3. Cài đặt → Quyền riêng tư & Bảo mật → **Chế độ nhà phát triển** → bật, máy khởi động lại.
4. Cài đặt → Nhà phát triển → bật **Enable UI Automation**.
5. Cài đặt → Trợ năng → Thu phóng: **tắt**.

### Bước 3. Cài trên Mac
Cài Node.js bản LTS từ https://nodejs.org. Giải nén bộ này ra `~/tiktok-san-loc` (đừng để trong Desktop, Documents hay Downloads nếu muốn đặt lịch). Mở Terminal:
```
cd ~/tiktok-san-loc
./scripts/kiem-tra-may.sh
./scripts/cai-dat.sh
```
macOS báo chặn tệp thì chạy `xattr -dr com.apple.quarantine ~/tiktok-san-loc` rồi thử lại. Copy mã udid của iPhone vào `cau-hinh.json`.

Nếu tự cài tay, gõ đúng tên `@mobilenext/mobile-mcp`. Gói tên `mobile-mcp` trên npm là của người khác.

### Bước 4. Ký app trợ lý (chỗ hay kẹt nhất)
iPhone chỉ nhận app đã ký bằng Apple ID của bạn. Ta tạo một app trống để Xcode sinh ra hồ sơ ký, rồi dùng hồ sơ đó cho app trợ lý.
1. Xcode → Settings → Accounts: thêm Apple ID.
2. File → New → Project → iOS → **App**, đặt tên gì cũng được.
3. Bấm dự án bên trái → target → **Signing & Capabilities** → bật Automatically manage signing → chọn **Team** của bạn.
4. Đổi **Bundle Identifier** thành đúng mẫu này, chỉ thay `tenban`:
   ```
   tenban.com.mobilenext.devicekit-iosUITests.xctrunner
   ```
   mobilecli bắt buộc phần đuôi phải y như vậy [8].
5. Tab General → Minimum Deployments → chọn **iOS 16.0**.
6. Chọn iPhone ở thanh trên cùng rồi bấm **Run**. iPhone báo chưa tin cậy thì vào Cài đặt → Cài đặt chung → VPN & Quản lý thiết bị → bấm Apple ID của bạn → Tin cậy, rồi Run lại. App trống mở được là xong.
7. Cài app trợ lý đè lên:
   ```
   ./scripts/cai-tro-ly.sh
   ```

**Apple ID miễn phí:** hồ sơ hết hạn sau 7 ngày [3], nên mỗi tuần làm lại mục 6 và 7. Tài khoản Apple Developer trả phí thì đỡ việc này. Dùng miễn phí thử trước, đừng mua vội.

**Sau khi khởi động lại iPhone:** mở Xcode → Window → Devices and Simulators và chờ iPhone sẵn sàng rồi mới quét. mobilecli chỉ ghi là tự lo phần này từ iOS 17 [8].

### Bước 5. Thử
Mở TikTok trên iPhone tới sàn sản phẩm, rồi:
```
./.venv/bin/python scripts/quet.py thu
./.venv/bin/python scripts/quet.py quet
```
Lệnh đầu chụp một ảnh có lưới. Lệnh sau cuộn 15 màn. Gửi các tệp `to_*.jpg` trong `ket-qua/` cho Claude.

Đường vào sàn theo một bài hướng dẫn 2026: Hồ sơ → biểu tượng giỏ hàng → TikTok Shop → kéo xuống "Sàn sản phẩm" [4]. Máy bạn có thể khác.

### Để Claude tự lái iPhone (tùy chọn)
Mở Terminal trong thư mục này rồi chạy `claude`. Đồng ý khi được hỏi về `mobile-mcp`, sau đó nói: "liệt kê thiết bị, rồi tìm đường vào sàn sản phẩm TikTok". Tệp cấu hình đã tắt gửi số liệu sử dụng (mobile-mcp mặc định có gửi), chặn gõ chữ và cài app, và hỏi bạn trước mỗi lần bấm.

Claude trong project này chạy trên đám mây nên không dùng được cầu nối đó. Phải là Claude Code trên chính máy Mac.

### Bước 6. Chạy mỗi ngày (chỉ khi Bước 5 đã ổn)
Gửi `ket-qua/thu.png` cho Claude để soạn `duong_di` trong `cau-hinh.json`, rồi:
```
./scripts/dat-lich.sh 9 0      # 9 giờ sáng mỗi ngày
./scripts/dat-lich.sh go       # gỡ lịch
```
Lúc đó Mac phải thức, iPhone phải cắm cáp và **đang mở khóa**. Script không nhập mật mã. Lịch chỉ lấy ảnh, còn chấm điểm thì bạn vẫn gửi ảnh cho Claude.

## Khi gặp lỗi
| Báo lỗi | Cách xử lý |
|---|---|
| `Chưa có hồ sơ ký cho iPhone này` | Làm lại Bước 4, xem kỹ phần đuôi Bundle Identifier |
| `Không đọc được cỡ màn hình` | Hồ sơ hết hạn, hoặc iPhone vừa khởi động lại. Xem cuối Bước 4 |
| `iPhone đang khóa hoặc tắt màn` | Mở khóa, tăng thời gian Tự động khóa |
| `Không thấy chữ ...` | TikTok đổi giao diện. Gửi ảnh `loi_*.png` cho Claude |
| Lỗi `mobilecli ...` khác | Gửi dòng lỗi và `~/.mobilecli/daemon.log` cho Claude, xem qua trước vì có mã máy và tên app |

### Dự phòng: Appium
Chỉ dùng khi app trợ lý không chạy nổi:
1. `./scripts/cai-dat.sh appium`, rồi `./scripts/mo-wda.sh` để mở dự án WebDriverAgent trong Xcode.
2. Target **WebDriverAgentRunner** → Signing & Capabilities → chọn Team, đổi Bundle Identifier thành tên riêng.
3. Product → Scheme → WebDriverAgentRunner, chọn iPhone, rồi Product → **Test**.
4. Đổi `"cach"` trong `cau-hinh.json` thành `"appium"`. Lỗi `code 65` là chữ ký hết hạn, làm lại mục 2 và 3.

Gỡ hết: `./scripts/dat-lich.sh go`, xóa thư mục `tiktok-san-loc`, xóa app trợ lý trên iPhone, tắt Chế độ nhà phát triển.

## Đã thử và chưa thử
- **Đã chạy thật trên Linux:** cài các gói, tách ảnh từ một video giả, tính điểm và xếp hạng.
- **Chỉ thử với lệnh giả:** bấm, cuộn, chụp, tìm hồ sơ ký, dừng khi hết danh sách, khi máy khóa hoặc khi TikTok hỏi xác minh, đặt lịch.
- **Đọc trong tệp, chưa chạy:** app trợ lý bản 0.0.12 ghi yêu cầu iOS 16.0 trở lên, nên iPhone 8 hợp lệ.
- **Chưa thử được:** mọi thứ trên Mac và iPhone thật, gồm ký app bằng Apple ID miễn phí, TikTok có chạy ổn không, và chữ trên ảnh thật có dễ đọc không.

## Các cách đã so
| Cách | Độ khó | Chi phí | Kết luận |
|---|---|---|---|
| Quay màn hình | Dễ | 0đ | Chọn làm chính |
| mobile-mcp / mobilecli | Khó vừa, chủ yếu ở bước ký | 0đ, ký lại mỗi 7 ngày | Chọn cho phần tự động. App trợ lý dựng sẵn, ghi rõ iOS 16, Claude Code dùng thẳng được |
| Appium + WebDriverAgent | Khó hơn, phải tự build trong Xcode | 0đ, ký lại mỗi 7 ngày | Dự phòng. iOS 16 với bản mới là "có thể chạy, không còn kiểm thử" [5] |
| pymobiledevice3 | Khó | 0đ | Có lệnh chạm, vuốt, chụp, nhưng vẫn cần WebDriverAgent đã ký nên không bớt việc |
| go-ios | Khó | 0đ | Chưa tìm hiểu sâu. Appium chỉ nhắc tới như công cụ bổ trợ |
| Chuột giả lập ESP32 | Khó, phải mua mạch | Khoảng 7 USD, chưa tính đầu chuyển Lightning | Dự án đã xem cần iOS 18 [6], iPhone 8 không dùng được |
| Phím tắt (Shortcuts) | Dễ | 0đ | Theo hiểu biết của tôi, không cuộn hay bấm được trong TikTok. Chưa tìm được nguồn Apple nói thẳng |
| Kalodata, FastMoss | Dễ | Khoảng 46 đến 50 USD/tháng [7] | Có thể không cần iPhone, nhưng chưa xác nhận dữ liệu Việt Nam |

Mọi cách để máy tự bấm TikTok đều vướng cùng điều khoản ở trên.

## Nguồn
1. Điều khoản TikTok bản Mỹ, trong hồ sơ nộp bang New York quý 3/2025: https://ag.ny.gov/sites/default/files/social-media-policy-report/2025-q3-tiktok-inc-policy.pdf. Bản áp dụng ở Việt Nam tôi không mở được, bạn nên tự xem ở https://www.tiktok.com/legal/page/row/terms-of-service/en
2. Bảng phiên bản Xcode của Apple: https://developer.apple.com/support/xcode
3. So sánh tài khoản Apple Developer: https://developer.apple.com/support/compare-memberships
4. https://miccreative.vn/cach-gan-link-san-pham-tren-tiktok-nhan-hoa-hong/
5. https://github.com/appium/appium-xcuitest-driver/blob/master/docs/getting-started/system-requirements.md
6. https://developer.espressif.com/blog/2026/12/esp32-s3-usb-hid-iphone-agent/
7. https://www.hubfluence.io/blog/kalodata-vs-fastmoss (bài của bên cạnh tranh, giá tháng 10/2026)
8. https://raw.githubusercontent.com/mobile-next/mobilecli/main/README.md (mục iOS Real Devices)
