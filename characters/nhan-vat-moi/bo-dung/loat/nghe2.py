import sys,json,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=1)
for n in sys.argv[1:]:
    s=json.load(open(f"{n}/script.json")); O=[f"== {n}"]
    F=[(i,j) for i,c in enumerate(s) for j in range(len(c))]; A=[]; M=[]; p=0
    for i,j in F:
        a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{n}/vo/{i}_{j}.wav","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype("float32")/32768
        g,_=m.transcribe(a,language="vi",beam_size=1); O.append(f"{i}.{j} {' '.join(x.text.strip() for x in g)}")
    print("\n".join(O),flush=True)
