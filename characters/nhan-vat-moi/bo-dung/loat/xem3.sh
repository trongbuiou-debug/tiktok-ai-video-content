# xem3.sh SO ten giay : chờ tối đa 4 phút, kiểm, chép, rồi tạo x.jpg
cd /home/user/lo; timeout 270 bash -c "while [ ! -f ${1}c/XONG ]; do sleep 1; done" || { echo "chua xong: $(ls ${1}c/p*.mp4|wc -l)/40"; exit; }
bash doi3.sh $1 $2; cd ${1}c; ffmpeg -v error -y -ss $3 -i video.mp4 -vf "fps=4,scale=200:-1,tile=9x1" -frames:v 1 lo.jpg
python3 -c "
from PIL import Image
a=Image.open('fin.jpg');b=Image.open('lo.jpg');o=Image.new('RGB',(a.width,a.height+b.height));o.paste(a,(0,0));o.paste(b,(0,a.height));o.save('x.jpg')"
