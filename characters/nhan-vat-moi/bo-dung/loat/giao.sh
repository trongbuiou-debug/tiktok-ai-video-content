# giao.sh SO ten : chép video + nguồn
n=$1; D=/mnt/project-files/videos; S=$D/src/video-${n}b-$2; mkdir -p $S/anh $S/vo; cp /home/user/lo/$n/video.mp4 $D/video-${n}b-$2.mp4; cd /home/user/lo/$n; cp canh.py tieng.py script.json durs.json timeline.json $S/ 2>/dev/null; cp anh/* $S/anh/; cp -r vo/* $S/vo/; ls -la $D/video-${n}b-$2.mp4
