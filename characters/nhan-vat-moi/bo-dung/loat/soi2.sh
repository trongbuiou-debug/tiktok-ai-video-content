# soi2.sh TÊN giây,... : như soi.sh nhưng 4 tiến trình, lưu ra TÊN.jpg
rm -f st_*; export SS=1; echo "$2" | tr ',' '\n' > /tmp/g_$$; for i in 0 1 2 3; do L=$(awk -v i=$i 'NR%4==i' /tmp/g_$$ | paste -sd,); [ -n "$L" ] && (python3 canh.py - $L 2>&1 | grep -v "^ " | tail -2) & done; wait
python3 - $1 <<'P'
import glob,sys
from PIL import Image
f=sorted(glob.glob('st_*')); w,h=333,592; c=6; o=Image.new("RGB",(w*c,h*((len(f)+c-1)//c)))
for i,p in enumerate(f): o.paste(Image.open(p).resize((w,h)),(w*(i%c),h*(i//c)))
o.save(sys.argv[1]+'.jpg',quality=88)
P
