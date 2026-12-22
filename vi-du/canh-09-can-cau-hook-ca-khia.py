"""Cần câu đài Guide Sát Thủ 3, bản hook cà khịa: câu ba tiếng được đúng chiếc dép của má."""
import os
GOI = os.environ["GOI_SKILL"]; VD = os.environ["THU_MUC_VIDEO"]
NGHI = {(0, 0): .22, (0, 1): .4, (0, "cuoi"): .6, (2, "cuoi"): .75, (3, 1): .95, (3, 2): .5, (4, 0): .1, (4, "cuoi"): .3, (5, "cuoi"): 1.1, (6, "cuoi"): .9, (7, 2): 1.2, (7, 3): .5, (7, "cuoi"): 1.6, (8, "cuoi"): .5}
CHUYEN = {1: "cat", 2: ("lao", {"x": 90, "y": 870}), 3: ("tron", {"x": 480, "y": 800}), 4: "lia", 5: "cat", 6: "cat", 7: ("tron", {"x": 360, "y": 800}), 8: "cat"}
NHAC = {0: "bua", 2: "cang", 4: "hung", 6: "bua", 8: "vui"}
AN_PHU_DE = {(0, 0)}
MEME = [(0, 0, -.1, "dap", .45, 380, 860), (0, 0, ("cuoi", .03), "xam", .42, 380, 860), (3, 1, -.45, "dap", .4, 560, 850), (4, 2, "đầu", "dap", .35, 250, 900), (6, 1, "Hông", "chop", .2),
        (7, 2, -.6, "dap", .4, 330, 700), (7, 3, ("cuoi", .42), "dap", .4, 590, 900), (7, 3, ("cuoi", .85), "xam", .85, 590, 930)]
TIENG = [(0, 0, -.22, "vut"), (0, 0, -.1, "tat", 1.2), (0, 0, "dép", "phich"), (0, 0, ("cuoi", .03), "boom"), (0, 1, 0, "nghi"), (0, 1, ("cuoi", .05), "dun_dun"),
         (1, 0, "tạ", "thud", 1.2), (1, 1, 0, "bonk", .7), (1, 1, "Kìa", "bao_dong", .6), (1, 1, "chìm", "nuoc"),
         (2, 0, 0, "ruc", .7), (2, 0, "lưỡi", "boing"), (2, 1, ("cuoi", .05), "g_gheo"),
         (3, 1, -1.55, "don"), (3, 1, -.45, "gay"), (3, 1, -.4, "boom"), (3, 1, "cuoi", "ngo", .8), (3, 2, -.3, "dien_thoai"), (3, 2, "cạn", "ruc"),
         (4, 0, 0, "dum"), (4, 1, 0, "huyt_len"), (4, 2, "đầu", "bonk", 1.2), (4, 2, "Guide", "thien_than"),
         (5, 0, "tải", "trong_don", .8), (5, 0, "tám", "len_cap"), (5, 1, ("cuoi", .05), "nuoc"), (5, 1, ("cuoi", .5), "thang"),
         (6, 0, "gãy", "gay"), (6, 1, "giông", "set"), (6, 1, "Hông", "no", .8), (6, 1, "nướng", "slurp"), (6, 1, "cuoi", "g_xam"),
         (7, 1, 0, "quac"), (7, 1, "cuoi", "don", .8), (7, 2, -.6, "vut"), (7, 2, -.55, "boom", .9), (7, 3, -.4, "dun_dun"), (7, 3, ("cuoi", .15), "vut"), (7, 3, ("cuoi", .42), "tat", 1.3), (7, 3, ("cuoi", .44), "boom"), (7, 3, ("cuoi", .8), "g_het_cuu"),
         (8, 0, 0, "tada", .8), (8, 1, "dép", "tat", .8), (8, 1, "cuoi", "boom", .9), (8, 1, ("cuoi", .15), "g_cuoi", .8)]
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
TRE, XIN = (176, 140, 70), (36, 38, 52); _n = {}

def song(im, t, toi=0.0):   # bờ sông buổi chiều: nước bên trái, cầu ván bên phải
    if "s" not in _n:
        a = Image.new("RGB", (W, H)); d = ImageDraw.Draw(a)
        for y in range(720): u = y / 720; d.line((0, y, W, y), fill=(int(255 - 6 * u), int(176 + 50 * u), int(120 + 50 * u)))
        d.ellipse((70, 470, 250, 650), fill=(255, 240, 170)); d.polygon([(0, 720), (0, 640), (120, 590), (260, 650), (420, 600), (600, 650), (720, 610), (720, 720)], fill=(120, 160, 110), outline=INK5)
        for x in (520, 610, 680): d.line((x, 650, x + 14, 480), fill=C["wood"], width=12); [d.line((x + 14, 480, x + 14 + 80 * math.cos(q), 480 + 50 * math.sin(q) + 14), fill=(70, 140, 80), width=13) for q in (0, .7, 2.4, 3.14, 3.9, 5.4)]
        for y in range(720, H): u = (y - 720) / 560; d.line((0, y, W, y), fill=(int(110 - 50 * u), int(186 - 60 * u), int(200 - 40 * u)))
        d.line((0, 720, W, 720), fill=INK5, width=5)
        for x in (400, 640): d.rectangle((x - 18, 1130, x + 18, H), fill=C["woodd"], outline=INK5, width=5)
        for k in range(3): d.rectangle((330, 1080 + k * 40, W + 10, 1120 + k * 40), fill=(190 - k * 14, 130 - k * 10, 84 - k * 8), outline=INK5, width=5)
        _n["s"] = a
    im.paste(_n["s"], (0, 0)); d = ImageDraw.Draw(im)
    for k in range(9): x = (k * 97 + 30 * math.sin(t + k)) % 330; y = 770 + k * 55; d.arc((x, y, x + 80, y + 18), 190, 350, fill=(220, 244, 246), width=5)
def can(im, hx, hy, goc, dai, cong=0.0, xin=False, day=None, w=13, gay=None):
    """Cần câu từ tay (hx, hy); goc: độ (0 hướng trái, 90 hướng lên); cong: ngọn oằn xuống. day: điểm cuối dây. Trả về ngọn cần."""
    a = math.radians(180 - goc); dx, dy = math.cos(a), -math.sin(a); nx, ny = -abs(dy) * .4, 1; d = ImageDraw.Draw(im); P = []
    for k in range(-3, 31):
        u = k / 30; P.append((hx + dx * dai * u * (1 - .18 * cong * max(0, u)) + nx * dai * .42 * cong * max(0, u) ** 2.4, hy + dy * dai * u + ny * dai * .42 * cong * max(0, u) ** 2.4))
    if gay: P = P[:int(3 + 30 * gay)]
    n = len(P)
    for vien in (1, 0):
        for k in range(n - 1): q = max(2, w * (1 - .82 * k / 33)); d.line((*P[k], *P[k + 1]), fill=INK5 if vien else ((XIN if k > 8 else (190, 40, 50)) if xin else TRE), width=int(q + (6 if vien else 0)))
    if not xin:
        for k in range(4, n - 1, 5): d.ellipse((P[k][0] - 7, P[k][1] - 7, P[k][0] + 7, P[k][1] + 7), fill=(140, 104, 50), outline=INK5, width=2)
    else:
        for k in [k for k in (9, 16, 23) if k < n]: d.ellipse((P[k][0] - 5, P[k][1] - 5, P[k][0] + 5, P[k][1] + 5), fill=C["yellow"])
    if day: d.line((*P[-1], *day), fill=(255, 255, 255), width=3)
    return P[-1]
def phao(d, x, y, chim=0.0):
    if chim < .6:
        d.rounded_rectangle((x - 8, y - 46 + 50 * chim, x + 8, y), 7, fill=C["red"], outline=INK5, width=4)
        if chim < .4: d.rectangle((x - 5, y - 26 + 26 * chim, x + 5, y - 12), fill=C["yellow"])
    for r in (26, 44): d.arc((x - r, y - r * .3, x + r, y + r * .3), 0, 360, fill=(230, 248, 250), width=4)
def ca(im, x, y, s, t=0.0, mat="le_luoi", quay=1, rot=0.0):
    """Con cá bự, đầu bên phải khi quay=1."""
    n = int(760 * s); L = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(L); o = n / 2; lw = max(3, int(7 * s)); P = lambda a, b: (o + a * s, o + b * s); v = 26 * math.sin(t * 11); mau, bg_ = (244, 146, 70), (255, 226, 170)
    d.polygon([P(-150, 0), P(-290, -110 + v), P(-250, v * .5), P(-290, 110 + v)], fill=(230, 110, 50), outline=INK5, width=lw); d.polygon([P(-70, -120), P(30, -205), P(100, -110)], fill=(230, 110, 50), outline=INK5, width=lw)
    d.ellipse((*P(-190, -140), *P(210, 140)), fill=mau, outline=INK5, width=lw); d.chord((*P(-176, -120), *P(196, 128)), 20, 160, fill=bg_)
    for a in range(4):
        for b in range(2): X, Y = -110 + a * 48, -40 + b * 46; d.arc((*P(X - 22, Y - 22), *P(X + 22, Y + 22)), 270, 90, fill=(214, 104, 46), width=max(2, int(5 * s)))
    d.polygon([P(-30, 50), P(-80, 110 + v * .6), P(20, 92)], fill=(230, 110, 50), outline=INK5, width=lw)
    if mat == "le_luoi": d.arc((*P(80, -76), *P(140, -16)), 190, 350, fill=INK5, width=lw)
    else: d.ellipse((*P(76, -84), *P(146, -14)), fill=(255, 255, 255), outline=INK5, width=lw); d.ellipse((*P(104, -60), *P(126, -38)), fill=INK5)
    d.ellipse((*P(60, 0), *P(104, 26)), fill=(255, 150, 130))
    if mat == "le_luoi": d.chord((*P(120, -10), *P(196, 62)), 0, 180, fill=(150, 40, 50), outline=INK5, width=lw); d.rounded_rectangle((*P(146, 34), *P(178, 104)), int(15 * s), fill=(255, 130, 150), outline=INK5, width=lw)
    else: d.ellipse((*P(146, 10), *P(190, 66)), fill=(150, 40, 50), outline=INK5, width=lw)
    if quay < 0: L = L.transpose(Image.FLIP_LEFT_RIGHT)
    if rot: L = L.rotate(-rot, resample=Image.BICUBIC)
    dan(im, L, int(x - o), int(y - o))
def toe(d, x, y, t, t0, s=1.0):   # nước văng
    p = (t - t0) / .7
    if 0 < p < 1:
        for k in range(9): a = -math.pi * (k + .5) / 9; X = x + math.cos(a) * 170 * s * p; Y = y + math.sin(a) * 260 * s * p + 260 * s * p * p; r = 17 * s * (1 - p * .7); d.ellipse((X - r, Y - r, X + r, Y + r), fill=(160, 222, 246), outline=INK5, width=4)
def noi(d, x, y, t, s=1.0):   # nồi nước sôi
    for k in range(4): p = (t * 1.1 + k / 4) % 1; r = (14 + 20 * p) * s; X = x + (-50 + k * 33) * s + 8 * math.sin(t * 5 + k); Y = y - (90 + 110 * p) * s; d.ellipse((X - r, Y - r, X + r, Y + r), outline=(255, 255, 255), width=6)
    for sx in (-1, 1): d.arc((x + sx * 105 * s - 28 * s, y - 40 * s, x + sx * 105 * s + 28 * s, y + 10 * s), 0, 360, fill=INK5, width=int(10 * s))
    d.rounded_rectangle((x - 100 * s, y - 70 * s, x + 100 * s, y + 70 * s), int(26 * s), fill=(150, 164, 186), outline=INK5, width=6); d.rounded_rectangle((x - 110 * s, y - 86 * s, x + 110 * s, y - 60 * s), 10, fill=(190, 202, 220), outline=INK5, width=6)
    for k in range(5): p = (t * 2 + k / 5) % 1; a = math.sin(p * math.pi) * 13 * s; X = x + (-70 + k * 35) * s; d.ellipse((X - a, y - 88 * s - a, X + a, y - 88 * s + a), fill=(220, 240, 250), outline=INK5, width=3)
def non(im, x, y, s, rot=0.0):   # nón lá
    n = int(300 * s); L = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(L); o = n / 2; d.polygon([(o, o - 80 * s), (o - 125 * s, o + 34 * s), (o + 125 * s, o + 34 * s)], fill=(246, 226, 168), outline=INK5, width=max(3, int(6 * s))); [d.line((o, o - 74 * s, o + q * 40 * s, o + 30 * s), fill=(214, 184, 120), width=3) for q in (-2, -1, 0, 1, 2)]
    if rot: L = L.rotate(-rot, resample=Image.BICUBIC)
    dan(im, L, int(x - o), int(y - o))

def thuyen(im, x, y, t, mood, arms, hop=0.0, turn=0, look=(0, 0), s=250):
    """Bông ngồi thuyền nhỏ trước cầu ván. Trả về vị trí tay."""
    y += 5 * math.sin(t * 2.6); h = B(im, x, y, s, t, mood, arms=arms, face=0, hop=hop, turn=turn, look=look); d = ImageDraw.Draw(im)
    d.polygon([(x - 190, y - 74), (x + 190, y - 74), (x + 130, y + 32), (x - 130, y + 32)], fill=(224, 92, 84), outline=INK5, width=6); d.rectangle((x - 172, y - 58, x + 172, y - 40), fill=(255, 246, 228)); [d.arc((x - 230 + k * 92, y + 16, x - 130 + k * 92, y + 46), 180, 360, fill=(230, 248, 250), width=7) for k in range(5)]
    return h

def dep(im, x, y, s=1.0, rot=0.0):   # dép lào của má
    n = int(300 * s); L = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(L); o = n / 2; lw = max(3, int(6 * s)); P = lambda a, b: (o + a * s, o + b * s)
    d.rounded_rectangle((*P(-52, -122), *P(52, 122)), int(52 * s), fill=(40, 90, 190), outline=INK5, width=lw); d.rounded_rectangle((*P(-38, -108), *P(38, 108)), int(38 * s), fill=(120, 190, 250))
    for sx in (-1, 1): d.line((*P(0, -62), *P(sx * 24, -30), *P(sx * 46, 26)), fill=INK5, width=int(24 * s), joint="curve"); d.line((*P(0, -62), *P(sx * 24, -30), *P(sx * 46, 26)), fill=C["yellow"], width=int(14 * s), joint="curve")
    if rot: L = L.rotate(-rot, resample=Image.BICUBIC)
    dan(im, L, int(x - o), int(y - o))

def S0(t, ss):    # hook: giật cần lên, chiếc dép bay thẳng vô mặt
    im = Image.new("RGBA", (W, H)); song(im, t); hit = .12; lui = ss[1] - .15
    if t < lui:
        sau = t > hit; tuot = kf(t, (hit + .5, 0), (hit + 1.3, 1)); h, q = nhay(t, hit, .4, .35)
        hd = M(im, 420, 1130, 390, t, "panic" if not sau else ("dizzy" if tuot < 1 else "cry"), arms=(110, 40), face=0, turn=-1, rot=kf(t, (0, -4), (hit, 0), (hit + .1, 13), (hit + .5, 0)) + (2 * math.sin(t * 15) if sau else 0), hop=h, sq=q)
        mx, my = 415, 890
        X, Y, R = (mx - 260 * (1 - t / hit), my - 130 * (1 - t / hit), -90 + 500 * t) if not sau else (mx - 5 - 110 * tuot, my + 10 + 90 * tuot + 6 * math.sin(t * 9), 14 + 50 * tuot)
        can(im, hd[0][0], hd[0][1], 62, 330, .25, day=(X, Y - 60), w=15); dep(im, X, Y, 1.15, R); d = ImageDraw.Draw(im)
        if sau: sao_quay(d, 420, 660, t, 1.3); cham_than(d, 610, 700, t, hit, .95, "BÉP!")
        B(im, 150, 1330, 250, t, "laugh", arms=(20, 110 + 12 * math.sin(t * 18)), face=0, turn=1, rot=5 * math.sin(t * 14))
        im = may_quay(im, 1.02 + .05 * t, 400, 860); ra = luc(0, "Ra")
        if t < ra: chu_hook(im, [("CÂU 3 TIẾNG", C["white"]), ("ĐƯỢC 1 CHIẾC DÉP", C["yellow"])], t, 280)
        else: chu_hook(im, [("RA CHỢ MUA CÁ", C["white"]), ("ĐI BA!", C["yellow"])], t, 280, ra)
        return im
    u = t - lui; hd = M(im, 540, 1095, 330, t, "shock" if u < 1 else "panic", arms=(104, 30), face=0, turn=-1, look=(-2, -1)); dep(im, hd[0][0] - 10, hd[0][1] - 60, .8, -12 + 6 * math.sin(t * 8))
    thuyen(im, 190, 1225, t, "shock", (120, 120), turn=1, look=(2, -1), s=230)
    def ma(L): A(L, 200, 430, 290, t, "angry", arms=(120, 120), face=0)
    vong(im, ma, 210, 600, 175, t, lui + .55); im = may_quay(im, kf(u, (0, 1.35), (.3, 1.0)), 480, 860); label(im, "DÉP CỦA MÁ!!!", 400, 330, C["red"], t, 72, -5, delay=lui + .5); return im

def S1(t, ss):    # cần nặng oằn tay, phao chìm
    im = Image.new("RGBA", (W, H)); song(im, t); c = ss[1] - .1; nang = kf(t, (.3, 0), (1.4, 1), (c, 1)); lac = 5 * math.sin(t * 24) * nang
    hd = M(im, 580, 1095, 310, t, "cry" if t < c else "panic", arms=(70 - 18 * nang + lac, 40), face=0, turn=-1, look=(-2, 0), rot=-9 * nang, sq=-.07 * nang)
    ch = min(1, max(0, (t - c) / .3)); py = 875 + 6 * math.sin(t * 3); can(im, hd[0][0], hd[0][1], 40 - 16 * nang + lac * .5, 500, .2 + .3 * ch, day=(90, py - 30 + 40 * ch), w=20); d = ImageDraw.Draw(im); phao(d, 90, py, ch); toe(d, 90, 875, t, c, .7); mo_hoi(d, 590, 800, t, 1.1)
    once("bu", "bup", t, c); once("to", "slurp", t, c + .05)
    thuyen(im, 215, 1225, t, "worry" if t < c else "shock", (20 if t < c else 110, 20), turn=1 if t < c else -1, look=(1, -1) if t < c else (-1, -2), s=230); im = may_quay(im, kf(t, (c, 1.0), (c + .25, 1.12)), 200, 1000)
    if t < c: label(im, "NẶNG NHƯ CỤC TẠ!", 400, 480, C["orange"], t, 60, -4, delay=.6)
    else: label(im, "PHAO CHÌM!", 360, 480, C["red"], t, 68, -5, delay=c + .1)
    dong_ho(im, 120 - t, t=t); return im

def duoi_nuoc(im, t):
    if "n" not in _n:
        a = Image.new("RGB", (W, H)); d = ImageDraw.Draw(a)
        for y in range(H): u = y / H; d.line((0, y, W, y), fill=(int(70 - 40 * u), int(170 - 90 * u), int(200 - 70 * u)))
        d.ellipse((-100, 1150, 500, 1400), fill=(150, 130, 90), outline=INK5, width=6); d.ellipse((300, 1170, 900, 1420), fill=(170, 148, 104), outline=INK5, width=6); _n["n"] = a
    im.paste(_n["n"], (0, 0)); d = ImageDraw.Draw(im)
    for k, x in enumerate((50, 110, 610, 680)): d.line([(x + 18 * math.sin(t * 2 + k + q * .7) * q / 6, 1220 - q * 46) for q in range(7)], fill=(60, 150, 90), width=20, joint="curve")
    for k in range(8): p = (t * .35 + k / 8) % 1; X = (k * 131) % 700 + 10 * math.sin(t * 4 + k); Y = 1250 - 1000 * p; r = 8 + k % 4 * 4; d.ellipse((X - r, Y - r, X + r, Y + r), outline=(220, 246, 250), width=4)
def S2(t, ss):    # dưới nước: con cá bự ngậm mồi, lè lưỡi
    im = Image.new("RGBA", (W, H)); duoi_nuoc(im, t); x = kf(t, (0, -200), (.7, 330)); y = 820 + 18 * math.sin(t * 3); lac = 12 * math.sin(t * 9) if t > 1.2 else 0; d = ImageDraw.Draw(im); d.line((560, -10, x + 180, y + 26), fill=(255, 255, 255), width=5)
    ca(im, x, y, .98, t, "le_luoi" if t > .8 else "so", 1, lac * .7)
    d = ImageDraw.Draw(im); d.arc((x + 150, y + 10, x + 192, y + 60), 0, 200, fill=(230, 236, 240), width=7)
    for k, (a, b) in enumerate(((120, 1080), (590, 1110))): mini(im, a, b - 16 * abs(math.sin(t * 6 + k)), 38, t, "cuoi", (250, 200, 120), "tron", .9, 0, k)
    once("hi", "hihi", t, 1.0); once("hi2", "hihi", t, 2.0); im = may_quay(im, kf(t, (0, 1.0), (.9, 1.12), (ss[1], 1.0)), 400, 820)
    if t < ss[1]: bong_noi(im, "Lêu lêu!", 480, 560, t, .9, 50, (0, 1)); label(im, "CÁ BỰ TỚI RỒI!", 360, 350, C["orange"], t, 58, -3, delay=.5)
    else: label(im, "ĐỪNG CÓ GIẬT!", 360, 360, C["red"], t, 64, -4, delay=ss[1] + .7); bong_noi(im, "Giật đi, giật đi!", 440, 590, t, ss[1] + .6, 42, (0, 1)); once("hi3", "hihi", t, ss[1] + .8)
    return im

def S3(t, ss):    # giật, gãy cần, má gọi
    im = Image.new("RGBA", (W, H)); song(im, t); g = ss[1] - .45; m = ss[2] - .3; d = ImageDraw.Draw(im); py = 875
    if t < m:
        gian = kf(t, (.4, 0), (g - .4, .7), (g, 1.3)); h, q = nhay(t, g + .02, .4, .5)
        rg = 4 * math.sin(t * 60) if g - .6 < t < g else 0
        hd = M(im, 580 + rg, 1095, 310, t, "brave" if t < g else "cry", arms=(kf(t, (.3, 70), (g - .45, 60), (g, 118)), 40) if t < g else (90, 60), face=0, turn=-1, look=(-2, 0), rot=kf(t, (.4, 0), (g - .45, -10), (g, 14), (g + .3, 0)), hop=h, sq=q)
        if t < g: can(im, hd[0][0], hd[0][1], kf(t, (.4, 36), (g, 58)), 470, gian, day=(90, py), w=17)
        else:
            u = t - g; can(im, hd[0][0], hd[0][1], 46, 470, 0, w=17, gay=.42); L = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); can(L, 380, 210, 0, 300, 0, w=11); L = L.rotate(500 * u, resample=Image.BICUBIC); dan(im, L, int(300 - 520 * u - 210), int(700 - 700 * u + 1000 * u * u - 210)); d = ImageDraw.Draw(im); cham_than(d, 330, 640, t, g, 1.3, "RẮC!")
        d = ImageDraw.Draw(im); toe(d, 90, 875, t, g, .8); once("ra", "rop", t, g); once("rb", "thud", t, g + .02); once("sl", "whoosh", t, g - .15)
        if t > g + .5: bong_noi(im, "Hí hí, bái bai!", 180, 860, t, g + .5, 32, (-.3, 1)); once("hi", "hihi", t, g + .6)
        thuyen(im, 215, 1225, t, "worry" if t < g - .5 else "shock", (20, 20) if t < g - .5 else (120, 120), turn=1, look=(2, -1), s=230); im = may_quay(im, kf(t, (0, 1.1), (g - .1, 1.4), (g + .1, 1.0)), 560, 900, rung(t, g, .5, 22))
        if t < g: label(im, "GIẬT NÈEE!", 380, 420, C["yellow"], t, 70, -6, delay=.4)
        else: label(im, "GÃY CẦN!", 420, 430, C["red"], t, 74, -5, delay=g + .35)
    else:
        u = t - m; M(im, 580, 1095, 310, t, "cry", arms=(130, 130), face=0, turn=-1); thuyen(im, 215, 1225, t, "panic", (130, 130), hop=0, look=(0, -2), s=230)
        def bep(L): LD = ImageDraw.Draw(L); noi(LD, 285, 300, t, .8); A(L, 120, 420, 245, t, "normal", arms=(15, 120), face=0, turn=2, held=hold_phone)
        vong(im, bep, 215, 560, 185, t, m); once("ch", "chuong", t, m); label(im, "MÁ GỌI!", 520, 480, C["red"], t, 64, -5, delay=m + .2)
    dong_ho(im, max(5, 14 - 1.4 * t), t=t); return im

def S4(t, ss):    # Bông rút cần như rút kiếm
    im = bg("burst_blue").copy().convert("RGBA"); lo = ss[2]
    if t < ss[1]: im.alpha_composite(Image.new("RGBA", (W, H), (14, 16, 44, 200)))
    gd = luc(2, "Guide")
    k = ease_out_back(t / .4); h, q = nhay(t, lo + .05, .42, .5); hd = B(im, 210, 1130, 350 * max(.2, k), t, "brave" if t < lo else "laugh", arms=(28, kf(t, (.3, 20), (.7, 118))), face=0, acc=("kinh",) if t < lo else (), hop=h, sq=q, turn=1)
    can(im, hd[1][0], hd[1][1], 180 - kf(t, (.3, 100), (.7, 62)), 60 + 440 * ease((t - .4) / .4), .08 * math.sin(t * 5), xin=True, w=19); d = ImageDraw.Draw(im); u = t - .9
    if 0 < u < .5: tx = hd[1][0] + 235; ty = hd[1][1] - 440; sparkle(d, tx, ty, 90 * math.sin(u / .5 * math.pi), C["yellow"])
    once("sw", "whoosh", t, .4); once("cl", "ding", t, .9)
    if t > ss[1] - .2: v = t - ss[1] + .2; x = kf(v, (0, 900), (.3, 575)); hh, qq = nhay(v, .4, .35, .4); M(im, x, 1220, 280, t, "panic" if t < lo + .5 else "love", arms=(136, 136) if t < lo + .5 else (60, 60), face=0, turn=-2, look=(-2, -2), hop=hh, sq=qq)
    im = may_quay(im, kf(t, (0, 1.25), (.5, 1.0)), 300, 900)
    if t < ss[1] - .1: label(im, "ĐỂ ĐÓ CHO TUI!", 360, 340, C["yellow"], t, 60, -4, delay=.4)
    elif t < gd: label(im, "KIẾM HẢ?!", 230, 400, C["red"], t, 64, -5, delay=ss[1] + .3)
    else: label(im, "GUIDE SÁT THỦ 3", 270, 350, C["green"], t, 52, -3, delay=gd); small_caption(im, "Hình minh họa, thông tin theo mô tả của shop", 290, 425, t, gd + .1)
    return im

def S5(t, ss):    # giằng co: cần oằn cong, kéo từ từ, cá bay lên bờ
    im = Image.new("RGBA", (W, H)); song(im, t); het = ss[1] + SENT[5][1][1] + .05; cong = kf(t, (0, .2), (.7, 1.0), (het, 1.05), (het + .15, 0)); keo = math.sin(t * 5) * .12 if t < het else 0
    hd = B(im, 520, 1095, 320, t, "brave" if t < het else "laugh", arms=(kf(t, (0, 60), (1, 92)), 40), face=0, turn=-1, look=(-2, 0), rot=(9 + 3 * math.sin(t * 5)) if t < het else 0, step=1 if math.sin(t * 7) > .6 and t < het else 0)
    fx = kf(t, (.5, 60), (het, 200)); fy = 985; tip_day = (fx + 60, fy - 40)
    if t < het:
        p = .5 + .5 * math.sin(t * 6); ca(im, fx, fy + 60 - 50 * p, .5, t * 2, "so", 1, -28 + 14 * math.sin(t * 13)); d = ImageDraw.Draw(im); im.paste(_n["s"].crop((0, 1040, 327, 1190)), (0, 1040)); [d.arc((k * 90 - 20 + 12 * math.sin(t * 6 + k), 1024, k * 90 + 70, 1056), 180, 360, fill=(230, 248, 250), width=7) for k in range(4)]
        for q in range(5): toe(d, fx, 1030, t, .7 + q * .85, .6); once(f"to{q}", "slurp" if q % 2 else "bup", t, .7 + q * .85) if .7 + q * .85 < het else None
    can(im, hd[0][0], hd[0][1], 52, 500, max(0, cong + keo), xin=True, day=tip_day if t < het else None, w=17); d = ImageDraw.Draw(im)
    if t > ss[1] - .2: M(im, 640, 1290 + 300 * (1 - ease_out_back((t - ss[1] + .2) / .35)), 270, t, "smug" if t < het else "love", arms=(100, 15), face=0, turn=-2, look=(-2, -1))
    if t >= het:
        u = min(1, (t - het) / .9); X = 200 + 160 * u; Y = 985 - 560 * math.sin(math.pi * u * .62) ; ca(im, X, Y, .62, t * 2, "so", 1, 380 * u); d = ImageDraw.Draw(im); toe(d, 200, 1000, t, het, 1.2); once("bay", "boing", t, het); once("ta", "tada", t, het + .4)
    im = may_quay(im, kf(t, (0, 1.15), (.5, 1.0)), 420, 900, (3 * math.sin(t * 50), 3 * math.cos(t * 43)) if .7 < t < het else rung(t, het, .4, 14))
    if t < het: label(im, "TẢI TĨNH 8,2kg", 360, 340, C["red"], t, 62, -3, delay=luc(0, "tải")); small_caption(im, "Thông số theo mô tả của shop", 360, 415, t, luc(0, "tải") + .2)
    else: label(im, "DÍNH RỒI!", 520, 380, C["green"], t, 70, -5, delay=het + .2)
    return im

def S6(t, ss):    # lưu ý: kéo từ từ; tránh dây điện, trời giông
    s2 = ss[1] - .1; im = Image.new("RGBA", (W, H)); song(im, t); d = ImageDraw.Draw(im)
    if t < s2:
        gi = luc(0, "gãy"); k = .75 + .12 * math.sin(t * 4)
        im = bg("grid").copy().convert("RGBA"); d = ImageDraw.Draw(im); d.line((360, 440, 360, 900), fill=(255, 255, 255), width=6)
        can(im, 300, 850, 62, 330, k, xin=True, day=(110, 850), w=14); d = ImageDraw.Draw(im); d.ellipse((82, 846, 138, 902), fill=(110, 116, 136), outline=INK5, width=6); d.text((110, 874), "kg", font=font(26), fill=(255, 255, 255), anchor="mm")
        if t < gi: can(im, 660, 850, 62, 330, .3, xin=True, day=(470, 800), w=14)
        else: can(im, 660 + 8 * math.sin(t * 40) * math.exp(-(t - gi) * 3), 850, 78, 330, 0, xin=True, w=14, gay=.55); L = Image.new("RGBA", (320, 320), (0, 0, 0, 0)); can(L, 260, 160, 30, 170, 0, xin=True, w=9); u = t - gi; L = L.rotate(260 * min(u, .8)); dan(im, L, int(370 - 60 * min(u, .8)), int(470 + 420 * min(u, .8) ** 2)); d = ImageDraw.Draw(im); cham_than(d, 540, 520, t, gi, .8, "RẮC!"); once("ra", "rop", t, gi)
        label(im, "KÉO TỪ TỪ", 180, 380, C["green"], t, 46, -3, delay=.5); label(im, "GIẬT MẠNH", 545, 380, C["red"], t, 46, 3, delay=gi - .2)
        B(im, 190, 1180, 290, t, "happy", arms=(20, 112), face=0, turn=1); M(im, 540, 1180, 290, t, "normal" if t < gi else "shock", arms=(20, 20) if t < gi else (100, 100), face=0, look=(0, -2))
    else:
        u = t - s2; gn = luc(1, "Hông") - s2; im.alpha_composite(Image.new("RGBA", (W, H), (20, 24, 60, int(170 * min(1, max(0, (u - 1.0) / .4)))))); d = ImageDraw.Draw(im)
        d.rectangle((90, 420, 122, 960), fill=(150, 150, 160), outline=INK5, width=5); d.rectangle((40, 470, 172, 492), fill=(150, 150, 160), outline=INK5, width=5); [d.arc((-60 + 0 * q, 400 + q * 40, 860, 560 + q * 40), 10, 170, fill=(30, 30, 40), width=7) for q in range(2)]
        K = Image.new("RGBA", (W, H), (0, 0, 0, 0)); hd = M(K, 540, 1095, 300, t, "normal" if u < 1.3 else ("panic" if u < gn else "dizzy"), arms=(80, 20) if u < gn else (100, 100), face=0, turn=-1, look=(-1, -2), hop=nhay(u, 1.45, .4, .7)[0])
        if u > gn: K = Image.merge("RGBA", [c.point(lambda v: int(v * .42)) for c in K.split()[:3]] + [K.split()[3]])   # gấu cháy khét
        im.alpha_composite(K)
        if u > gn:
            d = ImageDraw.Draw(im)
            for q in range(6): p = (t * .9 + q / 6) % 1; X = 480 + (q * 47) % 130 + 14 * math.sin(t * 5 + q); Y = 790 - 260 * p; a = 14 + 34 * p; d.ellipse((X - a, Y - a, X + a, Y + a), fill=(150, 150, 160), outline=INK5, width=4)
        if u < 2.0: can(im, hd[0][0], hd[0][1], 56, 300 * (1 - .8 * ease((u - 1.5) / .4)), 0, xin=True, w=15); 
        if 1.4 < u < 1.9 or 2.3 < u < 2.5: d = ImageDraw.Draw(im); d.polygon([(470, 260), (400, 440), (455, 440), (410, 600), (540, 400), (480, 400), (540, 260)], fill=C["yellow"], outline=INK5, width=6)
        if u > 1.0: d = ImageDraw.Draw(im); [d.line(((k * 71 + 300 * u) % 760, (k * 137 + 1500 * u) % 1280, (k * 71 + 300 * u) % 760 + 8, (k * 137 + 1500 * u) % 1280 + 46), fill=(180, 210, 240), width=4) for k in range(34)]
        thuyen(im, 215, 1225, t, "normal", (20, 120), turn=1, s=230); once("no", "thud", t, s2 + 1.4); im = may_quay(im, 1.0, dich=rung(t, s2 + 1.4, .5, 16)); loe(im, t, s2 + 1.4, .25)
        if u > gn: label(im, "GẤU NƯỚNG MUỐI ỚT", 360, 340, C["orange"], t, 56, -4, delay=s2 + gn + .15)
        elif u < 1.3: label(im, "TRÁNH XA DÂY ĐIỆN", 380, 340, C["red"], t, 52, -3, delay=s2 + .3)
        else: label(im, "TRỜI GIÔNG: DẸP CẦN", 360, 340, C["blue"], t, 50, -3, delay=s2 + 1.6)
    return im

def S7(t, ss):    # má khen cá, Mít giật thêm cú nữa, móc trúng nón má
    im = Image.new("RGBA", (W, H)); song(im, t); mo = ss[2] - .75; lay = mo - .5; bay = t > mo; doi = ss[3] - .2; nem = luc(3, "cuoi") + .15; tr = nem + .27; x, r, st = di(t, -160, 190, 0, .8, 6)
    d = ImageDraw.Draw(im); d.rectangle((-10, 1080, 340, 1200), fill=(190, 130, 84), outline=INK5, width=5); d.line((-10, 1120, 340, 1120), fill=INK5, width=4); d.line((-10, 1160, 340, 1160), fill=INK5, width=4)
    hm = A(im, x, 1095, 310, t, ("love" if t < ss[1] else "happy") if not bay else ("shock" if t < doi else "angry"), arms=((20, 90) if not bay else (130, 130)) if t < doi else (30, kf(t, (doi, 90), (doi + .3, 138), (nem - .1, 146), (nem + .1, 70))), face=0, rot=r if t < doi else kf(t, (nem - .2, -7), (nem + .08, 14), (nem + .4, 0)), step=st, turn=1, look=(0, -2) if bay and t < doi else (2, 0))
    dau_bong = lambda: thuyen(im, 400, 1240, t, "happy" if t < lay else ("shock" if t < ss[2] else "panic"), (20, 20) if t < ss[2] else (130, 110), turn=0 if t < lay else -1, look=(-1, -1))
    if t < ss[1] + .4: ca(im, 360, 740 + 12 * math.sin(t * 3), .52 * max(.1, ease_out_back((t - .3) / .35)), t * 1.6, "so", 1, -8)
    hd = M(im, 590, 1095, 300, t, "laugh" if t < ss[1] else ("smug" if t < mo else ("brave" if t < mo + .4 else ("panic" if t < tr else "dizzy"))), arms=(kf(t, (ss[1], 40), (ss[1] + .4, 60), (lay, 50), (mo, 128)), 30), face=0, turn=-1, look=(-2, 0), rot=kf(t, (lay, 0), (mo - .15, -10), (mo + .05, 12), (mo + .5, 0)))
    if t > ss[1] - .1:
        if not bay: tip = (330 + 30 * math.sin(t * 2), 760); can(im, hd[0][0], hd[0][1], 50, 330, .1, xin=True, day=(x + 60, 690) if t > lay else tip, w=15); non(im, x, 755, .95, 0) if x > -150 else None
        else:
            u = t - mo; nx_ = 330 + 40 * math.sin(u * 5) * math.exp(-u * .4); p = ease(u / .35); X, Y = x + (nx_ - x) * p, 755 + (620 - 755) * p; can(im, hd[0][0], hd[0][1], 74, 380, .25 + .1 * math.sin(u * 8), xin=True, day=(X, Y - 70), w=15); non(im, X, Y, .95, 16 * math.sin(u * 6)); once("mo", "whoosh", t, mo); once("bo", "boing", t, mo + .1); once("ngo", "ngo", t, mo + .4)
    else: non(im, x, 755, .95, r)
    dau_bong()
    if t > doi:
        if t < nem: dep(im, hm[1][0] + 6, hm[1][1] - 62, .85, 10 + 8 * math.sin(t * 20))
        else: p = min(1, (t - nem) / (tr - nem)); roi = max(0, t - tr - .35); dep(im, hm[1][0] + (590 - hm[1][0]) * p if p < 1 else 588, (720 - 90 * math.sin(math.pi * p) + 140 * p) + 500 * roi ** 2, .95, 900 * (t - nem) if p < 1 else 16)
        if t > tr: d = ImageDraw.Draw(im); cham_than(d, 520, 640, t, tr, 1, "BÉP!"); sao_quay(d, 590, 740, t, 1.1)
    im = may_quay(im, kf(t, (0, 1.0), (mo, 1.0), (mo + .2, 1.12), (mo + 1.2, 1.0)), 300, 820, rung(t, mo, .4, 16))
    if t < ss[1]: label(im, "CÁ BỰ DỮ TA!", 380, 420, C["green"], t, 62, -4, delay=.6); once("di", "ding", t, .5)
    elif t < mo: label(im, "GIẬT NỮA NÈ!", 400, 420, C["yellow"], t, 60, -4, delay=ss[1] + .7)
    elif t > doi: label(im, "CHẠY ĐI MÍT!", 370, 400, C["yellow"], t, 66, 4, delay=doi + .25)
    elif t > ss[2]: label(im, "DÍNH NÓN MÁ!", 380, 400, C["red"], t, 64, -5, delay=ss[2] + .5)
    return im

def S8(t, ss):
    im = bg("burst_red").copy().convert("RGBA"); d = ImageDraw.Draw(im); cart(d, 370, 460, 1.2, t); arrow_down(d, 590, 440, t); once("ca", "kaching", t, .35)
    h, q = nhay(t, .1, .4, .4); B(im, 150, 1170, 300, t, "happy", arms=(20, 118), face=0, held=hold_phone, hop=h, sq=q, turn=1); hd = M(im, 570, 1180, 300, t, "happy" if t < ss[1] else "laugh", arms=(96 + 8 * math.sin(t * 8), 20), face=0, turn=-1); can(im, hd[0][0], hd[0][1], 74, 330, .3 + .12 * math.sin(t * 8), xin=True, w=15); dep(im, 362, 1050, .7, 16 * math.sin(t * 8))
    label(im, "BẤM GIỎ HÀNG", 330, 620, C["yellow"], t, 56, -3, delay=.35)
    if t > ss[1]: label(im, "GỬI ÔNG CHUYÊN CÂU DÉP", 360, 330, C["blue"], t, 46, 3, delay=ss[1] + .3); once("hi", "hihi", t, ss[1] + .8)
    return im
SC = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
run()
