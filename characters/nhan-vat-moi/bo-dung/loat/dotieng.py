import sys,json,re
for n in sys.argv[1:]:
    g={}; exec(open(f"{n}c/tieng.py").read(),g); S=json.load(open(f"{n}c/script.json")); w=lambda s:[re.sub(r"[^\w]","",x).lower() for x in s.split()]; import os
    for i,j,k,s,v in g["TIENG"]:
        q=k[0] if isinstance(k,tuple) else k
        if isinstance(q,str) and q!="cuoi" and q.lower() not in w(S[i][j][1]): print(n,"thiếu chữ",i,j,q)
    print(n,len(g["TIENG"]),len({x[3] for x in g["TIENG"]}))
