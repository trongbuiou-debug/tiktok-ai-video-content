"""Son dưỡng vitamin E, bản hook cà khịa: môi như giấy nhám mà đòi hôn ai."""
import os
GOI = os.environ["GOI_SKILL"]; VD = os.environ["THU_MUC_VIDEO"]
NGHI = {(0, 1): .45, (1, 1): .75, (1, "cuoi"): .95, (2, "cuoi"): .75, (3, 1): .7, (3, 2): .45, (4, 0): .1, (5, 1): .85, (5, "cuoi"): .8, (6, 2): .25, (7, 1): .2, (7, 2): 1.3, (7, "cuoi"): 1.2, (8, "cuoi"): .5}
CHUYEN = {1: "cat", 2: ("lao", {"x": 480, "y": 850}), 3: ("tron", {"x": 360, "y": 800}), 4: "lia", 5: ("lao", {"x": 520, "y": 800}), 6: "cat", 7: ("tron", {"x": 360, "y": 760}), 8: "cat"}
NHAC = {0: "bua", 2: "cang", 4: "hung", 6: "bua", 8: "vui"}
AN_PHU_DE = {(0, 0)}
MEME = [(0, 0, ("cuoi", .03), "dap", .45, 360, 860), (1, 1, ("cuoi", .1), "xam", .95, 505, 930), (2, 1, ("cuoi", .05), "dap", .5, 360, 900), (4, 2, "sắt", "dap", .35, 300, 900),
        (6, 2, "đầu", "dap", .4, 540, 930), (7, 2, ("cuoi", .15), "xam", 1.1, 420, 700)]
TIENG = [(0, 0, 0, "chut"), (0, 0, "đòi", "phich"), (0, 0, ("cuoi", .03), "boom"), (0, 1, 0, "dung_dia", .8), (0, 1, "cuoi", "quac"),
         (1, 0, "Liếm", "huyt_len"), (1, 1, "ba", "huyt_xuong"), (1, 1, ("cuoi", .1), "g_que"), (1, 1, ("cuoi", .1), "bum", .8),
         (2, 0, 0, "ruc", .7), (2, 1, ("cuoi", .05), "dun_dun"),
         (3, 1, -1.2, "don"), (3, 1, -.12, "gay"), (3, 1, -.08, "boom"), (3, 2, "lẹ", "bao_dong", .7),
         (4, 0, 0, "dum"), (4, 1, 0, "nghi"), (4, 2, "sắt", "keng"), (4, 2, "nam", "thien_than"),
         (5, 0, 0, "vut"), (5, 1, -.8, "g_cuu_tui"), (5, 1, "cưng", "lap_lanh"), (5, 1, "cuoi", "thang"),
         (6, 1, 0, "boing"), (6, 1, "Ăn", "slurp"), (6, 2, "đầu", "bonk", 1.2), (6, 2, "đi", "ding"),
         (7, 0, "Một", "trong_don", .7), (7, 2, -.85, "chup"), (7, 2, -.8, "vo", .7), (7, 2, ("cuoi", .15), "boom"), (7, 2, ("cuoi", .25), "g_het_cuu"),
         (8, 0, 0, "tada", .8), (8, 1, "giấy", "bup"), (8, 1, "cuoi", "boom", .9), (8, 1, ("cuoi", .15), "g_cuoi", .8)]
exec(open(os.path.join(GOI, "scripts", "engine.py"), encoding="utf-8").read())
INK5 = C["ink"]
def nen_phong(tuong=(255, 226, 178), tuong2=(238, 200, 160), san=(178, 122, 86), do=None):
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        u = y / H; d.line((0, y, W, y), fill=tuple(int(a + (b - a) * u) for a, b in zip(tuong, tuong2)))
    for x in range(30, W, 90): d.line((x, 0, x, 930), fill=tuple(max(0, c - 10) for c in tuong), width=10)
    d.rectangle((0, 930, W, H), fill=san); d.rectangle((0, 916, W, 936), fill=(255, 246, 228), outline=INK5, width=4)
    for k in range(5): d.line((0, 990 + k * 66, W, 990 + k * 66), fill=tuple(int(c * .9) for c in san), width=4)
    if do: do(d)
    return im
def vong(im, ve, x, y, r, t, t0):
    """Khung tròn nhỏ hiện một chỗ khác. ve(L) vẽ lên ảnh 400x400."""
    k = ease_out_back((t - t0) / 0.35)
    if k < 0.05: return
    n = 400; L = Image.new("RGBA", (n, n), (255, 220, 160, 255)); ve(L)
    m = Image.new("L", (n, n), 0); ImageDraw.Draw(m).ellipse((6, 6, n - 6, n - 6), fill=255); L.putalpha(m)
    ImageDraw.Draw(L).ellipse((4, 4, n - 4, n - 4), outline=INK5, width=12)
    s = max(1, int(2 * r * k)); L = L.resize((s, s), Image.BILINEAR); dan(im, L, int(x - s / 2), int(y - s / 2))
def loe(im, t, t0, dur=0.35):
    k = 1 - (t - t0) / dur
    if 0 < k <= 1: im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(255 * k))))
KHO, MEM, NUT = (222, 160, 146), (240, 112, 126), (150, 62, 62)

def _do(d):   # góc chụp hình: phông treo, đèn
    d.rounded_rectangle((110, 330, 610, 960), 10, fill=(150, 205, 215), outline=INK5, width=6); d.rectangle((90, 312, 630, 340), fill=C["wood"], outline=INK5, width=5)
    for k in range(7): x = 150 + k * 70; d.ellipse((x - 7, 420 + (k % 2) * 90, x + 7, 434 + (k % 2) * 90), fill=(210, 238, 240))
    d.line((52, 520, 52, 960), fill=INK5, width=10); d.polygon([(10, 420), (110, 390), (110, 530), (10, 540)], fill=(255, 246, 200), outline=INK5)
_n = {}
def phong():
    if "p" not in _n: _n["p"] = nen_phong((255, 214, 200), (236, 184, 176), (170, 116, 96), _do)
    return _n["p"].copy().convert("RGBA")

def moi(im, x, y, size, mau=KHO, nut=1.0, bong=0.0, turn=0, noi=0.0, luoi=0.0, t=0.0):
    """Đôi môi đắp lên mặt Mít (x, y là chân gấu)."""
    s = size / 300 * 1.056; cx, cy = x + turn * 9 * s, y - 160 * s; d = ImageDraw.Draw(im); o = 12 * noi * s; w = 40 * s
    d.ellipse((cx - w * .8, cy - 8 * s, cx + w * .8, cy + 10 * s + o), fill=(130, 40, 50))
    d.polygon([(cx - w, cy), (cx - w * .4, cy - 17 * s), (cx, cy - 10 * s), (cx + w * .4, cy - 17 * s), (cx + w, cy), (cx, cy + 3 * s)], fill=mau, outline=INK5, width=max(3, int(3 * s)))
    d.chord((cx - w, cy - 17 * s + o, cx + w, cy + 21 * s + o), 0, 180, fill=mau, outline=INK5, width=max(3, int(3 * s)))
    for k in range(int(5 * nut)):
        X = cx + (k - 2) * 14 * s; d.line((X, cy + 5 * s + o, X + 4 * s, cy + 11 * s + o, X - 1 * s, cy + 17 * s + o), fill=NUT, width=max(2, int(3 * s)))
    if bong > 0: d.arc((cx - w * .7, cy + o, cx + w * .3, cy + 15 * s + o), 60, 160, fill=(255, 235, 240), width=int(5 * s)); sparkle(d, cx + w * .9, cy - 16 * s, 20 * s * bong * abs(math.sin(t * 5)))
    if luoi > 0:
        X = cx + w * .75 * math.sin(t * 11); d.rounded_rectangle((X - 13 * s, cy + o, X + 13 * s, cy + (14 + 26 * luoi) * s + o), int(13 * s), fill=(255, 128, 150), outline=INK5, width=max(3, int(3 * s)))

def son(im, x, y, s=1.0, nghieng=0.0, mo=1.0, chu=True):
    """Thỏi son minh họa. (x, y) là giữa thân; mo: thỏi son nhô lên."""
    n = int(620 * s); L = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(L); o = n / 2; lw = max(3, int(6 * s)); P = lambda a, b: (o + a * s, o + b * s)
    if mo > 0.05: h = 100 * mo; d.rounded_rectangle((*P(-38, -80 - h), *P(38, -60)), int(30 * s), fill=(255, 158, 170), outline=INK5, width=lw); d.line((*P(-18, -52 - h + 20 * (1 - mo)), *P(-18, -92)), fill=(255, 225, 230), width=int(9 * s))
    d.rounded_rectangle((*P(-50, -92), *P(50, -52)), int(8 * s), fill=(255, 236, 200), outline=INK5, width=lw)
    d.rounded_rectangle((*P(-60, -58), *P(60, 170)), int(20 * s), fill=(255, 120, 140), outline=INK5, width=lw)
    d.rounded_rectangle((*P(-46, -22), *P(46, 128)), int(12 * s), fill=(255, 250, 240))
    if chu: d.text(P(0, 6), "SON", font=font(max(8, int(32 * s))), fill=C["red"], anchor="mm"); d.text(P(0, 38), "DƯỠNG", font=font(max(8, int(25 * s))), fill=C["red"], anchor="mm"); d.text(P(0, 88), "vitamin E", font=font(max(8, int(20 * s))), fill=(200, 130, 30), anchor="mm")
    if nghieng: L = L.rotate(-nghieng, resample=Image.BICUBIC)
    dan(im, L, int(x - o), int(y - o))

def dau(d, x, y, r):   # trái dâu
    d.polygon([(x - r, y - r * .5), (x + r, y - r * .5), (x + r * .55, y + r * .6), (x, y + r * 1.15), (x - r * .55, y + r * .6)], fill=(236, 60, 76), outline=INK5, width=5); d.ellipse((x - r * 1.02, y - r * .85, x + r * 1.02, y + r * .35), fill=(236, 60, 76))
    for a, b in ((-.5, -.1), (0, .05), (.5, -.1), (-.25, .5), (.27, .5)): d.ellipse((x + a * r - 4, y + b * r - 6, x + a * r + 4, y + b * r + 6), fill=(255, 226, 120))
    for a in (-.6, 0, .6): d.polygon([(x, y - r * .5), (x + a * r - r * .25, y - r * 1.1), (x + a * r + r * .3, y - r * .55)], fill=(70, 180, 90), outline=INK5)
def mat(d, x, y, r):   # hũ mật ong
    d.rounded_rectangle((x - r, y - r * .7, x + r, y + r), int(r * .35), fill=(255, 184, 50), outline=INK5, width=5); d.rounded_rectangle((x - r * 1.05, y - r, x + r * 1.05, y - r * .6), 9, fill=C["wood"], outline=INK5, width=5); d.text((x, y + r * .2), "MẬT", font=font(int(r * .62)), fill=(130, 70, 20), anchor="mm")

def moi_to(im, mau, nut, bong=0.0, ho=0.0):
    """Cận cảnh đôi môi to gần hết màn hình."""
    d = ImageDraw.Draw(im); d.rectangle((0, 0, W, H), fill=(204, 148, 104))
    for sx in (-1, 1): d.ellipse((360 + sx * 420 - 200, 560, 360 + sx * 420 + 200, 860), fill=(226, 142, 104))
    d.ellipse((290, 440, 430, 530), fill=INK5); d.ellipse((318, 452, 352, 474), fill=(130, 100, 96))
    d.ellipse((70, 800, 650, 940 + ho), fill=(120, 36, 48))
    d.polygon([(30, 870), (120, 740), (250, 670), (360, 716), (470, 670), (600, 740), (690, 870), (520, 856), (360, 868), (200, 856)], fill=mau); d.line([(30, 870), (120, 740), (250, 670), (360, 716), (470, 670), (600, 740), (690, 870), (520, 856), (360, 868), (200, 856), (30, 870)], fill=INK5, width=9, joint="curve")
    y = 880 + ho; d.chord((30, y - 190, 690, y + 190), 0, 180, fill=mau, outline=INK5, width=9); d.ellipse((90, y - 34, 630, y + 34), fill=(120, 36, 48)) if ho else None
    for k in range(9):
        if k / 9 >= nut: break
        X = 130 + ((k * 5) % 9) * 57; b = 40 if k % 2 else 0
        d.line((X, y + 50 - b * .3, X + 16, y + 78, X - 6, y + 104, X + 10, y + 128 - abs(X - 360) * .1), fill=NUT, width=9, joint="curve")
        if k % 3 == 0: d.line((X, 770, X + 12, 800, X - 4, 830), fill=NUT, width=8, joint="curve")
    if bong > 0:
        d.arc((130, y - 90, 430, y + 140), 70, 160, fill=(255, 236, 240), width=int(20 * bong) + 1); d.arc((170, 710, 330, 800), 200, 290, fill=(255, 236, 240), width=int(14 * bong) + 1)
VAY = [(150, 1010, 58, 1), (300, 1050, 50, 2), (450, 1050, 56, 3), (590, 1000, 50, 4), (210, 745, 46, 5), (520, 750, 48, 6)]   # băng da khô
DA = (246, 222, 204)

def S0(t, ss):    # hook: đôi môi nứt chu tới sát màn hình, Bông cà khịa
    lui = ss[1] - .1
    if t < lui:
        L = Image.new("RGBA", (W, H)); chu = abs(math.sin(t * 6.5 + .9)); moi_to(L, KHO, 1, ho=18 * chu)
        for k, (x, y, r, i) in enumerate(VAY[:4]): mini(L, x, y - 22 * abs(math.sin(t * 9 + k)), r * .9, t, "le_luoi", DA, "vun", .95, 8 * math.sin(t * 9 + k), i)
        z = 1 + .16 * chu + .12 * t; im = may_quay(L, z, 360, 860, rung(t, 0, .4, 16)); chup_ = luc(0, "mà")
        chu_hook(im, [("MÔI NHƯ GIẤY NHÁM", C["white"])], t, 300); chu_hook(im, [("MÀ ĐÒI HÔN AI?!", C["yellow"])], t, 405, chup_)
        return im
    im = phong(); u = t - lui; h, q = nhay(u, .1, .4, .8)
    M(im, 510, 1140, 330, t, "angry", arms=(120 + 14 * math.sin(t * 22), 120), face=0, hop=h, sq=q, turn=-1, look=(-2, 0)); moi(im, 510, 1140 - h * 73, 330, turn=-1, noi=speaking("M", GT))
    B(im, 185, 1140, 310, t, "laugh", arms=(20, 100 + 8 * math.sin(t * 16)), face=0, rot=6 * math.sin(t * 13), turn=2)
    im = may_quay(im, kf(u, (0, 1.45), (.35, 1.05)), 440, 920); label(im, "CHẠM TỰ ÁI!", 380, 480, C["red"], t, 68, -5, delay=lui + .25); return im

def S1(t, ss):    # liếm: bóng lên một chút rồi khô nứt hơn
    im = phong(); l0 = luc(0, "cuoi") - .15; k0 = luc(1, "giây") + .2; li = l0 < t < k0; kho = t >= k0
    B(im, 170, 1140, 300, t, "normal" if not kho else "worry", arms=(15, 15 if not kho else 96), face=0, turn=2, look=(2, 0), rot=6 if kho else 0)
    md = "smug" if t < l0 else ("happy" if li else "panic"); x = 505
    M(im, x, 1140, 330, t, md, arms=(20, 110 if t < l0 else 60), face=0, turn=0)
    moi(im, x, 1140, 330, MEM if li and t > l0 + .5 else (KHO if not kho else (212, 172, 160)), 1.0 if not (li and t > l0 + .5) else .4, bong=1 if li and t > l0 + .5 else 0, noi=speaking("M", GT), luoi=1 if li else 0, t=t); d = ImageDraw.Draw(im)
    if li:
        for q in range(4): once(f"l{q}", "slurp", t, l0 + q * .55) if l0 + q * .55 < k0 else None
    if kho:
        once("k", "rop", t, k0); once("k2", "rop", t, k0 + .3)
        for q in range(5): p = ((t - k0) * 1.3 + q / 5) % 1; X = x - 50 + q * 26 + 8 * math.sin(t * 6 + q); Y = 940 - 150 * p; r = 12 * (1 - p); d.ellipse((X - r, Y - r, X + r, Y + r), outline=(255, 255, 255), width=5)
    im = may_quay(im, kf(t, (0, 1.0), (l0, 1.0), (l0 + .3, 1.35), (k0, 1.4), (k0 + .15, 1.7), (k0 + 1.0, 1.7), (k0 + 1.5, 1.12)), 480, 950, rung(t, k0, .3, 14))
    if li: label(im, "LIẾM LIẾM", 300, 480, C["yellow"], t, 64, -5, delay=l0 + .1)
    if kho: label(im, "3 GIÂY SAU...", 360, 420, C["red"], t, 66, -4, delay=k0 + .15)
    dong_ho(im, 120 - t, t=t); return im

def S2(t, ss):    # cận môi: giọt nước miếng bay hơi, băng da khô ăn mừng
    im = Image.new("RGBA", (W, H)); moi_to(im, KHO, min(1, .35 + t / 5)); bay = 1.1
    for k in range(6):
        x0 = 120 + k * 96; p = max(0, (t - bay - k * .16) / 1.3); y = 1000 - (k % 2) * 40 - 760 * p * p
        if y < 180: continue
        d = ImageDraw.Draw(im)
        if p > 0:
            for q in range(3): r = 13 + 5 * q; d.ellipse((x0 - r + 14 * math.sin(t * 9 + q), y + 60 + q * 34 - r, x0 + r + 14 * math.sin(t * 9 + q), y + 60 + q * 34 + r), outline=(255, 255, 255), width=5)
            once(f"g{k}", "bup", t, bay + k * .16)
        mini(im, x0 + 14 * math.sin(t * 6 + k), y, 44, t, "cuoi" if p <= 0 else "le_luoi", (150, 212, 255), "giot", 1.0 if p > 0 else .3, 8 * math.sin(t * 8 + k), k)
    for k, (x, y, r, i) in enumerate(VAY):
        t0 = 2.1 + k * .17
        if t > t0: q = ease_out_back((t - t0) / .3); once(f"v{k}", "bup", t, t0); mini(im, x, y - 26 * abs(math.sin(t * 7 + k)), max(6, r * q), t, "le_luoi" if t > ss[1] else "cuoi", DA, "vun", .95, 8 * math.sin(t * 8 + k), i)
    im = may_quay(im, kf(t, (0, 1.12), (1, 1.0), (ss[1], 1.0), (ss[1] + .3, 1.12)), 360, 930, rung(t, 2.1, .4, 9))
    if t < 2.0: bong_noi(im, "Bái bai nha!", 480, 560, t, bay, 40, (-1, 1)); label(im, "NƯỚC MIẾNG BAY HƠI", 360, 340, C["blue"], t, 52, -3, delay=.4)
    else: label(im, "BĂNG DA KHÔ", 360, 340, C["orange"], t, 64, -3, delay=2.2); once("hi", "hihi", t, 2.6); once("hi2", "hihi", t, 3.6)
    if t > ss[1] + .3: bong_noi(im, "Liếm nữa đi, lêu lêu!", 380, 590, t, ss[1] + .3, 40, (-.5, 1)); once("hi3", "hihi", t, ss[1] + .7)
    return im

def S3(t, ss):    # lột da môi, rát, má gọi
    im = phong(); hit = ss[1] - .12; g = ss[2] - .2; x = 360; k = kf(t, (.4, 0), (hit - .3, 1.0)) if t < hit else 0
    au = t > hit; h, q = nhay(t, hit, .45, 1.2)
    if t < g:
        M(im, x, 1130, 350, t, "brave" if not au else "cry", arms=(20, 118) if not au else (140, 140), face=0, hop=h, sq=q if au else .06 * k); yy = 1130 - h * 77
        moi(im, x, yy, 350, KHO if not au else (232, 92, 96), 1, noi=speaking("M", GT)); d = ImageDraw.Draw(im)
        if not au: X, Y = x + 60 + 78 * k, 930 + 6 * k; d.polygon([(x + 10, 925), (X, Y - 14), (X + 14, Y + 14), (x + 16, 945)], fill=DA, outline=INK5, width=4); 0
        else: bui_dat(d, x, 1130, t, hit + .45, 1.4); mo_hoi(d, x, 800, t, 1.3); cham_than(d, 560, 640, t, hit, .85, "RÁT!")
    else:
        u = t - g; M(im, 540, 1150, 290, t, "cry", arms=(130, 130), face=0, turn=-1); moi(im, 540, 1150, 290, (232, 92, 96), 1, turn=-1)
        B(im, 175, 1150, 290, t, "panic", arms=(136, 136), face=0, hop=nhay(u, .3, .4, .7)[0], look=(2, -1), turn=1)
        def ma(L): A(L, 190, 420, 270, t, "happy", arms=(15, 100 + 14 * math.sin(t * 12)), face=0, turn=-1)
        vong(im, ma, 500, 500, 170, t, g); once("ch", "chuong", t, g)
    im = may_quay(im, kf(t, (0, 1.1), (hit - .1, 1.45), (hit + .1, 1.0)), 380, 920, rung(t, hit, .5, 20))
    if t < hit: label(im, "LỘT LUÔN!", 360, 440, C["yellow"], t, 70, -4, delay=.3)
    elif t < g: tia_nhan(im, 1, 360, 850, r=470, t=t); once("th", "thud", t, hit); once("bz", "buzz", t, hit)
    else: label(im, "TỚI GIỜ RỒI!", 230, 640, C["red"], t, 52, -6, delay=g + .2)
    dong_ho(im, max(3, 14 - 2 * t), t=t); return im

def S4(t, ss):    # Bông rút thỏi son ra như rút bảo bối
    im = bg("burst_blue").copy().convert("RGBA"); lo = ss[2]; k = ease_out_back(t / .4); h, q = nhay(t, lo + .05, .42, .5)
    if t < ss[1]: toi = Image.new("RGBA", (W, H), (14, 16, 44, 200)); im.alpha_composite(toi)
    hd = B(im, 220, 1130, 360 * max(.2, k), t, "brave" if t < lo else "laugh", arms=(28, kf(t, (.3, 20), (.7, 136))), face=0, acc=("kinh",) if t < lo else (), hop=h, sq=q, turn=1)
    son(im, hd[1][0] + 26, hd[1][1] - 78, kf(t, (.3, .2), (.7, .72)), 14, mo=kf(t, (.8, 0), (1.1, 1)))
    if t > ss[1] - .2:
        u = t - ss[1] + .2; x = kf(u, (0, 900), (.3, 585)); M(im, x, 1235, 270, t, "shock" if t < lo + .5 else "love", arms=(60, 60), face=0, turn=-2, hop=nhay(u, .4, .35, .3)[0]); hh = nhay(u, .4, .35, .3)[0]; moi(im, x, 1235 - hh * 59, 270, turn=-2, noi=speaking("M", GT))
    d = ImageDraw.Draw(im); once("va", "thud", t, .35); once("cl", "click", t, .85)
    for q in range(4): sparkle(d, 330 + q * 70, 620 + (q % 2) * 110, 28 * abs(math.sin(t * 5 + q)), C["yellow"])
    im = may_quay(im, kf(t, (0, 1.25), (.5, 1.0)), 300, 900)
    if t < ss[1] - .1: label(im, "ĐỂ ĐÓ CHO TUI!", 360, 380, C["yellow"], t, 62, -4, delay=.4)
    elif t < lo: label(im, "CON TRAI XÀI?!", 440, 400, C["red"], t, 58, 4, delay=ss[1] + .5)
    else: nn = luc(2, "nam"); label(im, "MÔI BẰNG SẮT HẢ?", 360, 380, C["red"], t, 60, 4, delay=lo + .5) if t < nn else (label(im, "NAM NỮ XÀI CHUNG", 360, 380, C["green"], t, 56, -3, delay=nn), small_caption(im, "Thông tin sản phẩm theo mô tả của shop", 360, 460, t, nn + .2))
    return im

def S5(t, ss):    # thỏi son lướt trên môi, băng da khô bị phủ kín
    im = Image.new("RGBA", (W, H)); a, b = .5, ss[1] + .6; p = min(1, max(0, (t - a) / (b - a))); chay = p * 2.0
    mau = tuple(int(x + (y - x) * p) for x, y in zip(KHO, MEM)); moi_to(im, mau, 1 - .75 * p, bong=p)
    sx = 90 + 540 * (chay if chay <= 1 else 2 - chay); sy = 745 if chay <= 1 else 1010
    for k, (x, y, r, i) in enumerate(VAY):
        tr = y < 850; xong = (chay > (x - 90) / 540) if tr else (chay > 1 + (630 - x) / 540)
        t0 = a + (b - a) / 2 * ((x - 90) / 540 if tr else 1 + (630 - x) / 540)
        if xong:
            u = (t - t0) / .4; once(f"x{k}", "bup", t, t0)
            if u < 1: mini(im, x, y + 20 * u, r * (1 - .85 * u), t, "ngu", (255, 190, 196), "vun", 0, 200 * u, i)
            continue
        mini(im, x + (7 * math.sin(t * 36 + k) if t > a else 0), y, r, t, "le_luoi" if t < a else "so", DA, "vun", .95, 0, i)
    if t < b + .3: son(im, sx + 30, sy - 165 - 400 * max(0, (t - b) / .3), .95, 168 + 8 * math.sin(t * 9), 1, False); once("s1", "slurp", t, a); once("s2", "slurp", t, (a + b) / 2)
    d = ImageDraw.Draw(im)
    if p >= 1:
        for k in range(7): sparkle(d, 90 + k * 90, 760 + (k * 97) % 290, 38 * abs(math.sin(t * 4 + k)))
        once("dg", "ding", t, b)
    if t < a + .3: bong_noi(im, "Ủa, gì vậy?", 500, 560, t, .1, 40, (0, 1))
    elif p < .9: bong_noi(im, "Cứuuu!", 170 if sx > 360 else 550, 580, t, a + .7, 44, (0, 1))
    if t > ss[1] - .1: M(im, 600, 1330 + 300 * (1 - ease_out_back((t - ss[1] + .1) / .35)), 280, t, "smug" if p < 1 else "laugh", arms=(15, 100), face=0, turn=-2)
    label(im, "PHỦ LỚP MỎNG, GIỮ ẨM", 360, 360, C["green"], t, 50, -3, delay=.8); return im

def S6(t, ss):    # thành phần rồi lưu ý
    im = bg("burst_orange").copy().convert("RGBA"); d = ImageDraw.Draw(im); s2 = ss[2]; an = ss[1]
    if t < s2 - .1:
        son(im, 360, 690, 1.15 * max(.1, ease_out_back(t / .35)), 5 * math.sin(t * 3))
        d = ImageDraw.Draw(im)
        for k, t0 in ((0, 1.2), (1, 2.1)):
            if t > t0:
                q = ease_out_back((t - t0) / .35); y = 720 + 14 * math.sin(t * 4 + k * 2); once(f"n{k}", "boing", t, t0)
                (dau if k == 0 else mat)(d, 130 if k == 0 else 590, y, max(8, 66 * q))
        B(im, 170, 1190, 290, t, "love", arms=(20, 120), face=0, turn=1); M(im, 550, 1190, 290, t, "love" if t > 1.4 and t < an else ("laugh" if t >= an else "happy"), arms=(100 + 20 * math.sin(t * 9), 30), face=0, turn=-1, hop=nhay(t, 1.4, .4, .4)[0]); hh = nhay(t, 1.4, .4, .4)[0]; moi(im, 550, 1190 - 64 * hh, 290, MEM, .3, 1, turn=-1, noi=speaking("M", GT), luoi=1 if t > an else 0, t=t)
        if t > an: label(im, "THÈM RỒI ĐÓ!", 360, 540, C["yellow"], t, 56, 4, delay=an + .2)
        label(im, "VITAMIN E", 360, 350, C["green"], t, 62, -3, delay=.5); label(im, "DÂU", 130, 850, C["red"], t, 40, -5, delay=1.4); label(im, "MẬT ONG", 585, 850, C["yellow"], t, 40, 4, delay=2.3); small_caption(im, "Thông tin sản phẩm theo mô tả của shop", 360, 430, t, .7)
    else:
        u = t - s2; tay = luc(2, "Hai") - s2; mn = luc(2, "Môi"); go = luc(2, "đầu")
        B(im, 190, 1150, 320, t, "angry" if t < mn else "normal", arms=(20, kf(t, (go - .25, 140), (go, 78), (mn, 110)) + (8 * math.sin(t * 7) if t > mn else 0)), face=0, turn=1, rot=kf(t, (go - .25, -8), (go, 12), (mn, 0))); bep = kf(t, (go - .02, 0), (go + .06, -.28), (mn, 0)); M(im, 540, 1150, 310, t, "dizzy" if go < t < mn else ("normal" if u < tay else "worry"), arms=(20, 95), face=0, turn=-1, look=(0, 1), sq=bep); moi(im, 540, 1150 - 160 * bep, 310, MEM, .3, turn=-1); d = ImageDraw.Draw(im)
        if go < t < mn: sao_quay(d, 540, 800, t, 1.1); cham_than(d, 400, 640, t, go, .9, "BỐP!")
        if u < tay: t > mn and d.ellipse((632, 960, 662, 984), fill=(255, 170, 180), outline=INK5, width=4)
        else:
            q = ease_out_back((u - tay) / .35); w = 150 * q; d.rounded_rectangle((360 - w, 500, 360 + w, 500 + 230 * q), 18, fill=(255, 255, 255), outline=INK5, width=6); d.rounded_rectangle((360 - w, 500, 360 + w, 500 + 54 * q), 18, fill=C["red"], outline=INK5, width=6)
            if q > .95:
                n = int(min(21, (u - tay) * 13))
                for k in range(21): X = 250 + (k % 7) * 37; Y = 590 + (k // 7) * 48; d.ellipse((X - 12, Y - 12, X + 12, Y + 12), fill=(255, 140, 40) if k < n else (226, 226, 230))
                for k in range(0, 21, 4): once(f"tc{k}", "tic", t, s2 + tay + k / 13)
        if t < mn: label(im, "ĂN CÁI ĐẦU MÍT!", 360, 400, C["red"], t, 62, -4, delay=s2 + .1)
        elif u < tay: label(im, "MÔI NHẠY CẢM: THỬ TRƯỚC", 360, 370, C["blue"], t, 46, -3, delay=mn + .05)
        else: label(im, "KHÔNG ĐỠ THÌ ĐI KHÁM", 360, 400, C["red"], t, 50, -3, delay=s2 + tay + .1)
    return im

def may_anh(im, x, y, s, t):
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 120 * s, y - 70 * s, x + 120 * s, y + 80 * s), 20, fill=(58, 60, 76), outline=INK5, width=6); d.rectangle((x - 50 * s, y - 100 * s, x + 50 * s, y - 66 * s), fill=(80, 84, 104), outline=INK5, width=6)
    d.ellipse((x - 62 * s, y - 56 * s, x + 62 * s, y + 68 * s), fill=(210, 220, 230), outline=INK5, width=6); d.ellipse((x - 40 * s, y - 34 * s, x + 40 * s, y + 46 * s), fill=(40, 60, 110), outline=INK5, width=5); d.ellipse((x - 22 * s, y - 20 * s, x - 4 * s, y - 2 * s), fill=(255, 255, 255))
def S7(t, ss):    # chụp hình, Mít ngửi mùi dâu rồi liếm đúng lúc bấm máy
    im = phong(); chup = ss[2] - .85; l0 = ss[1] + .75; li = t > l0
    def nhom(L, t, tinh=False):
        A(L, 360, 1080, 330, t, "happy", arms=(20, 20), face=0); B(L, 160, 1160, 290, t, "happy" if t < chup or tinh else "shock", arms=(20, 118), face=0, turn=0 if t < chup or tinh else 2)
        M(L, 560, 1160, 300, t, "happy" if t < l0 else ("love" if t < chup or tinh else "panic"), arms=(20, 20), face=0); moi(L, 560, 1160, 300, MEM, .3, 1, noi=speaking("M", GT) if not tinh else 0, luoi=1 if li or tinh else 0, t=t)
    if t < chup:
        nhom(im, t); im = may_quay(im, kf(t, (0, 1.0), (l0, 1.0), (l0 + .4, 1.5)), 560, 960)
        if t < ss[1]: may_anh(im, 360, 470, .8, t)
        for k in range(3): once(f"t{k}", "tic", t, ss[0] + .95 + k * .38)
        if li: once("li", "slurp", t, l0); once("li2", "slurp", t, l0 + .5); label(im, "THƠM MÙI DÂU...", 340, 440, C["yellow"], t, 54, -4, delay=l0)
        else: label(im, "CƯỜI LÊN NÀO!", 360, 620, C["green"], t, 54, -3, delay=.4) if t < ss[1] else None
    else:
        u = t - chup; once("cl", "click", t, chup); once("ngo", "ngo", t, chup + .3)
        im = bg("burst_red").copy().convert("RGBA"); q = ease_out_back(u / .4)     # tấm hình in ra
        if "h" not in _n: L = phong(); nhom(L, 5.05, True); _n["h"] = L.crop((20, 560, 700, 1200)).resize((560, 527), Image.BILINEAR)
        P = Image.new("RGBA", (620, 660), (255, 255, 255, 255)); P.paste(_n["h"].convert("RGB"), (30, 30)); dd = ImageDraw.Draw(P); dd.rectangle((0, 0, 619, 659), outline=INK5, width=7); dd.text((310, 608), "Ảnh gia đình", font=font(44), fill=INK5, anchor="mm")
        dd.ellipse((400, 316, 552, 456), outline=C["red"], width=10) if u > .7 else None
        P = P.rotate(4, expand=True, resample=Image.BICUBIC).resize((max(1, int(650 * q)), max(1, int(690 * q)))); dan(im, P, int(360 - P.width / 2), int(620 - P.height / 2))
        if t > ss[2] - .1: v = ease_out_back((t - ss[2] + .1) / .3); B(im, 170, 1500 - 235 * v, 270, t, "panic", arms=(130, 130), face=0); M(im, 560, 1500 - 235 * v, 270, t, "cry", arms=(60, 60), face=0); moi(im, 560, 1500 - 235 * v, 270, MEM, .2, 1, t=t)
        im = may_quay(im, kf(u, (0, 1.2), (.5, 1.0)), 420, 620); loe(im, t, chup, .4)
        if t > ss[2]: label(im, "LẠI LIẾM!", 200, 300, C["red"], t, 60, -6, delay=ss[2] + .4)
    return im

def S8(t, ss):
    im = bg("burst_red").copy().convert("RGBA"); d = ImageDraw.Draw(im); cart(d, 370, 460, 1.2, t); arrow_down(d, 590, 440, t); once("ca", "kaching", t, .35)
    son(im, 360, 800, .85 * max(.1, ease_out_back((t - .15) / .35)), 6 * math.sin(t * 4))
    h, q = nhay(t, .1, .4, .4); B(im, 150, 1170, 300, t, "happy", arms=(20, 118), face=0, held=hold_phone, hop=h, sq=q, turn=1)
    li = t > ss[1] + 1.0; M(im, 570, 1180, 300, t, "happy" if not li else "love", arms=(20, 100 + 15 * math.sin(t * 9)), face=0, turn=-1); moi(im, 570, 1180, 300, MEM, .2, 1, turn=-1, noi=speaking("M", GT), t=t)
    label(im, "BẤM GIỎ HÀNG", 360, 600, C["yellow"], t, 58, -3, delay=.35)
    if t > ss[1]: label(im, "GỬI ĐỨA MÔI GIẤY NHÁM", 360, 330, C["blue"], t, 46, 3, delay=ss[1] + .3)
    return im
SC = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
run()
