T=$(ffmpeg -hide_banner -i am.wav -af loudnorm=print_format=json -f null - 2>&1 | grep input_i | grep -o '[-0-9.]*' | tail -1); G=$(python3 -c "print(-14-($T))")
ffmpeg -v error -y -i hinh.mp4 -i am.wav -af "volume=${G}dB,alimiter=limit=0.8:level=false,aresample=44100" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart video.mp4
ffmpeg -hide_banner -i video.mp4 -af loudnorm=print_format=json -f null - 2>&1 | grep -E "input_i|input_tp"; ffprobe -v error -show_entries stream=width,height,avg_frame_rate,duration,bit_rate -of csv=p=0 video.mp4; ls -la video.mp4
