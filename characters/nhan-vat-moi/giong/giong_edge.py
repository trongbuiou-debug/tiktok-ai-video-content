"""Giọng hai nhân vật bằng edge-tts, có cảm xúc.

    thu("G", "[vui] Chào cả nhà nha! [sốc] Ủa, gì kỳ vậy trời?", "ra.wav")
"G" bé gái: Hoài My kiểu 2. "T" cậu trai: Nam Minh kiểu 3. (Người dùng đã chốt 24/12/2026.)
edge-tts không hiểu ghi chú cảm xúc, nó đọc luôn thành tiếng. Vì vậy ghi chú trong [ ] được tách ra ở đây và đổi thành nhịp, cao độ,
độ lên xuống giọng, độ to. Cần: pip install edge-tts praat-parselmouth numpy; mạng tới speech.platform.bing.com."""
import asyncio, os, re, subprocess, tempfile
import edge_tts, numpy as np, parselmouth
from parselmouth.praat import call
SR = 48000
NEN = {"G": ("vi-VN-HoaiMyNeural", 12, 25, 0), "T": ("vi-VN-NamMinhNeural", 5, 8, 2)}      # giọng, nhịp %, cao độ Hz, nâng chất giọng (nửa cung)
# nhịp %, cao độ (nửa cung), nhân độ lên xuống giọng, to nhỏ dB, kéo dài tiếng cuối, lọc thêm
CAM_XUC = {
    "thường": (0, 0, 1.0, 0, 1.0, ""),
    "vui": (8, 1.0, 1.35, 1, 1.1, ""),
    "phấn khích": (18, 2.4, 1.55, 2, 1.0, "acompressor=threshold=-20dB:ratio=3:makeup=1.5"),
    "sốc": (10, 3.6, 1.7, 3, 1.3, "acompressor=threshold=-20dB:ratio=3:makeup=2"),
    "giận": (12, .8, 1.35, 4, 1.0, "acompressor=threshold=-24dB:ratio=5:makeup=3,treble=g=4"),
    "buồn": (-24, -1.8, .6, -3, 1.35, "lowpass=f=6500"),
    "tỉnh rụi": (-10, -1.4, .5, -1, 1.0, ""),
    "nhõng nhẽo": (-8, 1.8, 1.5, 0, 1.7, "vibrato=f=5.5:d=0.1"),
}
def _goi(cau, giong, nhip, cao, ra):
    async def f():
        for n in range(6):
            try: return await edge_tts.Communicate(cau, giong, rate=f"{nhip:+d}%", pitch=f"{cao:+d}Hz", proxy=os.environ.get("HTTPS_PROXY")).save(ra)
            except Exception:       # máy chủ hay ngắt: chờ rồi thử lại
                if n == 5: raise
                await asyncio.sleep(1.5 + 2 * n)
    asyncio.run(f())
def _loc(vao, ra, af): subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vao, "-af", af, "-ar", str(SR), "-ac", "1", ra], check=True)
def _doan(ai, cau, cx, d, i):
    giong, nhip, cao, nc = NEN[ai]; dn, dc, rong, to, keo, them = CAM_XUC[cx]; a, b, c = (os.path.join(d, f"{i}{x}") for x in ("a.mp3", "b.wav", "c.wav"))
    _goi(cau, giong, nhip + dn, cao, a); r = 2 ** (nc / 12); cat = "silenceremove=start_periods=1:start_threshold=-45dB,areverse"
    _loc(a, b, f"{cat},{cat},aresample={SR}" + (f",asetrate={int(SR * r)},aresample={SR},atempo={1.04 / r:.4f}" if nc else ""))
    s = parselmouth.Sound(b); T = s.xmax; san, tran = (120, 650) if ai == "G" else (75, 420)
    m = call(s, "To Manipulation", .01, san, tran); p = call(m, "Extract pitch tier"); n = call(p, "Get number of points")
    if n > 3:       # nới hoặc ép đường cao độ quanh mức trung bình của câu, giữ nguyên hình thanh điệu
        ts = [call(p, "Get time from index", k + 1) for k in range(n)]; f = np.array([call(p, "Get value at index", k + 1) for k in range(n)]); tam = np.median(np.log2(f)); g = 2 ** (tam + np.clip((np.log2(f) - tam) * rong, -.75, .75) + dc / 12)
        call(p, "Remove points between", 0, T)
        for t, v in zip(ts, g): call(p, "Add point", t, float(np.clip(v, san * .8, tran * 1.3)))
        call([m, p], "Replace pitch tier")
    if keo != 1 and T > .7:
        q = call("Create DurationTier", "q", 0, T); [call(q, "Add point", t, v) for t, v in ((0, 1), (T - .34, 1), (T - .24, keo), (T, keo))]; call([m, q], "Replace duration tier")
    call(m, "Get resynthesis (overlap-add)").save(c, "WAV"); o = os.path.join(d, f"{i}d.wav"); _loc(c, o, "loudnorm=I=-18:TP=-2" + ("," + them if them else "")); y = parselmouth.Sound(o).values[0]
    y = y / max(1e-6, np.sqrt(np.mean(y[np.abs(y) > .01] ** 2))) * .12 * 10 ** (to / 20); return y
# ghi chú viết tự do -> cảm xúc gần nhất. Xét từ trên xuống, khớp cụm nào trước thì lấy.
GAN_NGHIA = (("nhõng nhẽo", "nhõng nhẽo|năn nỉ|nũng nịu|làm nũng|mè nheo"), ("sốc", "sốc|hoảng|giật mình|hết hồn|ngạc nhiên|bất ngờ|la làng|hét"), ("giận", "giận|bực|tức|quát|cáu|gắt"),
    ("buồn", "buồn|khóc|thở dài|xìu|thất vọng|tủi|mệt"), ("tỉnh rụi", "tỉnh rụi|tỉnh bơ|nói ngang|nghi ngờ|liếc|mỉa|cà khịa|lạnh lùng|thì thầm|nói nhỏ"),
    ("phấn khích", "phấn khích|cười lớn|cười to|hào hứng|reo|háo hức|sung"), ("vui", "vui|cười|tươi|hí hửng|chọc"), ("thường", "thường|bình thường"))
def cam_xuc(ghi_chu):
    g = ghi_chu.strip().lower()
    return g if g in CAM_XUC else next((c for c, m in GAN_NGHIA if re.search(rf"(?<!\w)({m})(?!\w)", g)), None)
def tach(cau):
    """Trả [(cảm xúc, lời đọc)]. Mọi thứ trong [ ] là ghi chú diễn xuất, không bao giờ được đọc; ( ) và * * cũng vậy nếu là cảm xúc."""
    cau = re.sub(r"\(([^()]*)\)|\*([^*]+)\*", lambda m: f"[{m[1] or m[2]}]" if cam_xuc(m[1] or m[2] or "") and len((m[1] or m[2]).split()) <= 4 else m[0], cau); ds = []; cx = "thường"
    for x in re.split(r"(\[[^\]]*\])", cau):
        if x.startswith("[") and x.endswith("]"):
            c = cam_xuc(x[1:-1])
            if c: cx = c
            else: print(f"Ghi chú {x} chưa có kiểu giọng tương ứng, giữ kiểu [{cx}]; không đọc ghi chú này.")
        else:
            x = re.sub(r"[\[\]]", " ", x).strip()
            if re.search(r"\w", x): ds.append((cx, x))
    return ds
def loi_sach(cau): return re.sub(r"\s+([,.!?])", r"\1", " ".join(x for _, x in tach(cau)))      # dùng cho phụ đề
def thu(ai, cau, ra, nghi=.16):
    """Thu một câu. Ghi chú [cảm xúc] có tác dụng tới ghi chú kế tiếp."""
    ds = tach(cau)
    if not ds: raise ValueError("Câu chỉ có ghi chú, không có lời để đọc.")
    with tempfile.TemporaryDirectory() as d: K = [_doan(ai, c, x, d, i) for i, (x, c) in enumerate(ds)]
    y = np.concatenate([z for k in K for z in (k, np.zeros(int(nghi * SR)))][:-1]); y = np.tanh(y / .95) * .95
    w = np.int16(np.clip(y, -1, 1) * 32767); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", ra], input=w.tobytes(), check=True)
