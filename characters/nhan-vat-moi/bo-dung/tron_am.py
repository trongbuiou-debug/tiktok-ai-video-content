"""Trộn lời đọc, tiếng động thu thật (tieng-that/), tiếng nền và nhạc thành am.wav hai tai nghe. Dùng: tron_am.py THU_MUC
Lời luôn rõ nhất ở giữa; tiếng động đặt lệch trái phải theo chỗ của món đồ trên hình; nhạc rất nhỏ để tiếng động nổi lên."""
import json, os, subprocess, sys, wave
import numpy as np
D = sys.argv[1]; O = os.path.dirname(os.path.abspath(__file__)); GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); sys.path.insert(0, os.path.join(GOI, "scripts")); from am_thanh import lay as lay_cu
SR = 44100; TL = json.load(open(D + "/timeline.json")); n = int(TL["total"] * SR); _da = {}
def em(x, giay): w = int(giay * SR); c = np.cumsum(np.pad(x, (w // 2 + 1, w - w // 2))); return (c[w:] - c[:-w])[:len(x)] / w
def doc(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
def lay(k):
    if k not in _da:
        if k[0] == "~": _da[k] = lay_cu(k[1:])
        else:
            f = os.path.join(O, "tieng-that", k + ".wav")
            if not os.path.exists(f): sys.exit(f"Không có tiếng '{k}'. Xem tieng-that/NGUON.md")
            _da[k] = doc(f)
    return _da[k]
vo = np.zeros(n)
for i, ts in enumerate(TL["vo"]):
    for j, t0 in enumerate(ts): x = doc(f"{D}/vo/{i}_{j}.wav"); x *= .22 / (np.sqrt(em(x ** 2, .12).max()) + 1e-9); a = int(t0 * SR); b = min(n, a + len(x)); vo[a:b] += x[:b - a]
noi = np.clip(np.sqrt(np.maximum(em(vo ** 2, .1), 0)) / .08, 0, 1)
S = np.zeros((2, n))
for t0, k, to, le in TL["events"]:
    s = lay(k) * to; a = int(t0 * SR); b = min(n, a + len(s)); g = (le * .7 + 1) * np.pi / 4
    if b > a: S[0, a:b] += s[:b - a] * np.cos(g) * 1.414; S[1, a:b] += s[:b - a] * np.sin(g) * 1.414
NGHI, NOI, TRAN = .62, .30, .125                 # tiếng động so với lời: lúc nghỉ, lúc đang nói, mức trần
S *= NGHI + (NOI - NGHI) * np.clip(em(noi, .22) * 1.5, 0, 1); to_ = np.sqrt(np.maximum(em((S ** 2).mean(0), .10), 0)); S *= np.minimum(1, (TRAN - .055 * em(noi, .2)) / (to_ + 1e-9))
nen = np.zeros((2, n))
for a_, b_, k, to in TL.get("nen", []):
    x = lay(k); a, b = int(a_ * SR), min(n, int(b_ * SR)); L = b - a; m = np.minimum(1, np.minimum(np.arange(L), np.arange(L)[::-1]) / (.12 * SR))
    for c, le in ((0, 0), (1, len(x) // 3)): nen[c, a:b] += np.resize(np.roll(x, -le), L) * m * to * .075
nhac = doc(D + "/music.wav"); nhac = np.pad(nhac, (0, max(0, n - len(nhac))))[:n]; im_ = np.ones(n)
for a, b in TL.get("lang", []): im_[int(a * SR):int((b - .08) * SR)] = 0
keu = np.clip(np.sqrt(np.maximum(em((S ** 2).mean(0), .15), 0)) / .08, 0, 1); nhac = nhac * em(im_, .06) * .11 * (1 - .45 * noi) * (1 - .5 * keu)
y = np.tanh((vo + S + nen + nhac) * 1.25) / 1.25 * 1.1; m_ = S.mean(0); do = lambda x, m: 20 * np.log10(np.sqrt((x[m] ** 2).mean()) + 1e-9); co, kn = noi > .5, (noi < .1) & (em(np.abs(m_), .1) > .004)
T = [e[0] for e in TL["events"]]; loai = {e[1] for e in TL["events"]}; ho = max(b - a for a, b in zip([0] + T, T + [TL["total"]]))
print(f"Tiếng động nhỏ hơn lời: {do(vo, co) - do(m_, co):.0f} dB lúc nói (cần từ 12), {do(vo, co) - do(m_, kn):.0f} dB lúc nghỉ (cần từ 6). {len(T)} tiếng, {len(loai)} loại ({sum(k[0] != '~' for k in loai)} loại thu thật), hở lâu nhất {ho:.1f} giây")
with wave.open(D + "/am.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y.T, -1, 1) * 32767).astype(np.int16).tobytes())
