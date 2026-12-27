cd /home/user/lo/$1; for k in 1 2 3 4; do timeout 200 python3 ../thu.py > thu.log 2>&1 && break; sleep 3; done; echo $1 $(tail -1 thu.log | tail -c 60)
