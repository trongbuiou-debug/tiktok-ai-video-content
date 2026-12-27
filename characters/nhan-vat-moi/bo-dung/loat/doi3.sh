n=$1; cd /home/user/lo; timeout 95 bash -c "while [ ! -f ${n}c/XONG ]; do sleep 1; done" || { echo "chua xong: $(ls ${n}c/p*.mp4|wc -l)/40"; exit; }
echo "khuc loi: $(grep -c LOI ${n}c/ve.log)"; grep input ${n}c/ve.log
timeout 80 python3 nghe.py ${n}c > ${n}c/nghe.txt 2>&1 & bash kiem.sh ${n}c; ffprobe -v error -show_entries format=duration -of csv=p=0 ${n}c/video.mp4; bash giao3.sh $n $2; wait; cat ${n}c/nghe.txt
