import sys,json,wave,os
sys.path.insert(0,"/mnt/project-files/characters/nhan-vat-moi/giong")
from giong_edge import thu
import subprocess; T_=f"/tmp/_v{os.getpid()}.wav"
s=json.load(open("script.json")); D=[]
cat="silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=stop_periods=-1:stop_duration=0.24:stop_threshold=-40dB:stop_silence=0.2"
for i,c in enumerate(s):
    r=[]
    for j,x in enumerate(c):
        o=f"vo/{i}_{j}.wav"; k=x[2]["cx"]+"|"+x[2].get("doc",x[1]); m=o+".txt"
        if not(os.path.exists(o) and os.path.exists(m) and open(m).read()==k):
            thu({"B":"G","M":"T","X":"T"}[x[0]],f"[{x[2]['cx']}] "+x[2].get("doc",x[1]),T_)
            subprocess.run(["ffmpeg","-v","error","-y","-i",T_,"-af",("asetrate=69000,aresample=48000,atempo=1.0,tremolo=f=28:d=0.35,highpass=f=300," if x[0]=="X" else "")+cat,"-ar","48000","-ac","1","-c:a","pcm_s16le",o],check=True); open(m,"w").write(k)
        with wave.open(o) as w: r.append(round(w.getnframes()/w.getframerate(),3))
    D.append(r)
json.dump(D,open("durs.json","w")); t=sum(map(sum,D)); print(D,t,"tong", t+.16*sum(len(c)-1 for c in D)+.18*len(D)+.9)
