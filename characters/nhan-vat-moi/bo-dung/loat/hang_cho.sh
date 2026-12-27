cd /home/user/lo; for n in 33 34 35 36 37 38 39 40 41 42; do while [ ! -f $n/SAN ]; do sleep 3; done; bash ve.sh $n > $n/ve.log 2>&1; touch $n/XONG; done
