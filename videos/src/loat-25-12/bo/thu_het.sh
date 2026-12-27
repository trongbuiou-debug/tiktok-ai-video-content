for v in 1 2 3 4 5 6 7 8; do seq 17 26 | xargs -P 10 -I{} sh -c 'cd /home/user/loat/v{}; [ -f durs.json ] || timeout 600 python3 ../bo/thu.py > thu.log 2>&1'; done
