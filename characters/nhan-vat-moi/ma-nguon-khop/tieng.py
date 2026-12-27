"""Trộn tiếng động khớp mốc động tác. python3 tieng.py ra.wav"""
import sys, wave, subprocess, numpy as np
SR = 44100; DAI = 27.0; T = "/mnt/project-files/am-thanh/mp3/"
def nap(n): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",T+n+".mp3","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout, np.float32)
o = np.zeros(int(DAI*SR)); 
def dat(n, t, g):
    a = nap(n); i = int(t*SR); a = a[:len(o)-i]; o[i:i+len(a)] += a*g
for t in (3.6, 6.4, 10., 12.5, 16.5, 19.7, 21.5, 24.): dat("whoosh", t-.05, .22)
dat("pop", 3.85, .35)
for k in range(2): dat("boing", 10.32+k*1.25, .4); dat("thud", 10.86+k*1.25, .4)
for k in range(8): dat("bup" if k % 2 else "dam", 12.5+k*.5, .22)
dat("lap_lanh", 16.75, .3); dat("vut", 19.8, .4); dat("hihi", 21.8, .4); dat("hihi", 22.8, .4); dat("tada", 24.35, .45)
# giai điệu nền gảy nhẹ, 120 nhịp mỗi phút
def gay(f, t, g=.05, d=.45):
    i = int(t*SR); n = min(int(d*SR), len(o)-i)
    if n > 0: x = np.arange(n)/SR; o[i:i+n] += g*np.exp(-7*x)*(np.sin(2*np.pi*f*x)+.4*np.sin(4*np.pi*f*x))*np.minimum(1, x*200)
H = [(60,64,67),(57,60,64),(65,69,72),(67,71,74)]; hz = lambda m: 440*2**((m-69)/12)
for b in range(int(DAI*4)-4):
    c = H[(b//8) % 4]; gay(hz(c[[0,2,1,2][b % 4]]+12), b*.25)
    if b % 4 == 0: gay(hz(c[0]-12), b*.25, .08, .8)
o *= .8/max(.8, np.abs(o).max()); o[-SR//2:] *= np.linspace(1, 0, SR//2)
w = wave.open(sys.argv[1], "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype(np.int16).tobytes()); w.close()
