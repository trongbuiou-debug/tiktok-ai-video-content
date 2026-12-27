# ve.sh SO : dựng hình 40 khúc, 4 khúc một lúc
cd /home/user/lo/$1; export SS=2; N=$(python3 -c "print(int(float('$(python3 canh.py gio | tail -1)')*30))"); export k=$(( (N+39)/40 )); rm -f p*.mp4
seq -w 0 39 | xargs -P 4 -I{} sh -c 'i=$(expr {} + 0); python3 canh.py q{}.mp4 $((i*k)) $(((i+1)*k)) && mv q{}.mp4 p{}.mp4 || echo LOI {}'
for i in $(seq -w 0 39); do [ -s p$i.mp4 ] && echo "file 'p$i.mp4'"; done > ds.txt; ffmpeg -v error -y -f concat -safe 0 -i ds.txt -c copy hinh.mp4; bash /mnt/project-files/characters/nhan-vat-moi/bo-dung/ghep.sh; echo XONG $1
