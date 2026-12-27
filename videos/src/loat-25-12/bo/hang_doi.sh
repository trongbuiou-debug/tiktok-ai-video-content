# dựng lần lượt các thư mục có file SAN_SANG, theo thứ tự đánh dấu
cd /home/user/loat
while true; do
 pgrep -f "bo/lam.sh /home/user/loat" >/dev/null && { sleep 3; continue; }
 v=$(ls -tr v*/SAN_SANG 2>/dev/null | head -1); [ -z "$v" ] && { [ -f DUNG ] && exit; sleep 3; continue; }
 d=$(dirname $v); rm $v; bash bo/lam.sh /home/user/loat/$d > $d/lam.log 2>&1
done
