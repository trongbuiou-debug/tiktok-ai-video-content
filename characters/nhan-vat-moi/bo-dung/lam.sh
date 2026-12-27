# bash lam.sh THU_MUC : dựng trọn một video (cần script.json, canh.py, anh/). Chia 20 khúc, 4 khúc chạy cùng lúc để không ai phải chờ khúc nặng.
set -e; cd "$1"; export B=${BO:-/mnt/project-files/characters/nhan-vat-moi/bo-dung}
python3 canh.py gio > tong.txt; (python3 /mnt/project-files/skill-nguon/scripts/music4.py . >/dev/null && python3 $B/tron_am.py .) &
N=$(python3 -c "print(int(float(open('tong.txt').read().split()[-1])*30))"); n=20; export k=$(( (N+n-1)/n )); export SS=2; rm -f p*.mp4
seq -w 0 19 | xargs -P 4 -I{} sh -c 'i=$(expr {} + 0); python3 canh.py p{}.mp4 $((i*k)) $(((i+1)*k))'; wait
for i in $(seq -w 0 19); do echo "file 'p$i.mp4'"; done > ds.txt; ffmpeg -v error -y -f concat -safe 0 -i ds.txt -c copy hinh.mp4; bash $B/ghep.sh; echo xong
