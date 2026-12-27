# kiem.sh NN : giải mã thử, âm lượng, bảng khung hình
cd /home/user/loat/v$1; ffmpeg -v error -i video.mp4 -f null - 2>&1 | head; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,r_frame_rate -show_entries format=duration,size -of csv=p=0 video.mp4
ffmpeg -nostats -i video.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -v error -i video.mp4 -vf "blackdetect=d=0.1,fps=1.12,scale=200:-1,tile=10x4" -frames:v 1 -q:v 3 -y bang.jpg
