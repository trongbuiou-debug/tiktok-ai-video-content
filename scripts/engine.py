import os, math, random, json, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
for _f in ("ve_co_ban.py", "props2.py", "dien_xuat.py", "nen_viet.py", "props3.py", "giai_thich.py"):
    exec(open(os.path.join(GOI, "scripts", _f), encoding="utf-8").read())
from bear_d import bear

D = VD
SCRIPT = [[x[:2] for x in s] for s in json.load(open(f"{D}/script.json", encoding="utf-8"))]   # phần tử thứ ba {"doc", "kieu"} chỉ dành cho giọng đọc
TEN_RIENG = {(i, j): x[2]["ten"] for i, s in enumerate(json.load(open(f"{D}/script.json", encoding="utf-8"))) for j, x in enumerate(s) if len(x) > 2 and "ten" in x[2]}
DURS = json.load(open(f"{D}/durs.json"))
PAUSE, SCENE_TAIL = 0.16, 0.18
# canh.py có thể đặt trước dòng exec:
#   NGHI = {(cảnh, câu): giây chờ trước câu đó, (cảnh, "cuoi"): giây diễn thêm cuối cảnh}
#   CHUYEN = {cảnh: "cat"} hoặc {cảnh: ("lao", {"x": 360, "y": 800})}: kiểu chuyển VÀO cảnh đó
#   NHAC = {cảnh: "vui" | "cang" | "hung" | "im"}: nhạc đổi từ cảnh đó trở đi
#   NHIP: luôn để 1.0 (người dùng đã chốt giữ tốc độ 1x, không tua nhanh)
#   TIENG = [(cảnh, câu, mốc, "tên"[, độ to])]: rải hiệu ứng âm thanh, xem am_thanh.py
#   MEME = [(cảnh, câu, mốc, "dap" | "xam" | "chop"[, dài, cx, cy])]: đập zoom, đứng hình trắng đen, chớp trắng
#     mốc: số giây tính từ đầu câu, hoặc "cuoi" (hết câu), hoặc một chữ trong câu (đúng lúc nói chữ đó), hoặc ("cuoi", 0.2) để cộng trừ
#   AN_PHU_DE = {(cảnh, câu)}: giấu phụ đề câu đó, dùng khi chu_hook() đã hiện nguyên câu
NHIP = globals().get("NHIP", 1.0); TIENG = globals().get("TIENG", []); MEME = globals().get("MEME", []); AN_PHU_DE = globals().get("AN_PHU_DE", set())
CHOT = globals().get("CHOT", {})     # {(cảnh, câu): (giây dừng[, cx, cy])}: câu bật cười. Sau câu đó: dừng lại, zoom vô mặt (cx, cy) rồi giữ, phụ đề to vàng đứng yên, nhạc im
NGHI = dict(globals().get("NGHI", {})); CHUYEN = globals().get("CHUYEN", {}); NHAC = globals().get("NHAC", {0: "vui"})
for (i, j), (g, *_) in CHOT.items(): k = (i, j + 1) if j + 1 < len(DURS[i]) else (i, "cuoi"); NGHI[k] = NGHI.get(k, 0) + g
SENT, SC_START, SC_LEN = [], [], []
cur = 0.0
for i, ds in enumerate(DURS):
    SC_START.append(cur); rel = 0.0; lst = []
    for j, d in enumerate(ds):
        rel += NGHI.get((i, j), 0)
        lst.append((rel, d)); rel += d + PAUSE
    SENT.append(lst); L = rel - PAUSE + SCENE_TAIL + NGHI.get((i, "cuoi"), 0) + (0.4 if i == len(DURS) - 1 else 0)
    SC_LEN.append(L); cur += L
TOTAL = cur + 0.5
VO_TIMES = [[SC_START[i] + s for s, _ in SENT[i]] for i in range(len(SENT))]

# talk envelopes per speaker at FPS
NF = int(TOTAL * FPS) + 2
TALK = {k: np.zeros(NF) for k in "BMA"}
for i, sc in enumerate(SCRIPT):
    for j, (who, _) in enumerate(sc):
        with wave.open(f"{D}/vo/{i}_{j}.wav") as w:
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.0; sr = w.getframerate()
        hop = sr // FPS
        rms = np.array([np.sqrt(np.mean(x[k:k + hop] ** 2)) for k in range(0, len(x) - hop, hop)])
        rms = np.clip(rms / (np.percentile(rms, 90) + 1e-6), 0, 1)
        st = int((SC_START[i] + SENT[i][j][0]) * FPS)
        n = min(len(rms), NF - st); TALK[who][st:st + n] = np.maximum(TALK[who][st:st + n], rms[:n])
for k in TALK:  # smooth
    TALK[k] = np.convolve(TALK[k], np.ones(3) / 3, "same")

def speaking(who, gt):
    f = int(gt * FPS)
    return float(TALK[who][f]) if 0 <= f < NF else 0.0

EVENTS = {}
GT = 0.0; CUR_SC = 0
def ev(key, kind, at=None, to=1.0):
    k = (CUR_SC, key)
    if k not in EVENTS: EVENTS[k] = ((GT if at is None else at), kind, to)
def once(key, kind, t, t0, to=1.0):      # phát một lần khi tới giây t0 của cảnh
    if t >= t0: ev(key, kind, GT - t + t0, to)
_label = label
_small_caption = small_caption
def small_caption(im, *a, **k):
    if not dang_chot(GT): _small_caption(im, *a, **k)
def label(im, text, cx, cy, col, t, size=46, rot=-3, txtcol=None, delay=0):
    if dang_chot(GT): return             # nhường chỗ cho phụ đề to của câu bật cười
    if t >= delay: ev("L" + text, "phich" if col in (C["red"], C["orange"]) else "pop", GT - (t - delay), 0.8)
    # nhãn co lại biến mất ngay trước khi hết cảnh, cho cảnh mới vô sạch
    con = SC_LEN[CUR_SC] - (GT - SC_START[CUR_SC])
    if CHUYEN and CUR_SC < len(SC_LEN) - 1 and con < 0.16:
        t = delay + 0.35 * max(0.0, con / 0.16) * 0.45 if con > 0 else delay - 1
    _label(im, text, cx, cy, col, t, size, rot, txtcol, delay)

# ---------- ảnh sản phẩm thật (tải bằng tai-anh-san-pham.py, để trong THU_MUC_VIDEO/anh) ----------
_sp = {}
def anh_sp(ten, cao, cat=None, vien=7, bo=0):
    """Ảnh thật cao `cao` điểm, có viền trắng kiểu miếng dán. cat: [(x, y), ...] đa giác trên ảnh gốc để tách riêng món hàng, hoặc ("tron", x, y, r).
    Tọa độ lấy theo ảnh gốc: phóng ảnh lên kèm lưới số rồi đọc mép món hàng.
    bo: bán kính bo góc khi dùng nguyên tấm."""
    k = (ten, int(cao), str(cat), vien)
    if k not in _sp:
        a = Image.open(f"{D}/anh/{ten}").convert("RGBA"); q = 3; m = Image.new("L", (a.width * q, a.height * q), 0); d = ImageDraw.Draw(m)
        if cat and cat[0] == "tron":                    # ("tron", x, y, r[, r trong]): món hình tròn; có r trong thì lòng kính trong suốt
            _, x, y, r, *tr = cat; d.ellipse([v * q for v in (x - r, y - r, x + r, y + r)], fill=255)
            if tr: r = tr[0]; d.ellipse([v * q for v in (x - r, y - r, x + r, y + r)], fill=70)
        elif cat: d.polygon([(x * q, y * q) for x, y in cat], fill=255)
        else: d.rounded_rectangle((0, 0, a.width * q, a.height * q), bo * q, fill=255)
        m = m.resize(a.size, Image.LANCZOS); a.putalpha(m); a = a.crop(m.getbbox()); s = cao / a.height; a = a.resize((max(1, int(a.width * s)), int(cao)), Image.LANCZOS)
        e_ = vien + 4; n = Image.new("RGBA", (a.width + 2 * e_, a.height + 2 * e_), (0, 0, 0, 0)); n.paste(a, (e_, e_))
        if vien:
            al = n.getchannel("A"); rong = al.filter(ImageFilter.MaxFilter(2 * vien + 1)).filter(ImageFilter.GaussianBlur(1)); toi = al.filter(ImageFilter.MaxFilter(2 * vien + 7)).filter(ImageFilter.GaussianBlur(1))
            l = Image.new("RGBA", n.size, C["ink"] + (255,)); l.putalpha(toi); w_ = Image.new("RGBA", n.size, (255, 255, 255, 255)); w_.putalpha(rong); l.alpha_composite(w_); l.alpha_composite(n); n = l
        _sp[k] = n
    return _sp[k]
def dan_sp(im, L, x, y, rot=0.0, k=1.0):
    """Dán ảnh sản phẩm, tâm tại (x, y)."""
    if k <= .03: return
    if k != 1: L = L.resize((max(1, int(L.width * k)), max(1, int(L.height * k))), Image.BILINEAR)
    if rot: L = L.rotate(-rot, resample=Image.BICUBIC, expand=True)
    dan(im, L, int(x - L.width / 2), int(y - L.height / 2))

# ---------- captions ----------
def words_timing(text, dur):
    ws = text.split(); wts = [len(w) + 2 + (4 if w[-1] in ",.?!:" else 0) for w in ws]
    tot = sum(wts); out = []; acc = 0
    for w_, wt in zip(ws, wts):
        out.append((w_, acc / tot * dur, (acc + wt) / tot * dur)); acc += wt
    return out
def chunks(wt):
    res, curc, ln = [], [], 0
    for w_ in wt:
        if curc and (ln + len(w_[0]) > 34 or curc[-1][0][-1] in ".?!"):
            res.append(curc); curc, ln = [], 0
        curc.append(w_); ln += len(w_[0]) + 1
    if curc: res.append(curc)
    return res
def moc(i, j, m):
    """Đổi mốc (xem đầu file) ra giây gốc của cả phim."""
    if isinstance(m, tuple): return moc(i, j, m[0]) + m[1]
    a, d = SENT[i][j]; a += SC_START[i]
    if m == "cuoi": return a + d
    if isinstance(m, str):
        sach = lambda w_: w_.lower().strip(",.?!:")
        for w_, x, _ in words_timing(SCRIPT[i][j][1], d):
            if sach(w_) == sach(m): return a + x
        sys.exit(f"Cảnh {i} câu {j} không có chữ '{m}'.")
    return a + m
def luc(j, m): return moc(CUR_SC, j, m) - SC_START[CUR_SC]   # như moc() nhưng tính theo giây trong cảnh đang vẽ
MEME_GT = [(moc(i, j, m), k, (tuple(x) + (None,) * 3)[:3]) for i, j, m, k, *x in MEME]
CHOT_GT = [(moc(i, j, "cuoi") - .12, moc(i, j, "cuoi") + x[0], (tuple(x[1:]) + (None, None))[:2], i) for (i, j), x in CHOT.items()]
def dang_chot(gt): return next((c for c in CHOT_GT if c[0] <= gt < c[1]), None)
def ve_meme(im, gt):
    c = dang_chot(gt)
    if c and c[3] == CUR_SC:
        cx, cy = c[2][0] or W / 2, c[2][1] or H * .7
        if CUR_SC in KHUNG_LON: cx, cy = ra_man(cx, cy)
        u = gt - c[0]; im = may_quay(im, 1 + .34 * ease_out_back(u / .22) + .05 * u, cx, cy + 90, rung(gt, c[0] + .04, .3, 16))
    for a, k, (dai, cx, cy) in MEME_GT:
        dai = dai or {"dap": .45, "xam": .9, "chop": .25}[k]; u = (gt - a) / dai
        if not 0 <= u < 1: continue
        cx, cy = cx or W / 2, cy or H * .62
        if CUR_SC in KHUNG_LON: cx, cy = ra_man(cx, cy)
        if k == "dap": im = may_quay(im, 1 + .38 * (1 - u) ** 2, cx, cy, rung(gt, a, dai, 26))
        elif k == "xam": im = may_quay(im, 1.04 + .13 * u, cx, cy).convert("L").convert("RGBA")
        else: im = im.copy(); im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(255 * (1 - u)))))
    return im
CHO_HOOK = []
def chu_hook(im, dong, t, y=215, t0=0.0, cao=96):
    """Chữ hook to đùng, có ngay từ khung hình đầu tiên. dong: [("MÔI NHƯ GIẤY NHÁM", C["white"]), ("MÀ ĐÒI HÔN AI?", C["yellow"])]
    Chữ được vẽ sau hiệu ứng MEME nên không bị zoom cắt mất hay mất màu."""
    if t >= t0: CHO_HOOK.append((dong, t, y, t0, cao))
def ve_hook(im):
    d = ImageDraw.Draw(im)
    for dong, t, y, t0, cao in CHO_HOOK:
        k = 1 + (.3 * max(0, 1 - (t - t0) / .13) if t0 > 0 else 0)     # khung đầu tiên phải đọc được ngay vì là ảnh bìa
        for n, (chu, mau) in enumerate(dong):
            c = cao
            while font(c).getbbox(chu)[2] > 640: c -= 2
            d.text((W / 2 + 4 * math.sin(t * 31 + n), y + n * cao * 1.02), chu, font=font(int(c * k)), fill=mau, stroke_width=int(11 * k), stroke_fill=(20, 12, 24), anchor="mm")
CAPS = []
for i, sc in enumerate(SCRIPT):
    for j, (who, text) in enumerate(sc):
        if (i, j) in AN_PHU_DE: continue
        ten = TEN_RIENG.get((i, j))      # script.json: {"ten": "Màn hình"} đổi tên người nói riêng câu đó
        st, d = SENT[i][j]; base = SC_START[i] + st
        for ch in chunks(words_timing(text, d)):
            CAPS.append((base + ch[0][1], base + ch[-1][2], (who, ten), [(w_, base + a, base + b) for w_, a, b in ch]))
for (i, j), x in CHOT.items():      # lúc dừng: hiện trọn câu bật cười, câu dài thì chỉ vế cuối
    if (i, j) in AN_PHU_DE: continue
    c = SCRIPT[i][j][1]; b = moc(i, j, "cuoi")
    if len(c) > 48: c = [y for y in c.replace("?", "?|").replace("!", "!|").replace(".", ".|").split("|") if y.strip()][-1].strip()
    CAPS.append((b - .07, b + x[0] - .3, (SCRIPT[i][j][0], TEN_RIENG.get((i, j))), [(w_, b, b) for w_ in c.split()]))
fcap34, fcap46 = font(34, FONT2), font(42, FONT2); fname = font(26)
def draw_caption(im, gt):
    cur = None
    for a, b, who, ws in CAPS:
        if a - 0.05 <= gt < b + 0.3: cur = (who, ws)
    if not cur: return
    (who, ten), ws = cur; to = dang_chot(gt); fcap = fcap46 if to else fcap34; h = 34 if to else 26
    lines, ln, acc = [], [], 0
    for w_ in ws:
        if ln and acc + len(w_[0]) > (23 if to else 20): lines.append(ln); ln, acc = [], 0
        ln.append(w_); acc += len(w_[0]) + 1
    lines.append(ln)
    d = ImageDraw.Draw(im); y = 198 + (8 if to else 0)      # bắt đầu dưới ô tìm kiếm của TikTok
    tagcol = {"B": (226, 60, 70), "M": (50, 140, 90), "A": (140, 80, 170)}[who]
    name = ten or {"B": "Bông", "M": "Mít", "A": globals().get("TEN_PHU", "Má")}[who]
    rn = max(50, fname.getbbox(name)[2] / 2 + 14); d.rounded_rectangle((W / 2 - rn, 139, W / 2 + rn, 171), 10, fill=tagcol, outline=(255, 255, 255), width=2)
    d.text((W / 2, 155), name, font=fname, fill=(255, 255, 255), anchor="mm")
    for ln in lines:
        txt = " ".join(w_[0] for w_ in ln); tw = fcap.getbbox(txt)[2]
        x = W / 2 - tw / 2
        d.rounded_rectangle((x - 16, y - h, x + tw + 16, y + h), 12, fill=(20, 30, 60) if not to else (150, 20, 40), outline=tagcol, width=3)
        for w_, a, b in ln:
            col = (255, 214, 64) if to or a <= gt < b + 0.05 else (255, 255, 255)
            d.text((x, y), w_, font=fcap, fill=col, anchor="lm"); x += fcap.getbbox(w_ + " ")[2]
        y += 2 * h + 6

def B(im, x, y, size, t, mood="happy", arms=(12, 12), face=0.3, hop=0.0, held=None, **kw):
    return bear(im, "B", x, y, size, t, mood, speaking("B", GT), arms, face, hop, held, **kw)
def M(im, x, y, size, t, mood="happy", arms=(12, 12), face=-0.3, hop=0.0, held=None, **kw):
    return bear(im, "M", x, y, size, t, mood, speaking("M", GT), arms, face, hop, held, **kw)
def A(im, x, y, size, t, mood="happy", arms=(12, 12), face=0.0, hop=0.0, held=None, **kw):
    return bear(im, "A", x, y, size, t, mood, speaking("A", GT), arms, face, hop, held, **kw)

def wave_arm(t, base=100, amp=25, sp=6): return base + amp * math.sin(t * sp)
def hopk(t, t0, dur=0.45):
    x = (t - t0) / dur
    return math.sin(math.pi * x) if 0 <= x <= 1 else 0.0
def ramp(t, t0, dur=0.35):
    return ease((t - t0) / dur)

def hold_cloth(d, hx, hy, k):
    s = k
    d.rounded_rectangle((hx - 32 * s, hy - 10 * s, hx + 32 * s, hy + 34 * s), int(8 * s), fill=(120, 180, 240), outline=(70, 48, 40), width=int(3 * s))
def hold_bottle(d, hx, hy, k):
    s = k
    d.rounded_rectangle((hx - 26 * s, hy - 90 * s, hx + 26 * s, hy + 10 * s), int(12 * s), fill=(230, 150, 40), outline=(70, 48, 40), width=int(3 * s))
    d.rounded_rectangle((hx - 9 * s, hy - 112 * s, hx + 9 * s, hy - 88 * s), int(3 * s), fill=(255, 140, 30), outline=(70, 48, 40), width=int(3 * s))
    d.rounded_rectangle((hx - 18 * s, hy - 70 * s, hx + 18 * s, hy - 20 * s), int(4 * s), fill=(255, 248, 230))
def hold_phone(d, hx, hy, k):
    s = k
    d.rounded_rectangle((hx - 30 * s, hy - 110 * s, hx + 30 * s, hy + 6 * s), int(8 * s), fill=(30, 30, 40), outline=(70, 48, 40), width=int(3 * s))
    d.rectangle((hx - 24 * s, hy - 100 * s, hx + 24 * s, hy - 4 * s), fill=(255, 255, 255))
    d.rectangle((hx - 20 * s, hy - 30 * s, hx + 20 * s, hy - 12 * s), fill=(230, 50, 60))


# ---------- scene runner ----------
TR = 0.32
def render_scene(i, t):
    global CUR_SC
    CUR_SC = i; im = SC[i](t, [s for s, _ in SENT[i]])
    if im.size == (KW, KH): im = im.resize((W, H), Image.BILINEAR, reducing_gap=None); KHUNG_LON.add(i)
    return im
KHUNG_LON = set()

def frame(gt):
    global GT, CUR_SC
    GT = gt; CHO_HOOK.clear()
    i = max(k for k in range(len(SC)) if SC_START[k] <= gt) if gt >= 0 else 0
    t = gt - SC_START[i]
    im = render_scene(i, t)
    c = CHUYEN.get(i, None if i in globals().get("SAME_BG", ()) else "truot")
    if i > 0 and c:
        ten, kw = (c, {}) if isinstance(c, str) else c
        fn, dai, tieng = CC[ten]
        if t < dai:
            if tieng: ev("tr", tieng, SC_START[i])
            # cảnh cũ vẫn diễn tiếp trong lúc chuyển
            prev = im if ten == "cat" else render_scene(i - 1, SC_LEN[i - 1] + t)
            if i in KHUNG_LON and "x" in kw: a_, b_ = ra_man(kw["x"], kw["y"]); kw = {**kw, "x": a_, "y": b_}
            im = fn(prev.convert("RGBA"), im.convert("RGBA"), t / dai, **kw); CUR_SC = i
    im = ve_meme(im.convert("RGBA"), gt); ve_hook(im); draw_caption(im, gt)
    return im.convert("RGB")

def _ma_hoa(ra, f0, f1):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-threads", "1", ra], stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(frame(f / FPS * NHIP).tobytes())
    p.stdin.close()
    if p.wait(): sys.exit("ffmpeg lỗi khi ghi hình.")

def ve_vung_che(im):
    """Phủ mờ những vùng TikTok sẽ che, để soi nhân vật và chữ có bị đè không."""
    im = im.convert("RGBA"); l = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    for x in (0, 686): d.rectangle((x, 0, x + 34, H), fill=(0, 0, 0, 200))
    for ten, o in VUNG_CHE.items(): d.rectangle(o, fill=(230, 30, 60, 110), outline=(255, 255, 255, 255), width=2)
    im.alpha_composite(l); return im.convert("RGB")
def run():
    """canh.py - 3,20,35 : xuất ảnh tĩnh.  canh.py hinh.mp4 : dựng cả phim, chia cho nhiều nhân CPU."""
    if len(sys.argv) == 3:
        for spec in sys.argv[2].split(","):
            gt = float(spec); a = frame(gt * NHIP); (ve_vung_che(a) if os.environ.get("CHE") else a).save(f"{D}/st_{gt:06.2f}.jpg", quality=85)
        return
    n = int(TOTAL / NHIP * FPS); ra = sys.argv[1]
    if len(sys.argv) == 4:   # tiến trình con: canh.py phan.mp4 a:b phan
        a, b = map(int, sys.argv[2].split(":")); _ma_hoa(ra, a, b)
        json.dump([[repr(k), *v] for k, v in EVENTS.items()], open(ra + ".json", "w")); return
    nhan = max(1, min(8, os.cpu_count() or 1)); buoc = 90      # chia khúc ngắn để các nhân bận đều
    khuc = [(a, min(n, a + buoc)) for a in range(0, n, buoc)]; cho = list(enumerate(khuc)); chay = []
    while cho or chay:
        while cho and len(chay) < nhan:
            k, (a, b) = cho.pop(0)
            chay.append(subprocess.Popen([sys.executable, os.path.join(D, "canh.py"), f"{D}/phan_{k:03d}.mp4", f"{a}:{b}", "phan"]))
        chay[0].wait()
        for p in [p for p in chay if p.poll() is not None]:
            chay.remove(p)
            if p.returncode:
                for q in chay: q.terminate()
                sys.exit("Lỗi khi vẽ hình, xem thông báo phía trên.")
    gop = {}
    for k in range(len(khuc)):
        for key, at, kind, to in json.load(open(f"{D}/phan_{k:03d}.mp4.json")):
            if key not in gop or at < gop[key][0]: gop[key] = (at, kind, to)
    with open(f"{D}/phan.txt", "w") as f: f.writelines(f"file 'phan_{k:03d}.mp4'\n" for k in range(len(khuc)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", f"{D}/phan.txt", "-c", "copy", ra], check=True)
    for k in range(len(khuc)): os.remove(f"{D}/phan_{k:03d}.mp4"); os.remove(f"{D}/phan_{k:03d}.mp4.json")
    os.remove(f"{D}/phan.txt")
    ds = list(gop.values()) + [(moc(i, j, m), kind, x[0] if x else 1.0) for i, j, m, kind, *x in TIENG]
    json.dump({"total": n / FPS, "nhip": NHIP, "vo": [[x / NHIP for x in v] for v in VO_TIMES], "events": sorted([max(0, a / NHIP), k, to] for a, k, to in ds),
               "lang": [[a / NHIP, b / NHIP] for a, b, *_ in CHOT_GT], "nhac": [[SC_START[i] / NHIP, m] for i, m in sorted(NHAC.items())]}, open(f"{D}/timeline.json", "w"))
    print(f"dài {n / FPS:.1f}s, {len(ds)} hiệu ứng, {len({k for _, k, _ in ds})} loại")
