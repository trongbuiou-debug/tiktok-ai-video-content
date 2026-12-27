"""rap3.py 35 ... : ghép canh.py và tieng.py bản 'c' từ bản cũ và moi/NN.py"""
import re,sys,json
from kich3 import P
for n in sys.argv[1:]:
    G={}; exec(open(f"moi/{n}.py",encoding="utf-8").read(),G); S=P[n]; K={k:i for i,(k,_) in enumerate(S) if isinstance(k,int)}
    s=open(f"{n}/canh.py",encoding="utf-8").read()
    ng={}; exec(re.search(r"^NGHI = .*$",s,re.M)[0],ng); N={(K[i],j):v for (i,j),v in ng["NGHI"].items() if i in K}; N.update(G.get("NGHI",{}))
    s=re.sub(r"^NGHI = .*$",lambda m:"NGHI = "+repr(N),s,count=1,flags=re.M)
    ex=re.search(r"^exec\(open\(os\.environ\.get\(\"DAU_PHIM\".*$",s,re.M)[0]
    s=s.replace(ex,ex+f"\nK = {K!r}; TEM = {G['TEM']!r}\n"+open("chung3.py",encoding="utf-8").read(),1).replace("CHUYEN.update(","CU = dict(",1)
    for a,b in G.get("DOI",[]):
        if s.count(a)<1: sys.exit(f"{n}: không thấy đoạn {a[:80]!r}")
        s=s.replace(a,b)
    s=re.sub(r"\bgio\((\d+),",r"gio(K.get(\1, 0),",s); s=re.sub(r"SC_LEN\[(\d+)\]",r"SC_LEN[K.get(\1, 0)]",s); s=re.sub(r"luc\((\d+), (\"[^\"]+\"|\d+), 0\)",r"luc(\1, \2, K.get(0, 0))",s)
    s=re.sub(r"\bS0\(c, (0\.0\d*)\)",r"M0(c, \1)",s)
    i=s.rindex("het([S0"); ds=[f"S{k}" if isinstance(k,int) else k for k,_ in S]
    ch=f"CM = {{{', '.join(f'{k}: {v}' for k,v in G.get('CHUYEN',{}).items())}}}\nCHUYEN.clear(); CHUYEN.update({{v: CU[k] for k, v in K.items() if k in CU and v}}); CHUYEN.update(CM); [CHUYEN.pop(k) for k in list(CHUYEN) if CHUYEN[k] is None]\n"
    s=s[:i]+"# ---------- cảnh mới của bản 'c' ----------\n"+G["CODE"].strip("\n")+"\n"+ch+f"het([{', '.join(ds)}])\n"; open(f"{n}c/canh.py","w",encoding="utf-8").write(s)
    t=open(f"{n}/tieng.py",encoding="utf-8").read().rstrip()+f"""
def _co(i, j, m): m = m[0] if isinstance(m, tuple) else m; return j < len(SCRIPT[i]) and (not isinstance(m, str) or m == "cuoi" or any(_s(w) == _s(m) for w in SCRIPT[i][j][1].split()))
TIENG = [(K[i], *q) for i, *q in TIENG if i in K and _co(K[i], q[0], q[1])] + {G['TIENG']!r}
NHAC = {{**{{K[i]: v for i, v in NHAC.items() if i in K}}, **{G.get('NHAC',{})!r}}}; NEN_TIENG = {{**{{K[i]: v for i, v in globals().get("NEN_TIENG", {{}}).items() if i in K}}, **{G.get('NEN',{})!r}}}
"""
    open(f"{n}c/tieng.py","w",encoding="utf-8").write(t); print(n,ds)
