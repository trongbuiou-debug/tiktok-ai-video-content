#!/bin/bash
# Đặt lịch quét mỗi ngày:  ./scripts/dat-lich.sh 9 0     Gỡ lịch:  ./scripts/dat-lich.sh go
set -e
cd "$(dirname "$0")/.."
TEN=local.tiktok-san-loc
P="$HOME/Library/LaunchAgents/$TEN.plist"
launchctl bootout "gui/$(id -u)/$TEN" 2>/dev/null || true
if [ "$1" = "go" ]; then rm -f "$P"; echo "Đã gỡ lịch."; exit 0; fi
GIO=${1:-9}; PHUT=${2:-0}
[[ "$GIO" =~ ^[0-9]+$ && "$PHUT" =~ ^[0-9]+$ && 10#$GIO -le 23 && 10#$PHUT -le 59 ]] || { echo "Giờ không hợp lệ. Ví dụ: ./scripts/dat-lich.sh 9 0"; exit 1; }
GIO=$((10#$GIO)); PHUT=$((10#$PHUT))
case "$PWD" in *[\&\<\>]*) echo "Tên thư mục có ký tự & < >, hãy đổi tên."; exit 1;; esac
case "$PWD" in "$HOME/Desktop"*|"$HOME/Documents"*|"$HOME/Downloads"*)
  echo "macOS có thể chặn chạy theo lịch trong Desktop, Documents, Downloads. Hãy dời thư mục ra $HOME/tiktok-san-loc"; exit 1;; esac
mkdir -p "$HOME/Library/LaunchAgents" ket-qua
cat > "$P" <<X
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>Label</key><string>$TEN</string>
<key>ProgramArguments</key><array>
<string>$PWD/.venv/bin/python</string><string>$PWD/scripts/quet.py</string><string>quet</string></array>
<key>WorkingDirectory</key><string>$PWD</string>
<key>EnvironmentVariables</key><dict><key>PATH</key><string>$(dirname "$(command -v node)"):/usr/bin:/bin:/usr/sbin:/sbin</string></dict>
<key>StartCalendarInterval</key><dict><key>Hour</key><integer>$GIO</integer><key>Minute</key><integer>$PHUT</integer></dict>
<key>StandardOutPath</key><string>$PWD/ket-qua/lich.log</string>
<key>StandardErrorPath</key><string>$PWD/ket-qua/lich.log</string>
</dict></plist>
X
launchctl bootstrap "gui/$(id -u)" "$P"
printf 'Đã đặt lịch %02d:%02d mỗi ngày. Lúc đó iPhone phải cắm cáp và đang mở khóa.\n' "$GIO" "$PHUT"
