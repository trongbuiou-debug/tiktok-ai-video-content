#!/bin/bash
# Kiểm tra máy Mac và iPhone trước khi cài. Chỉ đọc, không thay đổi gì.
loi=0
ok()  { echo "ĐẠT   $1"; }
hong(){ echo "HỎNG  $1"; loi=1; }
nhac(){ echo "CHÚ Ý $1"; }

[ "$(uname)" = "Darwin" ] || { echo "HỎNG  Script này chỉ chạy trên máy Mac."; exit 1; }
ok "macOS $(sw_vers -productVersion)"

if v=$(xcodebuild -version 2>/dev/null | awk 'NR==1{print $2}') && [ -n "$v" ]; then
  so=${v%%.*}
  if [ "$so" -ge 27 ]; then
    hong "Xcode $v chỉ hỗ trợ iPhone từ iOS 17. iPhone 8 (iOS 16) cần Xcode 26.6 trở xuống, xem mục Xcode trong HUONG-DAN-CAI-DAT.md"
  elif [ "$so" -ge 16 ]; then ok "Xcode $v"
  else nhac "Xcode $v cũ hơn bản được hỗ trợ đầy đủ (16 đến 26), có thể vẫn chạy"; fi
else
  hong "Chưa thấy Xcode. Mở Xcode một lần, rồi chạy: sudo xcode-select -s /Applications/Xcode.app"
fi

if command -v node >/dev/null; then
  if node -e 'const [a,b]=process.versions.node.split(".").map(Number);process.exit((a==20&&b>=19)||(a==22&&b>=12)||a>=24?0:1)'
  then ok "Node.js $(node -v)"
  else hong "Node.js $(node -v) không hợp. Cần 20.19+, 22.12+ hoặc 24+"; fi
else hong "Chưa có Node.js. Tải bản LTS ở https://nodejs.org"; fi

command -v python3 >/dev/null && ok "$(python3 --version)" || hong "Chưa có python3"
command -v ffmpeg  >/dev/null && ok "ffmpeg" || nhac "Chưa có ffmpeg (chỉ cần cho cách quay màn hình): brew install ffmpeg"

echo; echo "iPhone đang cắm (mã trong ngoặc cuối dòng là udid):"
ds=$(xcrun xctrace list devices 2>/dev/null | awk '/^== /{trong=($0=="== Devices ==")} trong' | grep -E '\([0-9]+\.[0-9.]+\) \([0-9A-Fa-f-]+\)')
if [ -n "$ds" ]; then echo "$ds"
else hong "Không thấy iPhone. Cắm cáp, mở khóa, bấm Tin cậy trên iPhone rồi chạy lại"; fi

echo; [ $loi = 0 ] && echo "Xong: chạy tiếp ./scripts/cai-dat.sh" || echo "Sửa các dòng HỎNG rồi chạy lại."
exit $loi
