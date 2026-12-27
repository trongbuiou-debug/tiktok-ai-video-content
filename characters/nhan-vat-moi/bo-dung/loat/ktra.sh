# ktra.sh NN giây : kiểm bản xuất NNc, tạo x.jpg
cd /home/user/lo; n=$1; [ -f ${n}c/XONG ] || { echo "chua xong $(ls ${n}c/p*.mp4 2>/dev/null | wc -l)/40"; exit; }
grep LOI ${n}c/ve.log; bash kiem.sh ${n}c & (ffmpeg -hide_banner -i ${n}c/video.mp4 -af loudnorm=print_format=summary -f null - 2>&1 | grep "^Input \(Int\|True\)"; tail -1 ${n}c/am.log) & python3 nghe.py ${n}c 2>/dev/null & ffmpeg -v error -y -ss $2 -i ${n}c/video.mp4 -vf "fps=4,scale=200:-1,tile=9x1" -frames:v 1 ${n}c/lo.jpg & wait
python3 -c "
from PIL import Image
a=Image.open('${n}c/fin.jpg');b=Image.open('${n}c/lo.jpg'); h=a.convert('L').getbbox()[3]; a=a.crop((0,0,a.width,min(a.height,(h+355)//356*356))); o=Image.new('RGB',(a.width,a.height+b.height));o.paste(a,(0,0));o.paste(b,(0,a.height));o.save('${n}c/x.jpg')"; ffprobe -v error -show_entries format=duration -of csv=p=0 ${n}c/video.mp4
