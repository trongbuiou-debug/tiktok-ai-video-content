import numpy as np, wave, json, sys
sr=44100; TL=json.load(open(sys.argv[1]+'/timeline.json')); T=TL['total']; NHAC=TL.get('nhac') or [[0,'vui']]; n=int(sr*T)
bpm=112*TL.get('nhip',1); beat=60/bpm
out=np.zeros(n)
def note(f,st,dur,amp,kind='pluck'):
    a=int(st*sr); b=min(n,a+int(dur*sr)); t=np.arange(b-a)/sr
    if kind=='pluck': w=(np.sign(np.sin(2*np.pi*f*t))*0.3+np.sin(2*np.pi*f*t))*np.exp(-t*7)
    elif kind=='bass': w=np.sin(2*np.pi*f*t)*np.exp(-t*3)
    else: w=np.random.randn(len(t))*np.exp(-t*40)
    out[a:b]+=amp*w
prog=[[261.6,329.6,392.0],[220.0,261.6,329.6],[174.6,220.0,261.6],[196.0,246.9,293.7]]
mel=[0,2,1,2,0,1,2,1]
i=0; t0=0
while t0<T:
    m=[k for a,k in NHAC if a<=t0+.02] or ['vui']; m=m[-1]
    if m=='im': i+=1; t0+=beat/2; continue            # im bặt để câu lật nghe rõ
    if m=='bua':                                      # nhí nhố: tuba ùm bà, gảy ngắt quãng, trống nhảy
        ch=prog[(i//8)%4]; r=ch[0]/2
        if i%2==0: note(r if i%4==0 else r*.75,t0,beat*0.4,0.6,'bass'); note(55,t0,0.12,0.5,'bass')
        else: note(ch[1],t0,beat*0.18,0.16); note(ch[2],t0,beat*0.18,0.16); note(0,t0,0.05,0.16,'hat')
        if i%8 in (0,3,6): note(ch[[0,2,1][(i//3)%3]]*2,t0,beat*0.3,0.16)
        if i%16==15: note(ch[2]*2.12,t0+beat/4,beat*0.2,0.12)
        i+=1; t0+=beat/2; continue
    if m=='cang':                                     # hồi hộp: bass dồn, tiếng gõ đều
        note([110,110,116.5,103.8][(i//8)%4],t0,beat*0.45,0.5,'bass'); note(0,t0,0.05,0.10,'hat')
        if i%4==3: note([440,466.2,440,415.3][(i//8)%4],t0,beat*0.4,0.10)
        i+=1; t0+=beat/2; continue
    if m=='hung':                                     # ra tay: chạy nốt nhanh, trống chắc
        ch=prog[(i//8)%4]; note(ch[0]/2,t0,beat*0.45,0.45,'bass'); note(0,t0,0.05,0.10 if i%2 else 0.03,'hat')
        for q in range(2): note(ch[(i*2+q)%3]*2,t0+q*beat/4,beat*0.3,0.13)
        i+=1; t0+=beat/2; continue
    ch=prog[(i//8)%4]
    note(ch[0]/2,t0,beat*0.9,0.35,'bass') if i%2==0 else None
    note(ch[mel[i%8]]*2,t0,beat*0.5,0.12)
    note(0,t0+beat/2,0.05,0.05,'hat')
    i+=1; t0+=beat/2*2/2*1.0 if False else beat/2
out=out/np.abs(out).max()*0.5
fade=int(1.5*sr); out[-fade:]*=np.linspace(1,0,fade)
with wave.open(sys.argv[1]+'/music.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype(np.int16).tobytes())
