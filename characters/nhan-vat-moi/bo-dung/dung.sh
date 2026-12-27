export SS=2; n=$1; N=${2:-1149}; k=$(( (N+n-1)/n ))
for i in $(seq 0 $((n-1))); do python3 canh.py p$i.mp4 $((i*k)) $(((i+1)*k)) & done; wait
for i in $(seq 0 $((n-1))); do echo "file 'p$i.mp4'"; done > ds.txt; ffmpeg -v error -y -f concat -i ds.txt -c copy hinh.mp4; echo xong
