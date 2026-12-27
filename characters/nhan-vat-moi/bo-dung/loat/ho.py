import json,sys
T=json.load(open(sys.argv[1]+"/timeline.json")); L=sorted(((e[0] if isinstance(e,list) else e.get("t",e.get("at"))),str(e)) for e in T["events"])
for a,b in zip(L,L[1:]):
    if b[0]-a[0]>1.5: print(round(b[0]-a[0],2),a[1],b[1])
