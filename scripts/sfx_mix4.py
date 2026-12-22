"""Trộn giọng đọc, hiệu ứng âm thanh và nhạc nền thành am.wav. Dùng: sfx_mix4.py THU_MUC"""
import json, subprocess, sys, wave
import numpy as np
from am_thanh import SR, lay
D = sys.argv[1]; TL = json.load(open(D + "/timeline.json")); n = int(TL["total"] * SR); nhip = TL.get("nhip", 1)
def em(x, giay):                       # trung bình trượt
    w = int(giay * SR); c = np.cumsum(np.pad(x, (w // 2 + 1, w - w // 2))); return (c[w:] - c[:-w])[:len(x)] / w
def doc(f, loc="anull"):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-af", loc, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
vo = np.zeros(n)
for i, ts in enumerate(TL["vo"]):
    for j, t0 in enumerate(ts):
        x = doc(f"{D}/vo/{i}_{j}.wav", f"atempo={nhip}")          # nói nhanh hơn mà không bị chói giọng
        x *= .22 / (np.sqrt(em(x ** 2, .12).max()) + 1e-9)         # câu nào cũng to ngang nhau
        a = int(t0 * SR); b = min(n, a + len(x)); vo[a:b] += x[:b - a]
noi = np.clip(np.sqrt(np.maximum(em(vo ** 2, .1), 0)) / .08, 0, 1)
sfx = np.zeros(n); truoc = {}
for t0, k, to in TL["events"]:
    if t0 - truoc.get(k, -9) < (.5 if k in ("drip", "hihi") else .06): continue
    truoc[k] = t0; s = lay(k) * to; a = int(t0 * SR); b = min(n, a + len(s)); sfx[a:b] += s[:max(0, b - a)]
# Lời thoại luôn là chính. Mỗi mức dưới đây là độ to của hiệu ứng so với giọng nói (1 là ngang giọng).
LUC_NGHI, LUC_NOI, TRAN = .42, .22, .105                             # lúc im lặng, lúc có người nói, mức trần (giọng nói là .22)
nen_noi = np.clip(em(noi, .25) * 1.6, 0, 1)                         # nhỏ dần trước khi có tiếng nói, không giật cục
sfx *= LUC_NGHI + (LUC_NOI - LUC_NGHI) * nen_noi
to_ = np.sqrt(np.maximum(em(sfx ** 2, .12), 0)); sfx *= np.minimum(1, TRAN / (to_ + 1e-9))   # chặn cú đập nào vọt lên
nhac = doc(D + "/music.wav"); nhac = np.pad(nhac, (0, max(0, n - len(nhac))))[:n]
im_ = np.ones(n)                                                    # nhạc im phăng phắc sau câu bật cười
for a, b in TL.get("lang", []): im_[int(a * SR):int((b - .08) * SR)] = 0
nhac *= em(im_, .06)
keu = np.clip(np.sqrt(np.maximum(em(sfx ** 2, .15), 0)) / .1, 0, 1)
y = vo + sfx + nhac * .17 * (1 - .45 * noi) * (1 - .6 * keu)
y = np.tanh(y * 1.25) / 1.25 * 1.1
do = lambda x, m: 20 * np.log10(np.sqrt((x[m] ** 2).mean()) + 1e-9)
co, kn = noi > .5, (noi < .1) & (np.abs(em(np.abs(sfx), .1)) > .004)
print(f"Hiệu ứng nhỏ hơn lời thoại: {do(vo, co) - do(sfx, co):.0f} dB lúc đang nói (cần từ 12), {do(vo, co) - do(sfx, kn):.0f} dB lúc nghỉ (cần từ 6)")
with wave.open(D + "/am.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
