#!/bin/bash
# Nối 3 skill trong repo vào Claude Code: ./cai-skill.sh
# Không ghi đè: chỗ nào đã có sẵn thư mục khác thì báo và bỏ qua.
set -e
GOC="$(cd "$(dirname "$0")" && pwd -P)"
DICH="$HOME/.claude/skills"
mkdir -p "$DICH"

noi() {
  local ten="$1" nguon="$2" dich="$DICH/$1"
  if [ -e "$dich" ] && [ "$(cd "$dich" && pwd -P)" = "$nguon" ]; then
    echo "Đã có: $ten"
  elif [ -e "$dich" ] || [ -L "$dich" ]; then
    echo "BỎ QUA $ten: $dich đã tồn tại. Đổi tên hoặc dời nó đi rồi chạy lại."
  else
    ln -s "$nguon" "$dich"
    echo "Đã nối: $ten"
  fi
}

noi tiktok-hoat-hinh-review-san-pham "$GOC"
noi tiktok-toi-uu-dang-bai "$GOC/cac-skill-khac/tiktok-toi-uu-dang-bai"
noi tiktok-san-loc-san-pham-viral "$GOC/cac-skill-khac/tiktok-san-loc-san-pham-viral"
echo "Mở lại Claude Code để nhận skill."
