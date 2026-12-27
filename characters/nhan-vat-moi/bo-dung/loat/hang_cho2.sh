# hang_cho2.sh : xuất lần lượt mọi số nằm trong file doi.txt, thêm dòng lúc nào cũng được
cd /home/user/lo; while :; do n=$(head -1 doi.txt); [ -z "$n" ] && { sleep 3; continue; }; [ "$n" = HET ] && break; sed -i 1d doi.txt; bash xuat.sh $n; done
