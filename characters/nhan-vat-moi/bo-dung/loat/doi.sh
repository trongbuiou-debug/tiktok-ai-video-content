# doi.sh SO ten : chờ xuất xong, kiểm hình và chép lại lời cùng lúc
n=$1; cd /home/user/lo; timeout 95 bash -c "while [ ! -f $n/XONG ]; do sleep 1; done" || { echo "chua xong: $(ls $n/p*.mp4|wc -l)/40"; exit; }
echo "khuc loi: $(grep -c LOI $n/ve.log)"; grep input $n/ve.log
timeout 70 python3 nghe.py $n > $n/nghe.txt 2>&1 & bash kiem.sh $n; ffprobe -v error -show_entries format=duration -of csv=p=0 $n/video.mp4; bash giao.sh $n $2; wait; cat $n/nghe.txt
