# khuc.sh SO "39 05": dựng lại vài khúc rồi ghép lại
cd /home/user/lo/$1; export SS=2; N=$(python3 -c "print(int(float('$(python3 canh.py gio | tail -1)')*30))"); k=$(( (N+39)/40 ))
for a in $2; do i=$(expr $a + 0); python3 canh.py q$a.mp4 $((i*k)) $(((i+1)*k)) && mv q$a.mp4 p$a.mp4 || echo LOI $a; done
for i in $(seq -w 0 39); do [ -s p$i.mp4 ] && echo "file 'p$i.mp4'"; done > ds.txt; ffmpeg -v error -y -f concat -safe 0 -i ds.txt -c copy hinh.mp4; bash /mnt/project-files/characters/nhan-vat-moi/bo-dung/ghep.sh
