import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
for n in sys.argv[1:]:
    seg,_=m.transcribe(np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"/home/user/lo/{n}/video.mp4","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype("float32")/32768,language="vi",beam_size=1); print("==",n," ".join(s.text.strip() for s in seg))
