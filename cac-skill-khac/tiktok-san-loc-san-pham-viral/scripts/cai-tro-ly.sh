#!/bin/bash
# Ký và cài app trợ lý DeviceKit lên iPhone. Tài khoản miễn phí phải chạy lại mỗi 7 ngày.
cd "$(dirname "$0")/.."
DUOI=com.mobilenext.devicekit-iosUITests.xctrunner
UDID=$(python3 -c 'import json;print(json.load(open("cau-hinh.json"))["udid"])')
[ -n "$UDID" ] || { echo "Điền udid vào cau-hinh.json trước."; exit 1; }
chon=""
while IFS= read -r f; do
  tam=$(mktemp)
  security cms -D -i "$f" > "$tam" 2>/dev/null
  id=$(/usr/libexec/PlistBuddy -c 'Print :Entitlements:application-identifier' "$tam" 2>/dev/null)
  may=$(grep -c "$UDID" "$tam"); rm -f "$tam"
  case "$id" in *"$DUOI"|*.\*) [ "$may" -gt 0 ] && { chon="$f"; break; };; esac
done < <(ls -t "$HOME/Library/Developer/Xcode/UserData/Provisioning Profiles/"*.mobileprovision \
              "$HOME/Library/MobileDevice/Provisioning Profiles/"*.mobileprovision 2>/dev/null)
[ -n "$chon" ] || { echo "Chưa có hồ sơ ký cho iPhone này. Làm lại Bước 4 trong HUONG-DAN-CAI-DAT.md."; exit 1; }
echo "Dùng hồ sơ: $chon ($id)"
./node_modules/.bin/mobilecli agent install --device "$UDID" --provisioning-profile "$chon" --force
