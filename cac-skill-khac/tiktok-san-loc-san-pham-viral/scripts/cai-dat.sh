#!/bin/bash
# Cài công cụ vào ngay trong thư mục này, không cần sudo.
#   ./scripts/cai-dat.sh           mobile-mcp và mobilecli (mặc định)
#   ./scripts/cai-dat.sh appium    thêm Appium, chỉ khi cách trên không chạy
set -e
cd "$(dirname "$0")/.."
[ -f package.json ] || echo '{"private":true}' > package.json
npm install --no-fund --no-audit @mobilenext/mobile-mcp@1.0.23 mobilecli@1.0.29
if [ "$1" = "appium" ]; then
  export APPIUM_HOME="$PWD/.appium"
  npm install --no-fund --no-audit appium@3.9.1
  [ -d "$APPIUM_HOME/node_modules/appium-xcuitest-driver" ] || ./node_modules/.bin/appium driver install xcuitest@10.43.1
fi
python3 -m venv .venv
./.venv/bin/pip install -q --upgrade pip pillow
echo; echo "Cài xong. Làm tiếp Bước 4 trong HUONG-DAN-CAI-DAT.md."
