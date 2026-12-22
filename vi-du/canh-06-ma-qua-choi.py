"""Ví dụ có cốt truyện: má sắp qua chơi mà ghế đầy vụn bánh tráng."""
import os
GOI = os.environ["GOI_SKILL"]      # lam-video.py đặt sẵn
VD = os.environ["THU_MUC_VIDEO"]
NGHI = {(1, 1): 0.45, (2, "cuoi"): 0.5, (3, 1): 0.75, (4, 0): 0.15, (5, "cuoi"): 0.9, (7, 0): 0.9, (7, 1): 0.35, (7, 2): 1.5, (7, "cuoi"): 0.7}
CHUYEN = {1: "cat", 2: ("lao", {"x": 360, "y": 850}), 3: "cat", 4: "lia", 5: ("lao", {"x": 250, "y": 640}), 6: ("hut", {"x": 360, "y": 640}), 7: ("tron", {"x": 360, "y": 760}), 8: "cat"}
NHAC = {0: "cang", 1: "vui", 2: "cang", 4: "hung", 6: "vui", 8: "vui"}
exec(open(os.path.join(GOI, "scripts", "engine.py"), encoding="utf-8").read())

VUN = (240, 208, 135)
def crumb(d, x, y, r=8, rot=0.0):
    d.polygon([(x + r * math.cos(rot + a), y + r * 0.8 * math.sin(rot + a)) for a in (0, 2.1, 3.9, 5.2)], fill=VUN, outline=(160, 115, 50))

# ---------- phòng khách: ghế lớn, chiếm giữa khung ----------
_nen = {}
def phong():
    if "p" not in _nen:
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        for y in range(H):
            u = y / H; d.line((0, y, W, y), fill=(int(255 - 18 * u), int(226 - 30 * u), int(178 - 30 * u)))
        for x in range(30, W, 90): d.line((x, 0, x, 930), fill=(246, 212, 160), width=10)
        d.rectangle((0, 930, W, H), fill=(178, 122, 86)); d.rectangle((0, 916, W, 936), fill=(255, 246, 228), outline=C["ink"], width=4)
        for k in range(5): d.line((0, 990 + k * 66, W, 990 + k * 66), fill=(160, 106, 72), width=4)
        d.ellipse((60, 1040, 660, 1210), fill=(120, 178, 190), outline=C["ink"], width=5); d.ellipse((110, 1060, 610, 1190), outline=(196, 228, 230), width=8)
        d.rounded_rectangle((52, 330, 232, 560), 12, fill=(168, 220, 246), outline=C["ink"], width=6)   # cửa sổ
        d.ellipse((92, 372, 146, 426), fill=(255, 236, 130)); d.line((142, 330, 142, 560), fill=C["ink"], width=5); d.line((52, 445, 232, 445), fill=C["ink"], width=5)
        for x0 in (30, 214): d.polygon([(x0, 318), (x0 + 40, 318), (x0 + 34, 580), (x0 + 4, 580)], fill=(236, 104, 104), outline=C["ink"])
        d.rounded_rectangle((480, 370, 660, 520), 10, fill=(255, 250, 238), outline=C["ink"], width=6)       # khung ảnh gia đình
        for x, c in ((528, (255, 255, 255)), (570, (230, 198, 162)), (612, (196, 138, 94))): d.ellipse((x - 24, 428, x + 24, 484), fill=c, outline=C["ink"], width=4)
        _nen["p"] = im
    return _nen["p"].copy().convert("RGBA")

VT = [(random.Random(k).randint(110, 610), random.Random(k + 50).randint(838, 882), random.Random(k).random() * 6, random.Random(k + 9).randint(8, 14)) for k in range(46)]
def ghe(im, vun=1.0, t=0.0, nen=0.0, sach=False):
    """nen: độ lún của nệm khi có người ngồi."""
    d = ImageDraw.Draw(im); y = 34 * nen
    d.rounded_rectangle((70, 610, 650, 900), 54, fill=(76, 150, 168), outline=C["ink"], width=7); d.line((360, 632, 360, 850), fill=(52, 116, 136), width=6)
    for x in (200, 520): d.ellipse((x - 8, 712, x + 8, 728), fill=(52, 116, 136))
    d.rounded_rectangle((90, 830 + y, 356, 940), 30, fill=(98, 176, 194), outline=C["ink"], width=6); d.rounded_rectangle((364, 830 + y, 630, 940), 30, fill=(98, 176, 194), outline=C["ink"], width=6)
    d.rounded_rectangle((60, 925, 660, 1010), 24, fill=(62, 132, 150), outline=C["ink"], width=7)
    for x in (24, 606): d.rounded_rectangle((x, 740, x + 92, 1016), 42, fill=(84, 160, 178), outline=C["ink"], width=7)
    for x in (80, 640): d.rectangle((x - 14, 1014, x + 14, 1046), fill=C["woodd"], outline=C["ink"], width=4)
    for x, yy, r, s in VT[:int(len(VT) * vun)]: crumb(d, x, yy + y, s, r)
    if vun >= 1:      # lúc đầu: vụn dính cả lưng ghế lẫn dưới thảm
        rnd = random.Random(4)
        for k in range(70): crumb(d, rnd.randint(100, 620), rnd.randint(640, 850) if k % 2 else rnd.randint(1055, 1190), rnd.randint(9, 15), k)
    if sach:
        for k in range(5): sparkle(d, 130 + k * 116, 690 + 90 * (k % 2), 26 * abs(math.sin(t * 3.5 + k * 1.3)))

def bao(d, hx, hy, k):       # bịch bánh tráng
    d.polygon([(hx - 40 * k, hy - 104 * k), (hx + 40 * k, hy - 104 * k), (hx + 50 * k, hy + 14 * k), (hx - 50 * k, hy + 14 * k)], fill=C["yellow"], outline=C["ink"], width=5)
    d.rectangle((hx - 43 * k, hy - 72 * k, hx + 45 * k, hy - 26 * k), fill=C["red"]); d.text((hx, hy - 49 * k), "BÁNH TRÁNG", font=font(max(8, int(15 * k))), fill=(255, 255, 255), anchor="mm")
    for q in range(4): crumb(d, hx + (-27 + q * 18) * k, hy - 108 * k, 11 * k, q)

def may(im, x, y, s, quay=1, chay=0.0, t=0.0, pin=0.0, nghieng=0.0):
    """Máy hút thổi cầm tay (hình minh họa). (x, y) là chỗ tay cầm; quay=1 đầu hút bên phải."""
    n = int(760 * s); L = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(L); o = n / 2; ink = C["ink"]; lw = max(3, int(6 * s))
    P = lambda a, b: (o + a * s, o + b * s)
    d.polygon([P(100, -78), P(300, -58), P(300, -22), P(100, -4)], fill=(78, 84, 104)); d.line([P(100, -78), P(300, -58), P(300, -22), P(100, -4)], fill=ink, width=lw)
    d.rounded_rectangle((*P(290, -66), *P(316, -14)), int(8 * s), fill=(44, 46, 60), outline=ink, width=lw)
    d.rounded_rectangle((*P(-206, -92), *P(-170, -22)), int(9 * s), fill=(60, 64, 82), outline=ink, width=lw)
    d.polygon([P(-46, -14), P(28, -14), P(16, 98), P(-34, 98)], fill=(60, 64, 82)); d.line([P(-46, -14), P(-34, 98), P(16, 98), P(28, -14)], fill=ink, width=lw)
    d.rounded_rectangle((*P(-86, 92 + pin), *P(68, 168 + pin)), int(16 * s), fill=(44, 124, 206), outline=ink, width=lw); d.rectangle((*P(-62, 118 + pin), *P(44, 134 + pin)), fill=(96, 236, 134) if pin < 4 else (190, 200, 210))
    d.rounded_rectangle((*P(-180, -118), *P(124, 2)), int(54 * s), fill=(252, 252, 254), outline=ink, width=lw)
    d.ellipse((*P(-164, -106), *P(-72, -10)), fill=(255, 150, 40), outline=ink, width=lw)
    for k in range(3):
        a = t * 22 * chay + k * 2.09; d.line((*P(-118, -58), *P(-118 + 34 * math.cos(a), -58 + 34 * math.sin(a))), fill=ink, width=lw)
    if quay < 0: L = L.transpose(Image.FLIP_LEFT_RIGHT); d = ImageDraw.Draw(L)   # lật trước, viết chữ sau
    d.text(P(28 * quay, -58), "BFJ", font=font(max(8, int(46 * s))), fill=C["blue"], anchor="mm")
    if nghieng: L = L.rotate(-nghieng, resample=Image.BICUBIC)
    r = 3 * chay; dan(im, L, int(x - o + r * math.sin(t * 90)), int(y - o + r * math.cos(t * 77)))

def gio(d, x, y, t, huong=1, n=5, dai=300):
    for k in range(n):
        p = (t * 2.4 + k / n) % 1; X = x + huong * dai * p; Y = y + (k - n / 2) * 24
        d.line((X, Y, X + huong * 80 * (1 - p * 0.5), Y), fill=(255, 255, 255), width=7)

BANG = [(-1.15, 40, 0), (1.15, 36, 1), (-0.1, 46, 2), (0.62, 34, 3), (-0.62, 34, 4)]   # băng vụn bánh: lệch ngang, cỡ, kiểu
def khe(im):
    """Cận cảnh bên trong khe ghế: hai nệm to hai bên, khe tối ở giữa."""
    if "k" not in _nen:
        a = Image.new("RGB", (W, H), (40, 24, 44)); d = ImageDraw.Draw(a)
        for y in range(H): d.line((0, y, W, y), fill=(int(74 - 40 * y / H), int(42 - 24 * y / H), int(78 - 40 * y / H)))
        for x0, x1 in ((-120, 150), (570, 840)):
            d.rounded_rectangle((x0, 330, x1, 1400), 90, fill=(98, 176, 194), outline=C["ink"], width=9)
            for k in range(7):
                xx = x1 - 34 if x0 < 0 else x0 + 34; d.line((xx, 440 + k * 120, xx, 490 + k * 120), fill=(230, 248, 250), width=6)
        d.rounded_rectangle((-40, 1130, 760, 1400), 60, fill=(62, 132, 150), outline=C["ink"], width=9)
        _nen["k"] = a
    im.paste(_nen["k"], (0, 0))

# ---------- cảnh ----------
def S0(t, ss):     # cận mặt Mít hốt hoảng, rồi lùi máy cho thấy cái ghế
    im = phong(); ghe(im, 1.0, t); d = ImageDraw.Draw(im); lui = ss[1] - 0.25
    if t < lui:
        h, q = nhay(t, 0.12, 0.38, 0.5)
        M(im, 380, 1070, 330, t, "panic", arms=(120 + 14 * math.sin(t * 22), 104), face=0, hop=h, sq=q, look=(2 if t > 0.9 else 0, 0), held=hold_phone); d = ImageDraw.Draw(im)
        mo_hoi(d, 380, 760, t, 1.2)
    else:
        u = t - lui
        x, r, st = di(u, 380, 540, 0, 0.5); M(im, x, 1130, 300, t, "worry", arms=(20, 20), face=0, rot=r, step=st, look=(-2, 0), turn=-2)
        x, r, st = di(u, -140, 176, 0, 0.5); h, q = nhay(u, 0.65, 0.4, 0.45)
        B(im, x, 1130, 300, t, "panic", arms=(118 + 10 * math.sin(t * 20), 118 - 10 * math.sin(t * 20)), face=0, rot=r, step=st, hop=h, sq=q, look=(2, -1), turn=2); d = ImageDraw.Draw(im)
        mo_hoi(d, 176, 800, t)
    z = kf(t, (0, 1.75), (0.25, 1.55), (lui - 0.05, 1.62), (lui + 0.4, 1.0)); im = may_quay(im, z, 380, 880, rung(t, 0.12, 0.4, 12))
    if t < lui: tia_nhan(im, 1.0, 360, 780, r=440, t=t); bong_noi(im, "Má: 5 phút nữa tới nghen!", 360, 350, t, 0.25, 36, (1, 1))
    else: label(im, "GHẾ ĐẦY VỤN!", 360, 500, C["red"], t, 62, -4, delay=ss[1] + 1.0)
    if t < 0.4: ev("a", "boing", GT - t + 0.12)
    dong_ho(im, 300 - t, t=t); return im

def S1(t, ss):     # Mít lấy hơi, thổi, vụn bay vô mặt Bông
    im = phong(); hit = ss[1] - 0.12; th = hit - 0.7; b = t - th
    ghe(im, 1.0 if b < 0.1 else 0.35, t); d = ImageDraw.Draw(im)
    hit_ = t > hit
    if not hit_: B(im, 170, 1130, 300, t, "worry" if t < th - 0.4 else "shock", arms=(15, 60 if t < th else 110), face=0, look=(2, 0), turn=2)
    else:
        u = t - hit; B(im, 170 - 40 * ease(u / 0.3), 1130, 300, t, "dizzy", arms=(110, 110), face=0, rot=-16 * math.exp(-u * 1.5) * math.cos(u * 9), sq=-0.2 * math.exp(-u * 6), acc=("vun",))
    if t < th - 0.75: M(im, 540, 1130, 300, t, "smug", arms=(15, kf(t, (0, 20), (0.3, 120), (0.8, 120))), face=0, turn=-2)
    elif b < 0: k = ease((t - th + 0.75) / 0.6); M(im, 540, 1130, 300, t, "brave", arms=(40 * k, 40 * k), face=0, sq=0.16 * k, rot=9 * k, turn=-1, acc=("phong",)); ev("hit", "slurp", GT - (t - th + 0.75))
    elif not hit_ or b < 0.8: M(im, 520, 1130, 300, t, "angry", arms=(10, 10), face=0, sq=-0.12, rot=-13, turn=-3, acc=("phong",))
    else: M(im, 540, 1130, 300, t, "panic", arms=(136, 136), face=0, look=(-2, 0), turn=-2, hop=nhay(t, hit + 0.8, 0.4, 0.4)[0])
    d = ImageDraw.Draw(im)
    if 0 <= b < 1.0:
        ev("blow", "blow", GT - b); gio(d, 430, 930, t, -1, 6, 330)
    if b >= 0:
        for k in range(26):
            p = min(1, max(0, b * 2.0 - k * 0.022)); x0, y0 = 430 - (k * 37) % 240, 850; ex, ey = 90 + (k * 31) % 170, 860 + (k * 53) % 90
            if 0 < p < 1: crumb(d, x0 + (ex - x0) * p, y0 + (ey - y0) * p - 210 * math.sin(math.pi * p), 13, k + t * 14)
    if hit_: sao_quay(d, 135, 800, t); ev("th", "thud", GT - t + hit)
    z = 1.0 if not hit_ else kf(t, (hit, 1.0), (hit + 0.18, 1.42), (hit + 1.3, 1.46), (hit + 1.7, 1.0)); im = may_quay(im, z, 210, 960, rung(t, hit, 0.45, 20))
    if not hit_ or t < hit + 0.1: label(im, "PHÙÙÙ!", 480, 560, C["yellow"], t, 72, 6, delay=th)
    if hit_: label(im, "BAY VÔ MẶT!", 360, 400, C["red"], t, 64, -5, delay=hit + 0.12)
    dong_ho(im, 180 - t, t=t); return im

def S2(t, ss):     # trong khe: băng vụn bánh rớt xuống, cười chọc quê; tay Mít thò vô rồi kẹt
    im = Image.new("RGBA", (W, H)); khe(im); d = ImageDraw.Draw(im); t2 = ss[1] + 0.75; u = t - t2
    ty = kf(u, (0, 160), (0.45, 640), (0.8, 600), (1.15, 700), (1.5, 690)) if u > 0 else 0
    for k, (lx, r, kind) in enumerate(BANG):
        t0 = 0.35 + k * 0.28; r *= 1.55
        if t < t0: continue
        q = min(1, (t - t0) / 0.4); dat = [1060, 1050, 1040, 900, 890][k]; X = 360 + lx * 125 + (22 * math.sin(t * 3.5 + k) if t > t0 + 0.4 else 0); Y = 300 + (dat - 300) * q * q
        if q >= 1: Y -= 40 * abs(math.sin((t - t0) * 7 + k)) * (1 if t < t2 else 0.5)
        ev(f"p{k}", "bup", GT - t + t0 + 0.4)
        if u > 0.3: X = [215, 505, 215, 510, 380][k]; Y = [1060, 1050, 890, 880, 1070][k]
        mini(im, X, Y, r, t, "le_luoi" if u > 0.9 else ("so" if u > 0.1 else "cuoi"), VUN, "vun", 0.9 if (t > 2.2 and u < 0) or u > 0.9 else 0.2, 8 * math.sin(t * 8 + k) if q >= 1 else 360 * q, kind)
    if u > 0:
        s = 16 * math.sin(t * 40) if u > 1.0 else 0; tay_gau(im, 360, -100, 360 + s, ty, 170); d = ImageDraw.Draw(im)
        for k in range(3): d.ellipse((300 + s + k * 42, ty + 36, 334 + s + k * 42, ty + 74), fill=(245, 200, 170), outline=C["ink"], width=3)
        ev("tay", "whoosh", GT - u); ev("ket", "thud", GT - u + 1.0)
        if u > 1.0: cham_than(d, 180, 560, t, t2 + 1.0, 1.0, "KẸT!")
    im = may_quay(im, kf(t, (0, 1.0), (ss[1], 1.10)), 360, 960, rung(u, 1.0, 0.4, 18))
    for k in (1.9, 3.2): 
        if t > k: ev(f"h{k}", "hihi", GT - t + k)
    if t < t2: bong_noi(im, "Hí hí!", 520, 790, t, 1.9, 40, (-1, 1))
    elif u > 1.1: bong_noi(im, "Lêu lêu!", 540, 760, t, t2 + 1.1, 40, (-0.3, 1)); ev("h9", "hihi", GT - u + 1.1)
    if t < t2: label(im, "BĂNG VỤN BÁNH", 360, 400, C["orange"], t, 60, -3, delay=1.1)
    return im

def cua_nho(im, t, t0):   # khung tròn: má bấm chuông ngoài cửa
    k = ease_out_back((t - t0) / 0.35)
    if k < 0.05: return
    n = 400; L = Image.new("RGBA", (n, n), (150, 205, 235, 255)); d = ImageDraw.Draw(L)
    d.rectangle((240, 0, 400, 400), fill=(168, 104, 62), outline=C["ink"], width=6); d.rectangle((268, 40, 400, 180), outline=(120, 70, 40), width=6)
    A(L, 150, 420, 250, t, "happy", arms=(15, 90 + 12 * math.sin((t - t0) * 14)), face=0, turn=2, rot=2 * math.sin(t * 7)); d = ImageDraw.Draw(L)
    d.ellipse((262, 222, 306, 266), fill=C["yellow"], outline=C["ink"], width=5)
    m = Image.new("L", (n, n), 0); ImageDraw.Draw(m).ellipse((6, 6, n - 6, n - 6), fill=255); L.putalpha(m); ImageDraw.Draw(L).ellipse((4, 4, n - 4, n - 4), outline=C["ink"], width=12)
    s = max(1, int(n * k * 0.9)); L = L.resize((s, s), Image.BILINEAR); dan(im, L, int(500 - s / 2), int(480 - s / 2))

def S3(t, ss):     # cao trào: tay kẹt, chuông reo
    im = phong(); ghe(im, 0.35, t); keo = math.sin(t * 13); ring = ss[1] - 0.75; r_ = t > ring
    bx = 548 + 14 * keo; vx, vy = bx - 118, 985; kx = 356 + 3 * keo      # tay kéo dài vắt qua mép ghế rồi chui xuống khe
    duong = []
    for k in range(97):                                                  # đường cong bezier: vai, vòng lên, chui xuống
        u = k / 96; w0, w1, w2, w3 = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        duong.append((w0 * vx + w1 * (vx - 14) + w2 * kx + w3 * kx, w0 * vy + w1 * 690 + w2 * 670 + w3 * 910))
    def tay(ds):
        q_ = ImageDraw.Draw(im)
        for q, c in ((31, (78, 50, 41)), (26, (196, 138, 94))):
            for X, Y in ds: q_.ellipse((X - q, Y - q, X + q, Y + q), fill=c)
    tay(duong[44:]); d = ImageDraw.Draw(im)
    for x0, x1 in ((296, 357), (363, 424)): d.rounded_rectangle((x0, 860, x1, 934), 14, fill=(98, 176, 194))
    d.line((306, 858, 414, 858), fill=C["ink"], width=6); d.line((360, 860, 360, 936), fill=C["ink"], width=6)
    M(im, bx, 1130, 300, t, "cry", arms=(10, 60 + 20 * keo), face=0, rot=12 + 5 * keo, sq=0.05 * keo, turn=-2, look=(-2, 0)); tay(duong[:50]); d = ImageDraw.Draw(im)
    for X, Y in duong[25:62]: d.ellipse((X - 26, Y - 26, X + 26, Y + 26), fill=(196, 138, 94))
    mo_hoi(d, bx + 40, 800, t, 1.1)
    if not r_: B(im, 140, 1130, 280, t, "shock", arms=(70, 100 + 10 * keo), face=0, turn=2, look=(2, 0), rot=4 * keo)
    else:
        h, q = nhay(t, ring + 0.15, 0.4, 0.9); B(im, 140, 1130, 280, t, "panic", arms=(140, 140), face=0, hop=h, sq=q, look=(2 * (1 if int(t * 5) % 2 else -1), -1)); bui_dat(ImageDraw.Draw(im), 150, 1130, t, ring + 0.55)
        ev("ch", "chuong", GT - t + ring); ev("ch2", "chuong", GT - t + ring + 1.55)
    im = may_quay(im, kf(t, (0, 1.12), (ring, 1.18), (ring + 0.2, 1.0)), 400, 930, rung(t, ring, 0.6, 18))
    if r_: tia_nhan(im, 1.0, 340, 860, r=480, t=t); cua_nho(im, t, ring); label(im, "KÍNH COONG!", 250, 640, C["red"], t, 56, -6, delay=ring + 0.2)
    else: label(im, "KẸT TAY!", 360, 480, C["orange"], t, 72, -5, delay=0.15)
    dong_ho(im, 12 - 2 * t, y=236 if not r_ else 226, t=t); return im

def S4(t, ss):     # Bông ra tay
    lo = ss[2]; im = bg("burst_blue").copy().convert("RGBA"); d = ImageDraw.Draw(im); sang = t >= lo
    if not sang:
        toi = Image.new("RGBA", (W, H), (14, 16, 44, 225)); q = ImageDraw.Draw(toi); q.polygon([(230, 0), (400, 0), (560, 1160), (60, 1160)], fill=(70, 90, 190, 120)); q.ellipse((50, 1090, 570, 1200), fill=(130, 150, 240, 160)); im.alpha_composite(toi)
    k = ease_out_back(t / 0.4); by = 1110
    cool = t < lo + 0.2; h, q = nhay(t, lo + 0.1, 0.42, 0.5)
    hd = B(im, 215, by, 370 * max(0.2, k), t, "brave" if cool else "laugh", arms=(28, kf(t, (0.3, 20), (0.75, 108))), face=0, acc=("kinh",) if cool else (), hop=h, sq=q, rot=-4 if cool else 0, turn=1)
    may(im, hd[1][0] + 12, hd[1][1] - 24, 0.66, 1, 0.0 if t < lo else 0.6, t, nghieng=kf(t, (0.3, -60), (0.75, -8), (1.0, -12)))
    if not cool:       # kính văng lên
        u = t - lo - 0.2
        if u < 0.8: d = ImageDraw.Draw(im); X, Y = 215 + 260 * u, 760 - 900 * u + 900 * u * u; d.polygon([(X - 70, Y - 16), (X - 8, Y - 16), (X - 16, Y + 20), (X - 60, Y + 20)], fill=(29, 27, 38), outline=C["ink"]); d.polygon([(X + 8, Y - 16), (X + 70, Y - 16), (X + 60, Y + 20), (X + 16, Y + 20)], fill=(29, 27, 38), outline=C["ink"])
    if t > ss[1] - 0.15:
        u = t - ss[1] + 0.15; x = kf(u, (0, 900), (0.3, 580)); hh, qq = nhay(u, 0.35, 0.35, 0.35)
        M(im, x, 1215, 250, t, "panic" if t < lo + 0.6 else "love", arms=(140, 140) if t < lo + 0.6 else (60, 60), face=0, hop=hh, sq=qq, turn=-2, look=(-2, -2))
    im = may_quay(im, 1.0 if sang else kf(t, (0.7, 1.0), (0.8, 1.13), (1.15, 1.13), (1.25, 1.0)), 300, 900, rung(t, lo, 0.3, 10))
    ev("vao", "thud", GT - t + 0.35); 
    if t < ss[1]: label(im, "ĐỂ ĐÓ CHO TUI!", 360, 360, C["yellow"], t, 60, -4, delay=0.4)
    elif not sang: label(im, "SÚNG HẢ?!", 480, 400, C["red"], t, 66, 5, delay=ss[1] + 0.35)
    else: label(im, "MÁY HÚT BỤI CẦM TAY", 360, 380, C["green"], t, 52, -3, delay=lo + 0.8); ev("ta", "tada", GT - t + lo + 0.8)
    return im

def S5(t, ss):     # trận chiến trong khe: từng đứa bị hút
    im = Image.new("RGBA", (W, H)); khe(im); ny = kf(t, (0.3, 120), (0.8, 560)); nx = 360 + 50 * math.sin(t * 2.2); bat = 0.95; het = ss[1] + 1.0
    d = ImageDraw.Draw(im)
    if t > bat:
        for k in range(12):      # luồng gió hút cong về miệng ống
            p = (t * 1.7 + k / 12) % 1; a = k * 2.4; R = 420 * (1 - p); X, Y = nx + R * math.cos(a + p * 3) * 0.55, ny + 90 + R * 0.95 * abs(math.sin(a + p * 2)); d.line((X, Y, X + (nx - X) * 0.18, Y + (ny + 90 - Y) * 0.18), fill=(190, 230, 255), width=6)
        ev("su", "suck", GT - t + bat); ev("su2", "suck", GT - t + bat + 1.5); ev("su3", "suck", GT - t + bat + 3.0)
    di_ = [1.3, 1.9, het, 2.5, 3.1]
    for k, (lx, r, kind) in enumerate(BANG):
        r *= 1.6; X0 = [215, 505, 250, 500, 370][k]; Y0 = [1060, 1050, 960, 880, 1070][k]
        p = min(1, max(0, (t - di_[k]) / 0.42))
        if p >= 1: continue
        ev(f"h{k}", "bup", GT - t + di_[k] + 0.4)
        lac = 0 if t < bat else 10 * math.sin(t * 38 + k)
        X = X0 + (nx - X0) * p * p + lac; Y = Y0 + (ny + 70 - Y0) * p * p - (0 if t < bat else 26 + 20 * math.sin(t * 6 + k))
        mini(im, X, Y, r * (1 - 0.7 * p), t, "le_luoi" if t < 0.6 else "so", VUN, "vun", 1.0 if t > 0.6 else 0.6, 500 * p + (0 if t < bat else 14 * math.sin(t * 20 + k)), kind)
    d = ImageDraw.Draw(im); w = 92      # đầu hút nhìn cận
    d.polygon([(nx - 60, -20), (nx + 60, -20), (nx + w, ny), (nx - w, ny)], fill=(78, 84, 104)); d.line([(nx - 60, -20), (nx - w, ny)], fill=C["ink"], width=9); d.line([(nx + 60, -20), (nx + w, ny)], fill=C["ink"], width=9)
    d.rounded_rectangle((nx - w - 18, ny - 10, nx + w + 18, ny + 62), 18, fill=(44, 46, 60), outline=C["ink"], width=9); d.ellipse((nx - w + 8, ny + 34, nx + w - 8, ny + 74), fill=(16, 16, 26), outline=C["ink"], width=7)
    if t > het + 0.45:
        for k in range(6): sparkle(d, 215 + (k * 97) % 300, 800 + (k * 61) % 280, 34 * abs(math.sin(t * 5 + k)), C["yellow"])
        ev("sach", "ding", GT - t + het + 0.5)
    im = may_quay(im, kf(t, (0, 1.0), (ss[1] - 0.2, 1.0), (ss[1] + 0.1, 1.16), (het + 0.4, 1.16), (het + 0.6, 1.0)), 280, 860, (0, 0) if t < bat or t > het + 0.5 else (4 * math.sin(t * 60), 4 * math.cos(t * 53)))
    if t < ss[1] - 0.2: label(im, "LỰC HÚT 28.000Pa", 360, 330, C["red"], t, 56, -3, delay=2.4); small_caption(im, "Thông số theo mô tả của shop", 360, 400, t, 2.6)
    if t < 0.9: bong_noi(im, "Ủa, gì vậy?", 500, 740, t, 0.15, 38, (-0.6, 1))
    elif 1.0 < t < 2.3: bong_noi(im, "Cứuuu!", 545, 760, t, 1.0, 44, (-0.4, 1))
    if ss[1] - 0.2 < t < het: bong_noi(im, "Tha tui đi mà!", 420, 740, t, ss[1] - 0.1, 40, (-1.4, 1))
    if t > ss[1] - 0.1:
        u = t - ss[1] + 0.1; M(im, 590, 1290 + 330 * (1 - ease_out_back(u / 0.35)), 290, t, "smug" if t < het + 0.5 else "laugh", arms=(15, 100), face=0, turn=-2, look=(-2, 0), rot=-6)
        if t > het + 0.5: label(im, "SẠCH KHE!", 360, 400, C["green"], t, 70, -4, delay=het + 0.55)
    return im

def S6(t, ss):     # tính năng, vẫn diễn: Mít bị thổi tung, thay pin, đổ bụi
    im = bg("burst_orange").copy().convert("RGBA"); d = ImageDraw.Draw(im); tp = ss[0] + 2.35
    if t < tp:         # thổi
        th = 0.9; b = t > th; may(im, 230, 640, 0.86, -1, 1.0 if b else 0.0, t); d = ImageDraw.Draw(im)
        if b: gio(d, 420, 590, t, 1, 6, 260); ev("bl", "blow", GT - t + th); ev("bl2", "blow", GT - t + th + 0.6)
        k = 1 if b else 0; M(im, 520 + 26 * k, 1010, 300, t, "laugh" if b else "normal", arms=(130, 130) if b else (15, 60), face=0, rot=k * (15 + 4 * math.sin(t * 26)), look=(-2, -1), turn=2 if b else -2); d = ImageDraw.Draw(im)
        if b:
            for q in range(14): p = (t * 1.6 + q / 14) % 1; crumb(d, 560 + 260 * p, 800 - 220 * p + (q * 47) % 200 - 60, 10, q + t * 9)
        B(im, 170, 1140, 270, t, "happy", arms=(20, 130), face=0, turn=1)
        label(im, "ĐẦU KIA THỔI BỤI", 360, 360, C["blue"], t, 56, -3, delay=0.35)
    elif t < ss[1]:    # thay pin
        u = t - tp; pin = kf(u, (0.1, 0), (0.45, 105), (0.75, 105), (1.0, 0)); may(im, 370, 610, 0.98, 1, 0, t, pin, nghieng=-5 * math.exp(-max(0, u - 1) * 6) * (1 if u > 1 else 0) * math.cos(u * 40))
        if u > 1.0: ev("cl", "click", GT - u + 1.0); ev("cl2", "thud", GT - u + 1.0); d = ImageDraw.Draw(im); [d.line((365 + 150 * math.cos(a), 800 + 80 * math.sin(a), 365 + 200 * math.cos(a), 800 + 115 * math.sin(a)), fill=(255, 255, 255), width=9) for a in [k * 0.785 for k in range(8)] if u < 1.35]
        B(im, 180, 1180, 280, t, "happy" if u < 1 else "laugh", arms=(20, kf(u, (0.1, 60), (0.4, 20), (0.75, 20), (1.0, 110))), face=0, turn=1, hop=nhay(u, 1.05, 0.35, 0.3)[0]); M(im, 540, 1180, 280, t, "love" if u > 1 else "normal", arms=(30, 30), face=0, look=(-1, -2), turn=-1)
        label(im, "PIN THÁO RỜI", 360, 360, C["green"], t, 60, 3, delay=tp + 0.2); small_caption(im, "Thông tin theo mô tả của shop", 360, 440, t, tp + 0.3)
    else:              # đổ bụi, băng vụn bánh đầu hàng
        u = t - ss[1]; d.polygon([(250, 830), (470, 830), (445, 1110), (275, 1110)], fill=(120, 136, 156), outline=C["ink"], width=7)
        for k in range(4): d.line((292 + k * 45, 850, 300 + k * 40, 1095), fill=(92, 106, 126), width=6)
        may(im, 330, 560, 0.72, 1, 0, t, nghieng=kf(u, (0, 0), (0.4, 62)))
        for k, (lx, r, kind) in enumerate(BANG[:4]):
            p = (u - 0.45 - k * 0.16) / 0.45
            if 0 < p < 1: mini(im, 420 - 60 * p + 14 * k - 20, 700 + 170 * p * p, 40, t, "so", VUN, "vun", 1.0, 300 * p, kind)
            elif p >= 1: ev(f"r{k}", "bup", GT - t + ss[1] + 0.9 + k * 0.16); mini(im, 296 + k * 44, 806 + 8 * math.sin(t * 9 + k), 32, t, "ngu", VUN, "vun", 0.9, 0, kind)
        d = ImageDraw.Draw(im); d.rounded_rectangle((236, 816, 484, 850), 12, fill=(146, 162, 182), outline=C["ink"], width=7)
        if u > 1.15: d.line((470, 800, 500, 700), fill=C["woodd"], width=9); d.polygon([(500, 700), (580 + 8 * math.sin(t * 9), 716), (492, 750)], fill=(255, 255, 255), outline=C["ink"], width=4)
        B(im, 125, 1150, 270, t, "laugh", arms=(20, 100), face=0, turn=1); M(im, 600, 1150, 270, t, "laugh", arms=(100 + 20 * math.sin(t * 16), 100 - 20 * math.sin(t * 16)), face=0, turn=-1)
        label(im, "XÀI XONG NHỚ ĐỔ BỤI", 360, 330, C["blue"], t, 50, -3, delay=ss[1] + 0.15)
    return im

def S7(t, ss):     # má vô nhà, cú lật
    im = phong(); ng = ss[0] + 2.35; an = ss[1] + 0.9; lat = ss[1] + SENT[7][1][1] + 0.35; ngoi = t > ng + 0.4
    lun = 0 if not ngoi else 1 - 0.35 * math.exp(-(t - ng - 0.4) * 5) * math.cos((t - ng - 0.4) * 18)
    ghe(im, 0.0, t, lun, sach=t < ng); vo = t < 0.75
    # má đi từ ngoài vào, nhảy phốc lên ghế
    x, r, st = di(t, 900, 430, 0.5, 1.7, 6)
    if t < ng: A(im, x, 1070, 330, t, "love" if t > ss[0] + 0.3 else "happy", arms=(30, 30), face=0, rot=r, step=st, turn=-2, sq=nhay(t, ng, 0.4)[1])
    else:
        u = min(1, (t - ng) / 0.4); A(im, 430 - 70 * u, 1070 - 100 * u, 330, t, "happy" if t < an else "laugh", arms=(20, 20) if t < an else (20, 104 + 14 * math.sin(t * 16)), face=0, hop=0.9 * math.sin(math.pi * u), sq=-0.22 * math.exp(-(t - ng - 0.4) * 5) if ngoi else 0.05, held=bao if t > an - 0.2 else None)
    d = ImageDraw.Draw(im); ev("ng", "thud", GT - t + ng + 0.4); bui_dat(d, 360, 960, t, ng + 0.4, 1.6)
    n = 0
    if t > an + 0.3:   # vụn bánh rơi như mưa
        for k in range(44):
            t0 = an + 0.3 + k * 0.05
            if t < t0: break
            p = min(1, (t - t0) / 0.5); n += 1; X = 400 + ((k * 73) % 460 - 240) * p; Y = 770 - 120 * math.sin(math.pi * min(1, p * 1.2)) + ((92 + (k * 17) % 60) if k % 2 else (270 + (k * 29) % 110)) * p * p
            crumb(d, X, Y, 9 + k % 5, k + p * 6)
        for q in range(4): 
            if t > an + 0.35 + q * 0.42: ev(f"c{q}", "rop", GT - t + an + 0.35 + q * 0.42)
    # hai đứa đứng nghiêm giả bộ ngoan, rồi hóa đá
    sock = t > an + 0.55; md = "happy" if t < an - 0.1 else ("shock" if not sock else "panic"); rb = 1.5 * math.sin(t * 60) if sock and t < lat else 0
    lk = (2, 0) if not sock else (0, 0)
    B(im, 128 + rb, 1190, 270, t, md, arms=(12, 12) if not sock else (60, 60), face=0, turn=2 if not sock else 0, look=lk)
    M(im, 592 - rb, 1190, 270, t, md if t < lat + 0.1 else "cry", arms=(12, 12) if not sock else ((60, 60) if t < lat else (130, 130)), face=0, turn=-2 if not sock else 0, look=(-lk[0], 0), sq=0 if t < lat else -0.1)
    ev("ngo", "ngo", GT - t + an + 1.3) if t > an + 1.3 else None
    z = kf(t, (an + 0.6, 1.0), (lat - 0.2, 1.04), (lat + 1.7, 1.08)); im = may_quay(im, z, 360, 1000)
    if t < 0.1: ev("cua", "chuong", GT - t)
    if t < ng: label(im, "SẠCH DỮ TA!", 360, 420, C["green"], t, 66, -4, delay=ss[0] + 0.9)
    elif t < lat - 0.1: label(im, "BÁNH TRÁNG NỮA NÈ!", 360, 420, C["yellow"], t, 56, 3, delay=ss[1] + 0.8)
    if t > ss[2] - 0.05: label(im, "LÀM LẠI TỪ ĐẦU!", 360, 330, C["red"], t, 64, -5, delay=ss[2] + 0.4)
    if sock and t < ss[2]: tia_nhan(im, 0.8, 360, 860, (255, 255, 255), 470, t)
    return im

def S8(t, ss):     # kêu gọi: má vẫn ăn, Mít chạy theo hút
    im = bg("burst_red").copy().convert("RGBA"); d = ImageDraw.Draw(im); cart(d, 370, 460, 1.2, t); arrow_down(d, 590, 440, t); ev("ca", "kaching", GT - t + 0.35)
    A(im, 370, 1010, 265, t, "laugh", arms=(20, 100 + 16 * math.sin(t * 15)), face=0, held=bao, rot=2 * math.sin(t * 5)); d = ImageDraw.Draw(im)
    for k in range(16): p = (t * 1.3 + k / 16) % 1; crumb(d, 380 + ((k * 61) % 260 - 110) * p, 850 - 90 * math.sin(math.pi * p) + 260 * p * p, 10, k + t * 6)
    h, q = nhay(t, 0.1, 0.4, 0.4); B(im, 150, 1170, 300, t, "happy", arms=(20, 118), face=0, held=hold_phone, hop=h, sq=q, turn=1)
    x = 570 + 34 * math.sin(t * 7); hd = M(im, x, 1190, 280, t, "brave" if t < ss[1] - 0.1 else "laugh", arms=(70, 20), face=0, rot=5 * math.cos(t * 7), step=1 if math.sin(t * 14) > 0 else -1, turn=-2)
    may(im, hd[0][0] - 6, hd[0][1] - 6, 0.46, -1, 1.0, t, nghieng=-24); ev("su", "suck", GT - t + 0.9)
    label(im, "BẤM GIỎ HÀNG", 360, 600, C["yellow"], t, 58, -3, delay=0.35)
    if t > ss[1]: label(im, "GỬI ĐỨA HAY ĂN VẶT", 360, 330, C["blue"], t, 50, 3, delay=ss[1] + 0.3)
    return im

SC = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
run()
