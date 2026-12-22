"""Tạo giọng đọc. Câu nào không đổi chữ thì giữ bản cũ. Dùng: vn_duo2.py THU_MUC [phần/tổng]  (chạy song song, vd 0/2 và 1/2).
Lời máy đọc lấy từ "doc" trong script.json nếu có, không thì lấy câu thoại. Được chèn [cười], [thở dài], [hắng giọng]."""
import difflib, json, os, re, sys, numpy as np, librosa, soundfile as sf
from vieneu import Vieneu
VO = {"B": "Mỹ Duyên", "M": "Đức Trí", "A": "Kim Thanh"}  # A: nhân vật phụ (má)
D = sys.argv[1]
k0, n0 = map(int, (sys.argv[2] if len(sys.argv) > 2 else "0/1").split("/"))
def rng(a):
    """Độ lên xuống giọng, tính bằng nửa cung. Giọng giảng bài khoảng 6 đến 8, giọng tấu hài từ 12 trở lên."""
    y = librosa.resample(a.astype(np.float32), orig_sr=48000, target_sr=16000)
    f0, vf, _ = librosa.pyin(y, fmin=70, fmax=500, sr=16000, frame_length=1024)
    f = f0[vf & ~np.isnan(f0)]
    if len(f) < 10: return 0
    st = 12 * np.log2(f / np.median(f)); return float(np.percentile(st, 95) - np.percentile(st, 5))
def nhan(a):
    """Độ nhấn nhá to nhỏ trong câu (dB). Đọc đều đều thì thấp."""
    e = librosa.feature.rms(y=a.astype(np.float32), frame_length=2400, hop_length=1200)[0]; e = 20 * np.log10(e[e > e.max() * .05] + 1e-6)
    return float(np.std(e)) if len(e) > 4 else 0
try:   # tùy chọn: pip install faster-whisper để máy tự nghe lại và chọn bản đọc rõ chữ nhất
    from faster_whisper import WhisperModel; TAI = WhisperModel("small", compute_type="int8", cpu_threads=2)
except Exception: TAI = None
def ro(a, t):
    """Độ khớp giữa lời máy nghe được và lời trong kịch bản, 0 đến 1."""
    if TAI is None: return 0, ""
    y = librosa.resample(a.astype(np.float32), orig_sr=48000, target_sr=16000); sach = lambda x: re.sub(r"[^\w ]", "", x.lower())
    ng = " ".join(x.text for x in TAI.transcribe(y, language="vi", beam_size=1)[0]); return difflib.SequenceMatcher(None, sach(t), sach(ng)).ratio(), ng
sc = json.load(open(f"{D}/script.json", encoding="utf-8"))
viec = [(i, j, x[0], (x[2] if len(x) > 2 else {}).get("doc", x[1])) for i, s in enumerate(sc) for j, x in enumerate(s)][k0::n0]
v = None
for i, j, who, t in viec:
    wav, txt = f"{D}/vo_raw/{i}_{j}.wav", f"{D}/vo_raw/{i}_{j}.txt"
    key = f"{who}|{t}"
    if os.path.exists(wav) and os.path.exists(txt) and open(txt, encoding="utf-8").read() == key: continue
    v = v or Vieneu(); best = None; tron = re.sub(r"\[[^\]]*\]", "", t).strip(); n_chu = len(tron.split())
    for _ in range(5):   # chọn bản tấu hài nhất: lên xuống giọng nhiều, nhấn nhá mạnh, vẫn rõ chữ; bỏ bản nuốt chữ hay lê thê
        a = v.infer(t, voice=VO[who], temperature=1.2); lep = librosa.effects.trim(a, top_db=35)[0]; td = n_chu / (len(lep) / 48000); r1, ng = ro(a, tron); g, nn = rng(a), nhan(a)
        r = 1.6 * min(g, 24) + 1.5 * min(nn, 9) + 80 * r1 - (50 if td > 7 else 0) - (15 if td < 2.8 else 0)
        if best is None or r > best[0]: best = (r, a, g, r1, td, ng)
    sf.write(wav, best[1], 48000); open(txt, "w", encoding="utf-8").write(key)
    print(f"{i}_{j} {who} lên xuống {best[2]:.0f}, rõ {best[3]:.2f}, {best[4]:.1f} chữ/giây | {t} | nghe: {best[5]}", flush=True)
