# xuat.sh NN... : trộn tiếng rồi xuất hình lần lượt
cd /home/user/lo; for n in $*; do rm -f ${n}c/XONG; python3 ghep4.py $n; bash am.sh ${n}c > ${n}c/am.log 2>&1; bash ve.sh ${n}c > ${n}c/ve.log 2>&1; touch ${n}c/XONG; done
