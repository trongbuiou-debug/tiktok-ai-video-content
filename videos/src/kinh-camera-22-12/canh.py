"""Kính bảo vệ camera 2 tầng: camera "ở trần", mặc đồ cho nó. Ảnh sản phẩm thật có mặt ở mọi cảnh."""
import os
GOI = os.environ["GOI_SKILL"]; VD = os.environ["THU_MUC_VIDEO"]
NGHI = {(0, 0): .12, (0, 1): .45, (0, "cuoi"): .25, (1, 2): .05, (1, "cuoi"): .15, (2, 1): .5, (2, "cuoi"): .35, (3, 1): .6, (3, 2): .2, (4, 2): .2, (4, "cuoi"): .75,
        (5, 0): .55, (5, "cuoi"): .6, (6, 1): .6, (6, "cuoi"): .15, (7, 0): .85, (7, 2): .2, (7, 3): .95, (7, "cuoi"): .9, (8, "cuoi"): .9}
CHUYEN = {1: "cat", 2: ("lao", {"x": 560, "y": 1120}), 3: "lia", 4: "cat", 5: ("tron", {"x": 360, "y": 760}), 6: "cat", 7: ("tron", {"x": 360, "y": 700}), 8: "lia"}
NHAC = {0: "bua", 2: "cang", 3: "bua", 4: "cang", 5: "hung", 7: "vui", 8: "bua"}
AN_PHU_DE = {(0, 0)}
MEME = [(0, 0, ("cuoi", .03), "dap", .42, 400, 620), (2, 1, -.42, "dap", .35, 400, 700), (3, 1, -.3, "chop", .22), (4, 1, "Tuột", "xam", .35, 500, 700), (5, 2, "đường", "dap", .35, 560, 950),
        (7, 3, -.62, "xam", .5, 400, 800), (8, 1, ("cuoi", .15), "dap", .4, 540, 900)]
TIENG = [(0, 0, 0, "vut"), (0, 0, "trần", "phich"), (0, 0, ("cuoi", .03), "boom"), (0, 1, 0, "nghi", .8), (0, 1, ("cuoi", .05), "bum"),
         (1, 0, "má", "tim", .8), (1, 1, 0, "whoosh"), (1, 2, "Khỏi!", "buzz", .8), (1, 2, ("cuoi", .05), "quac"),
         (2, 0, "khóa", "clink"), (2, 0, ("cuoi", .05), "dun_dun"), (2, 1, -.42, "keng"), (2, 1, ("cuoi", .05), "g_gheo"),
         (3, 0, "dán", "rop"), (3, 0, "tiền", "kaching", .7), (3, 1, -.35, "chup"), (3, 1, "cuoi", "ngo", .8), (3, 2, "nhát", "hihi"),
         (4, 0, 0, "dun_dun", .8), (4, 1, "Tuột", "huyt_len"), (4, 2, -.1, "vut"), (4, 2, ("cuoi", .05), "boing"), (4, 2, ("cuoi", .35), "ding"),
         (5, 0, -.5, "thien_than"), (5, 0, "tầng", "tada", .7), (5, 1, 0, "quay_so"), (5, 2, 0, "nghi", .7), (5, 2, "đường", "tat"), (5, 2, "cuoi", "huyt_xuong"),
         (6, 0, "Lau", "slurp", .7), (6, 1, "trầy", "keng"), (6, 1, ("cuoi", .05), "lap_lanh"), (6, 2, ("cuoi", .05), "g_que"),
         (7, 0, -.7, "chup"), (7, 0, 0, "thien_than", .7), (7, 1, "Coi", "huyt_len"), (7, 3, -.65, "vo"), (7, 3, -.6, "boom"), (7, 3, ("cuoi", .25), "vut"), (7, 3, ("cuoi", .45), "tat"), (7, 3, ("cuoi", .55), "g_het_cuu"),
         (8, 0, "giỏ", "kaching"), (8, 0, "đúng", "ding"), (8, 1, "trần", "bonk"), (8, 1, ("cuoi", .15), "boom", .9), (8, 1, ("cuoi", .3), "g_cuoi", .8)]
exec(open(os.path.join(GOI, "scripts", "engine.py"), encoding="utf-8").read())
INK5 = C["ink"]; SP = "sp_01.png"
# mép món hàng đo trên ảnh gốc 630x630
THE_DG = [(229, 250), (232, 243), (241, 237), (313, 239), (328, 241), (332, 244), (335, 253), (341, 263), (350, 273), (360, 279), (372, 281), (386, 280), (398, 274), (406, 265), (410, 254), (411, 246), (417, 245), (427, 248), (432, 256), (435, 300), (440, 420), (447, 520), (451, 566), (449, 572), (443, 575), (360, 574), (270, 572), (251, 569), (244, 562), (241, 500), (233, 330)]
MAY_DG = [(54, 260), (55, 222), (62, 203), (75, 189), (92, 185), (118, 189), (226, 214), (227, 330), (231, 440), (235, 552), (150, 549), (90, 541), (56, 533)]
THE = lambda cao: anh_sp(SP, cao, THE_DG, 5)
MAYT = lambda cao: anh_sp(SP, cao, MAY_DG, 7)
VONG = [("tron", 297, 420, 41, 27), ("tron", 302, 513, 41, 27), ("tron", 386, 469, 41, 27)]
def ao(n=3): return [anh_sp(SP, 120, VONG[k], 0) if k < n else None for k in range(3)]
def cam_the(im, h, cao, rot=0.0, k=1.0):      # tấm hàng thật nằm trong tay
    dan_sp(im, THE(cao), h[0], h[1] - cao * .36, rot, k)
def chum(im, x, y, s, t, mat="le_luoi", rot=0.0):   # chùm chìa khóa quậy phá
    n = int(330 * s); L = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(L); o = n / 2; lw = max(3, int(6 * s))
    for a, m in ((-46, (240, 190, 70)), (-8, (190, 200, 212)), (34, (232, 150, 80))):
        q = Image.new("RGBA", (n, n), (0, 0, 0, 0)); e_ = ImageDraw.Draw(q); e_.rounded_rectangle((o - 13 * s, o + 40 * s, o + 13 * s, o + 146 * s), int(6 * s), fill=m, outline=INK5, width=lw)
        for z in (92, 114): e_.rectangle((o + 11 * s, o + z * s, o + 28 * s, o + (z + 12) * s), fill=m, outline=INK5, width=lw)
        e_.ellipse((o - 30 * s, o + 14 * s, o + 30 * s, o + 70 * s), fill=m, outline=INK5, width=lw); L.alpha_composite(q.rotate(a + 7 * math.sin(t * 9 + a), center=(o, o - 10 * s), resample=Image.BICUBIC))
    dan_sp(im, L, x, y, rot); mini(im, x, y - 22 * s, 46 * s, t, mat, (226, 72, 61), "tron", .9 if mat == "le_luoi" else .3, rot)
def goc_mit(im, x, y, h, t, mat="mo", **k): return may(im, x, y, h, t, mat, **k)

def S0(t, ss):    # hook: camera ở trần, hoảng hốt lấy tay che
    im = Image.new("RGBA", (W, H)); nen(im, "hem", t + 1.0); het = ss[0] + SENT[0][0][1]; k = kf(t, (0, 1.12), (.25, 1.0))
    M(im, 500, 1300, 360, t, "smug" if t < ss[1] - .2 else ("laugh" if t > ss[1] + 1 else "smug"), arms=(128, 128), face=0, turn=-1, look=(-1, -2))
    may(im, 455, 735, 600 * k, t, "so" if t < ss[1] else "xiu", rot=7 + 2.5 * math.sin(t * 22) * (1 if t < het + .3 else .3), look=(-2, 1), che=True, mieng="so" if t < ss[1] else "meo", mau=("#FFD9C9", "#F0AE98"))
    d = ImageDraw.Draw(im); mo_hoi(d, 540, 520, t, 1.5)
    h, q = nhay(t, .1, .35, .3); hb = B(im, 130, 1290, 330, t, "shock" if t < ss[1] else "angry", arms=(20, 128), face=0, turn=1, look=(2, -2), hop=h, sq=q); cam_the(im, (hb[1][0] - 25, hb[1][1]), 270, -8 + 4 * math.sin(t * 10))
    if t < ss[1] - .1: chu_hook(im, [("IPHONE MẤY CHỤC TRIỆU", C["white"]), ("CAMERA Ở TRẦN!", C["yellow"])], t, 285, 0, 104)
    else: label(im, "NÓNG THÌ CỞI ÁO?!", 440, 1225, C["red"], t, 60, -4, delay=ss[1] + .5); bong_noi(im, "Mắc cỡ quá!", 560, 450, t, ss[1] + .25, 34, (-.8, 1))
    return may_quay(im, 1 + .02 * t, 400, 700)

def S1(t, ss):    # sạp Bông treo hàng thật; má giao máy
    im = Image.new("RGBA", (W, H)); nen(im, "hem", t + 3); chia = ss[1] - .1; tc = ss[2] - .1; sap(im, 178, 1160, 300, t, THE(128))
    hb = B(im, 170, 1130, 285, t, "happy" if t < chia else ("brave" if t < tc else "worry"), arms=(20, 30 if t < chia else 96), face=0, turn=1, look=(2, 0)); sap_quay(im, 178, 1160, 300, THE(78))
    v = kf(t, (tc, 0), (tc + .25, 1)); x = 535 + 25 * v; hm = M(im, x, 1185, 310, t, "happy" if t < chia else ("normal" if t < tc else "smug"), arms=(60, 40) if t < tc else (30, 40), face=0, turn=-1 if t < tc else 2, look=(-2, 0) if t < tc else (2, -1), rot=8 * v)
    may(im, x + 62, 1075, 225, t, "mo" if t < tc else "xiu", rot=12 + 3 * math.sin(t * 3), look=(-2, 1))
    if t > chia: u = ease_out_back((t - chia) / .35); lui = kf(t, (tc, 0), (tc + .2, 1)); X = 200 + 180 * u - 70 * lui; tay_gau(im, 235, 1010, X, 905, 46, "B"); dan_sp(im, THE(300), X + 10, 830, 6 + 4 * math.sin(t * 7), .5 + .5 * u)
    if t < chia:
        def ma(L): L.paste((255, 214, 160), (0, 0, 400, 400)); A(L, 200, 420, 290, t, "happy", arms=(20, 110), face=0)
        T_ = Image.new("RGBA", (400, 400)); ma(T_); tam_anh(im, T_, 540, 520, 200, 5, ease_out_back((t - luc(0, "má")) / .35), "MÁ GIAO MÁY"); label(im, "LÁT MÁ RA!", 200, 350, C["red"], t, 56, -4, delay=luc(0, "Lát"))
    elif t < tc: label(im, "MẶC ĐỒ CHO CAMERA", 370, 425, C["green"], t, 56, -3, delay=chia + .25)
    else: label(im, "KHỎI! LÌ LẮM!", 420, 410, C["yellow"], t, 64, -5, delay=tc + .15)
    return may_quay(im, kf(t, (0, 1.0), (chia, 1.0), (chia + .3, 1.13), (tc, 1.13), (tc + .2, 1.0)), 380, 900)

def tui_quan(im, t):   # bên trong túi quần jean
    if "tui" not in _nv:
        o = _r(0, 0, W, H, "url(#a)", 0, 0) + "".join(_p(f"M{x} 0 V{H}", s="#3A628F", v=3, them='opacity=".5"') for x in range(0, W, 16)) + _p("M0 0 H720 V250 Q360 400 0 250 Z", "#BFE3F2", 0) + _p("M-10 236 Q360 392 730 236 V300 Q360 456 -10 300 Z", "#2F5580", 7) + _p("M0 268 Q360 424 720 268", s="#F4B64C", v=6, them='stroke-dasharray="20 15"')
        o += _p("M40 330 V1090 Q360 1240 680 1090 V330", s="#F4B64C", v=6, them='stroke-dasharray="20 15"') + _p("M470 700 h140 v120 h-140 Z", "#7CA6CF", 5) + _p("M480 710 h120 v100 h-120 Z", s="#F4B64C", v=4, them='stroke-dasharray="12 9"') + _c(86, 372, 20, "#E2A04A", 5) + _c(634, 372, 20, "#E2A04A", 5); _nv["tui"] = _svg(o, defs=_lg("a", "#6E9DCB", "#4A7AAE", "#345C8A"))
    im.paste(_nv["tui"], (0, 0))
def S2(t, ss):    # trong túi quần: chìa khóa xông tới, tấm hàng thật chặn lại
    im = Image.new("RGBA", (W, H)); tui_quan(im, t); chan = ss[1] - .42; sau = t > chan
    d = ImageDraw.Draw(im); [d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(236, 214, 160), outline=INK5, width=3) for x, y in ((120, 1080), (250, 1120), (430, 1135), (590, 1090))]
    may(im, 200, 800 + 6 * math.sin(t * 3), 600, t, "so" if t > 1 else "mo", rot=-8 + (3 * math.sin(t * 26) if t > 1.2 else 0), look=(2, 0), mieng="so" if t > 1 else "cuoi")
    lao = kf(t, (.4, 0), (1.3, .35), (chan - .35, .5), (chan, 1)); x = 800 - 330 * lao
    if sau: u = t - chan; x = 470 + 130 * ease(u / .4); chum(im, x, 830 - 150 * math.sin(min(1, u / .5) * math.pi), 1.15, t, "so" if u < 1.5 else "le_luoi", 40 * math.sin(u * 14) * math.exp(-u * 2))
    else: chum(im, x, 830 + 20 * math.sin(t * 8), 1.15, t, "le_luoi", -14 + 8 * math.sin(t * 8))
    if t > chan - .3:
        u = ease_out_back((t - chan + .3) / .28); Y = 300 + 480 * u; tay_gau(im, 420, -20, 400, Y - 190, 74, "B"); dan_sp(im, THE(400), 392, Y, 5 + 6 * math.sin(max(0, t - chan) * 30) * math.exp(-max(0, t - chan) * 4))
        d = ImageDraw.Draw(im); cham_than(d, 530, 560, t, chan, .8, "KENG!")
    if not sau: label(im, "TÚI QUẦN: CHUỒNG CỌP", 360, 400, C["orange"], t, 54, -3, delay=.5); bong_noi(im, "Lại đây cưng!", 560, 600, t, ss[0] + 1.4, 36, (.2, 1)) if t > ss[0] + 1.4 else None
    else: label(im, "AN TOÀN CHO CHÌA KHÓA!", 360, 1160, C["red"], t, 50, -3, delay=ss[1] + .4)
    return may_quay(im, kf(t, (0, 1.25), (.4, 1.0)), 360, 700, rung(t, chan, .4, 18))

def S3(t, ss):    # chợ: dán băng keo rồi chụp ra tô chè
    im = Image.new("RGBA", (W, H)); nen(im, "cho", t); chup = ss[1] - .35; che = ss[2] - .15
    if t < chup:
        hb = B(im, 165, 1180, 300, t, "smug" if t < 1.6 else "happy", arms=(20, 112), face=0, turn=1, look=(2, -1)); cam_the(im, hb[1], 240, 6 * math.sin(t * 5)); hm = M(im, 545, 1190, 320, t, "brave", arms=(118, 60), face=0, turn=-1, look=(-2, -1))
        n = 1.0 if t > luc(0, "dán") + .15 else 0; may(im, 440, 700, 480, t, "so" if n else "mo", rot=-6 + (3 * math.sin(t * 28) if n and t < luc(0, "dán") + .7 else 0), bang=bool(n), look=(1, 1), mieng="meo" if n else "cuoi")
        if not n: d = ImageDraw.Draw(im); a = kf(t, (.1, 0), (luc(0, "dán"), 1)); X = 700 - 240 * a; d.rounded_rectangle((X - 10, 545, X + 190, 590), 4, fill=(236, 224, 184), outline=INK5, width=4); d.ellipse((X + 150, 505, X + 250, 605), outline=(214, 180, 110), width=26); d.ellipse((X + 148, 503, X + 252, 607), outline=INK5, width=5)
        label(im, "BĂNG KEO: 5.000Đ", 330, 385, C["yellow"], t, 58, -4, delay=luc(0, "keo")); return may_quay(im, 1 + .03 * t, 420, 700)
    if "che" not in _nv:   # ảnh thật Mít chụp: Bông cầm hàng, nhòe như tô chè
        q = Image.new("RGBA", (W, H)); nen(q, "cho", 1.0); h_ = B(q, 330, 1160, 420, 1.0, "happy", arms=(20, 112), face=0); cam_the(q, h_[1], 330, 6); q = q.crop((0, 520, 720, 1240)); _nv["net"] = q; b = q.resize((60, 60), Image.BOX).resize((720, 720), Image.BICUBIC).filter(ImageFilter.GaussianBlur(9)); _nv["che"] = Image.blend(b, Image.new("RGBA", b.size, (240, 226, 190, 255)), .28)
    sau = t > che; hb = B(im, 150, 1225, 285, t, "shock" if not sau else "laugh", arms=(20, 100), face=0, turn=1, look=(1, -2), rot=5 * math.sin(t * 15) if sau else 0); cam_the(im, hb[1], 200, 5 * math.sin(t * 6)); M(im, 575, 1225, 290, t, "panic" if not sau else "cry", arms=(120, 120) if not sau else (20, 20), face=0, turn=-1, look=(-1, -2))
    tam_anh(im, _nv["che"], 365, 640, 440, -4 + 1.5 * math.sin(t * 3), ease_out_back((t - chup - .1) / .35), "ĐẸP... GÌ KỲ VẬY?")
    label(im, "TÔ CHÈ ĐẬU!", 380, 380, C["red"], t, 66, -5, delay=luc(1, "tô")); label(im, "NHÁT MA: 10 ĐIỂM", 400, 880, C["yellow"], t, 52, 4, delay=luc(2, "nhát")) if sau else None
    return im

def S4(t, ss):    # cà phê cóc: má tới, tuột tay, Bông chụp được sát đất
    im = Image.new("RGBA", (W, H)); nen(im, "caphe", t); tuot = luc(1, "Tuột"); bat = ss[2] + .55; d = ImageDraw.Draw(im)
    if t < ss[1] - .1:
        x, r, st = di(t, 800, 590, 0, .8, 6); A(im, x, 1040, 260, t, "happy", arms=(40, 125 + 10 * math.sin(t * 12)), face=0, rot=r, step=st, turn=-1, look=(-2, 0)); label(im, "MÁ TỚI!!!", 400, 380, C["red"], t, 78, -5, delay=.45)
    d = ImageDraw.Draw(im); K = INK5; d.line((60, 1010, 40, 1130), fill=K, width=14); d.line((250, 1010, 270, 1130), fill=K, width=14); d.rounded_rectangle((10, 985, 300, 1018), 10, fill=(62, 119, 182), outline=K, width=5); cup(d, 80, 975, t, True, .8)
    if t < bat - .35: dan_sp(im, THE(190), 205, 895, 5 * math.sin(t * 2.5))
    kn = kf(t, (tuot, 0), (bat, 1)); hm = M(im, 290, 1215, 320, t, "normal" if t < .5 else ("panic" if t < bat + .2 else "love"), arms=(30, 110) if t < tuot else (138, 138) if t < bat + .1 else (60, 60), face=0, turn=1, look=(2, -1) if t < tuot else (2, 1), rot=4 * math.sin(t * 24) if .5 < t < bat else 0)
    if t < tuot: may(im, hm[1][0] + 10, hm[1][1] - 70 + 4 * math.sin(t * 30), 210, t, "so", rot=10 + 8 * math.sin(t * 21) * (t > ss[1]), bang=True, look=(0, 1), mieng="so")
    else:
        u = min(1, (t - tuot) / (bat - tuot)); X, Y = 440 + 80 * u, 960 - 560 * math.sin(math.pi * min(1, u * 1.0)) + 170 * u; xb = 700 - 190 * ease((t - ss[2] + .1) / .5)
        hb = B(im, xb if t > ss[2] - .1 else 900, 1240, 300, t, "brave" if t < bat else "smug", arms=(96, 118), face=0, turn=-1, look=(-2, 0), rot=-12 * (t < bat), acc=("kinh",) if t > bat else ())
        may(im, X if t < bat else hb[0][0] - 20, Y if t < bat else hb[0][1] - 50, 230, t, "so" if t < bat else "cuoi", rot=720 * u * .5 if t < bat else -10, bang=True, mieng="so" if t < bat else "cuoi")
        cam_the(im, hb[1], 240, 6 * math.sin(t * 6)); d = ImageDraw.Draw(im)
        if t < bat: [d.line((X - 60 + q * 40, Y + 150, X - 60 + q * 40, Y + 230), fill=(255, 255, 255), width=6) for q in range(4)] if u > .55 else None
        label(im, "MÁ ƠI CỨU CON!", 350, 380, C["yellow"], t, 62, -5, delay=tuot + .1) if t < ss[2] else label(im, "CHỤP DÍNH!", 340, 390, C["green"], t, 72, -4, delay=bat + .05)
        if t > bat: tia = max(0, 1 - (t - bat) / .5); tia_nhan(im, tia, hb[0][0], hb[0][1], r=300, t=t) if tia else None
    return may_quay(im, kf(t, (0, 1.0), (ss[1] - .05, 1.0), (ss[1] + .1, 1.16), (tuot + .1, 1.0), (bat - .1, 1.0), (bat, 1.14), (bat + .5, 1.0)), 420, 900, rung(t, bat, .3, 12))

def S5(t, ss):    # hội chợ lô tô: lộ hàng thật
    im = Image.new("RGBA", (W, H)); nen(im, "loto", t, .04); tro = ss[1] - .1; da = luc(2, "đường")
    k = ease_out_back((t - .1) / .5); y = 660 + 8 * math.sin(t * 2.4); tia_nhan(im, max(0, 1 - t / .7), 360, 650, r=330, t=t); d = ImageDraw.Draw(im)
    if t < tro:
        dan_sp(im, THE(470), 360, y - 20, 5 * math.sin(t * 1.8), k); d = ImageDraw.Draw(im); [sparkle(d, 360 + a, y + b, 30 * abs(math.sin(t * 4 + a)), C["yellow"]) for a, b in ((-210, -180), (215, -120), (-215, 140), (205, 190))]
        lx = luc(0, "áo")
        if t > lx - .3: [dan_sp(im, anh_sp(SP, 150, v, 5), 130 + (q == 2) * 460, (560, 740, 650)[q] + 6 * math.sin(t * 5 + q), 0, ease_out_back((t - lx + .3 - q * .12) / .3)) for q, v in enumerate(VONG)]
        label(im, "2 TẦNG · AR + AF", 360, 330, C["green"], t, 62, -3, delay=luc(0, "hai"))
    else:
        dan_sp(im, THE(400), 300, 640, -4 + 2 * math.sin(t * 3)); u = t - tro
        if t < da + .1:   # Mít treo bảng cho thuê
            q = Image.new("RGBA", (330, 170), (0, 0, 0, 0)); e_ = ImageDraw.Draw(q); e_.rounded_rectangle((4, 4, 326, 166), 14, fill=(255, 236, 170), outline=INK5, width=6); e_.text((165, 56), "PHÒNG TRỌ", font=font(48), fill=C["red"], anchor="mm"); e_.text((165, 118), "2 tầng, bao điện", font=font(30, FONT2), fill=INK5, anchor="mm"); dan_sp(im, q, 470, 520, 7 + 3 * math.sin(t * 6), ease_out_back((t - luc(1, "thuê") + .1) / .35))
        else: d = ImageDraw.Draw(im); label(im, "RA ĐƯỜNG Ở!", 400, 400, C["red"], t, 70, -5, delay=da + .05)
    hb = B(im, 165, 1215, 310, t, "happy" if t < tro else ("normal" if t < ss[2] - .1 else "angry"), arms=(20, 118 if t < ss[2] else kf(t, (da - .2, 30), (da, 130), (da + .3, 60))), face=0, turn=1, look=(2, 0) if t > tro else (0, 0), rot=kf(t, (da - .15, -8), (da + .05, 14), (da + .4, 0)) if t > ss[2] else 0)
    if t < tro: d = ImageDraw.Draw(im); hx, hy = hb[1]; d.polygon([(hx - 20, hy - 14), (hx - 20, hy + 14), (hx + 60, hy + 40), (hx + 60, hy - 40)], fill=C["red"], outline=INK5, width=5); [d.arc((hx + 50 + q * 22, hy - 30 - q * 8, hx + 90 + q * 22, hy + 30 + q * 8), 300, 60, fill=(255, 255, 255), width=6) for q in range(int(t * 8) % 3 + 1)]
    v = max(0, t - da); M(im, 555 + 900 * v ** 1.2, 1215 - 620 * v, 300, t, "love" if t < tro else ("smug" if t < ss[2] else "shock") if not v else "dizzy", arms=(60, 60) if t < tro else (110, 30) if not v else (140, 140), face=0, turn=-1, look=(-1, -2), rot=720 * v)
    small_caption(im, "Ảnh thật, thông tin theo mô tả của shop", 360, 1246, t, .5)
    return may_quay(im, kf(t, (0, 1.3), (.45, 1.0)), 360, 700, rung(t, da, .4, 14))

def S6(t, ss):    # gắn từng vòng thật lên từng mắt
    im = Image.new("RGBA", (W, H)); nen(im, "caphe", t, .3); an = luc(0, "ấn"); g = [an + .1, an + .55, an + 1.0]; n = sum(t > q + .22 for q in g); trầy = luc(1, "chống"); cuoi = ss[2] - .1
    d = ImageDraw.Draw(im); d.rounded_rectangle((-20, 1010, 740, 1300), 20, fill=(196, 134, 82), outline=INK5, width=6); [d.line((0, y, 720, y), fill=(168, 110, 64), width=4) for y in (1070, 1140, 1220)]
    diem = may(im, 470, 760, 690, t, "cuoi" if n == 3 or t < .3 else "nham" if t < an else "mo", rot=6, look=(-2, 0), mieng="cuoi" if t < cuoi else "meo", ao=ao(n))
    con = [q for q in range(3)]; dan_sp(im, THE(430), 135, 720, -7 + 1.5 * math.sin(t * 2))
    for q, t0 in enumerate(g):    # vòng bay từ tấm hàng sang điện thoại
        if t0 - .15 < t < t0 + .22: u = ease((t - t0 + .15) / .37); a, b = diem(*MAT_CAM[q]); x0, y0 = ((95, 690), (110, 830), (185, 760))[q]; dan_sp(im, anh_sp(SP, 120, VONG[q], 0), x0 + (a - x0) * u, y0 + (b - y0) * u - 150 * math.sin(math.pi * u), 200 * (1 - u), 1 + .5 * math.sin(math.pi * u))
        once(f"g{q}", "click", t, t0 + .2, 1.3); once(f"p{q}", "pop", t, t0 + .22)
        if t0 + .2 < t < t0 + .55: d = ImageDraw.Draw(im); a, b = diem(*MAT_CAM[q]); r = 60 + 160 * (t - t0 - .2); d.ellipse((a - r, b - r, a + r, b + r), outline=(255, 255, 255), width=7)
    if t < an: x = 420 + 90 * math.sin(t * 9); y = 560 + 60 * math.sin(t * 5); d = ImageDraw.Draw(im); d.rounded_rectangle((x - 70, y - 50, x + 70, y + 60), 18, fill=(255, 128, 150), outline=INK5, width=5); [d.ellipse((x - 44 + 34 * q - 8, y - 6, x - 28 + 34 * q, y + 10), fill=(255, 220, 228)) for q in range(3)]; tay_gau(im, 200, 1330, x - 30, y + 60, 56, "B")
    if n == 3: d = ImageDraw.Draw(im); [sparkle(d, *diem(a, b), 34 * abs(math.sin(t * 4 + a)), (255, 255, 255)) for a, b in ((20, 20), (150, 40), (30, 150))]
    if trầy - .5 < t < cuoi:      # chìa khóa quay lại, dội ra
        u = t - trầy; x, y = (760 - 560 * (u + .5) * .55, 470) if u < 0 else (605 + 260 * u, 470 - 420 * u + 700 * u * u); chum(im, x, y, .8, t, "le_luoi" if u < 0 else "so", -20 if u < 0 else 300 * u); d = ImageDraw.Draw(im); cham_than(d, 215, 440, t, trầy, .8, "UI DA!") if u > 0 else None
    B(im, 120, 1290, 260, t, "happy" if t < ss[1] else ("normal" if t < cuoi else "smug"), arms=(20, 40 if t < cuoi else 100), face=0, turn=1, look=(2, -1)); M(im, 610, 1295, 260, t, "love" if t < cuoi else "cry", arms=(40, 40) if t < ss[1] else (110, 30), face=0, turn=-1, look=(-1, -2))
    if t < an: label(im, "1. LAU SẠCH BỤI", 300, 330, C["blue"], t, 56, -3, delay=.25)
    elif t < ss[1] - .1: label(im, "2. ẤN KHÍT TỪNG VÒNG", 350, 330, C["green"], t, 52, -3, delay=an)
    elif t < cuoi: label(im, "SAPPHIRE · CHỐNG TRẦY", 360, 330, C["green"], t, 50, -3, delay=luc(1, "phủ")); small_caption(im, "Theo mô tả của shop. Ảnh sản phẩm thật từ shop", 360, 1030, t, luc(1, "phủ"))
    else: label(im, "PHỦ LÌ 100%", 380, 330, C["yellow"], t, 66, -4, delay=luc(2, "độ"))
    return may_quay(im, kf(t, (0, 1.12), (.4, 1.0), (an, 1.0), (an + 1.3, 1.12), (ss[1], 1.0)), 430, 600)

def S7(t, ss):    # sân nhà mái ngói: má đẹp, Mít thử độ bất tử
    im = Image.new("RGBA", (W, H)); nen(im, "nha", t); ch = ss[0] - .7; kh = ss[1] - .1; nem = luc(1, "Coi") + .1; vo_ = ss[3] - .62; ket = SENT[7][3][0] + SENT[7][3][1]; cg = t > ss[2] - .1
    if "ma" not in _nv: q = Image.new("RGBA", (W, H)); nen(q, "nha", 1.0, 0); A(q, 360, 1130, 400, 1.0, "love", arms=(20, 124), face=0); non_la(q, 360, 720, 1.35, 0); _nv["ma"] = q.crop((60, 560, 660, 1160))
    x_nem = t > nem
    if t < vo_:
        am = "happy" if t < ss[0] else ("love" if t < nem else "shock"); ha = A(im, 165, 1150, 310, t, am, arms=(20, 124) if t < ch + .3 else (110, 110), face=0, turn=1 if t > ch else 0, look=(2, 0) if t > ch else (0, 0)); non_la(im, 165, 815, 1.0, -4)
        hm = M(im, 555, 1170, 320, t, "brave" if t < ch else ("laugh" if t < kh else "smug"), arms=(112, 30) if not x_nem else (60, 140), face=0, turn=-1, look=(-2, -1) if not x_nem else (-1, -2))
        if not x_nem: may(im, hm[0][0] - 5, hm[0][1] - 95, 270, t, "cuoi" if t > ch else "mo", rot=-6, ao=ao(), mieng="cuoi")
        else: u = min(1, (t - nem) / (vo_ - nem)); may(im, 480 - 90 * u, 850 - 760 * math.sin(math.pi * min(1, u * .96)) * .62 + 250 * u, 270, t, "mo" if u < .55 else "so", rot=900 * u, ao=ao(), mieng="so")
        if t > ch: loe(im, t, ch, .25)
        if ch + .15 < t < nem: tam_anh(im, _nv["ma"], 345, 600, 330, 4, ease_out_back((t - ch - .15) / .35), "HẾT BĂNG KEO, NÉT LIỀN!")
        if t > ss[2] - .3: hb = B(im, 330, 1290, 270, t, "panic", arms=(120, 120), face=0, look=(1, -2)); cam_the(im, hb[0], 180, 8 * math.sin(t * 14))
        if t < kh: label(im, "HẾT MỜ RỒI!", 400, 370, C["green"], t, 64, -4, delay=ss[0] + .2)
        elif t < ss[2] - .1: label(im, "BẤT TỬ!!!", 380, 370, C["yellow"], t, 76, -5, delay=luc(1, "bất"))
        else: label(im, "CHỈ BẢO VỆ CAMERA THÔI!", 360, 370, C["red"], t, 48, -3, delay=ss[2] + .15)
        return may_quay(im, kf(t, (0, 1.0), (ch, 1.0), (ch + .2, 1.08), (nem, 1.0)), 360, 850)
    u = t - vo_; bay = ket + .2; tr = bay + .25   # cận cảnh: màn hình nứt, camera vẫn nguyên
    may_truoc(im, 235, 700, 540, min(1, u / .12), -7); may(im, 520, 690, 420, t, "cuoi", rot=8, ao=ao(), mieng="xiu"); d = ImageDraw.Draw(im); cham_than(d, 250, 470, t, vo_, 1.2, "RẮC!")
    label(im, "MÀN HÌNH: ĐI BỤI", 225, 860, C["red"], t, 38, -4, delay=vo_ + .4); label(im, "CAMERA: OK", 545, 800, C["green"], t, 42, 4, delay=vo_ + .55)
    ha = A(im, 140, 1290, 300, t, "angry", arms=(20, kf(t, (ss[3], 60), (ss[3] + .3, 140), (bay, 146), (bay + .12, 50))), face=0, turn=1, look=(2, 0), rot=kf(t, (bay - .2, -8), (bay + .08, 14), (bay + .4, 0))); non_la(im, 140, 965, .95, -6); hb = B(im, 372, 1300, 235, t, "worry" if t < tr else "laugh", arms=(20, 100), face=0, turn=1); cam_the(im, hb[1], 130, 5)
    M(im, 600, 1290, 280, t, "panic" if t < tr else "dizzy", arms=(110, 110), face=0, turn=-1, look=(-2, 0), rot=0 if t < tr else 14 * math.exp(-(t - tr) * 3))
    if t < bay: dep(im, ha[1][0], ha[1][1] - 60, .8, 12 * math.sin(t * 18)) if t > ss[3] else None
    else: p = min(1, (t - bay) / .25); dep(im, ha[1][0] + (600 - ha[1][0]) * p, ha[1][1] - 60 + (1100 - ha[1][1] + 40) * p - 80 * math.sin(math.pi * p), .85, 600 * p + 10); d = ImageDraw.Draw(im); (cham_than(d, 560, 960, t, tr, 1, "BÉP!"), sao_quay(d, 600, 1010, t, 1.1)) if t > tr else None
    return may_quay(im, kf(u, (0, 1.2), (.3, 1.0)), 300, 760, rung(t, vo_, .45, 24))

def S8(t, ss):    # sạp Bông: chốt đơn
    im = Image.new("RGBA", (W, H)); nen(im, "hem", t + 8); g = ss[1] - .1; sap(im, 190, 1175, 330, t, THE(128)); d = ImageDraw.Draw(im)
    hb = B(im, 185, 1140, 290, t, "happy" if t < g else "laugh", arms=(20, 100 + 8 * math.sin(t * 7)), face=0, turn=1); sap_quay(im, 190, 1175, 330, THE(80))
    kv = ease_out_back((t - .05) / .4); dan_sp(im, THE(370), 470, 640 + 8 * math.sin(t * 2.6), 5 + 3 * math.sin(t * 2), kv); hm = M(im, 560, 1215, 300, t, "normal" if t < g else "brave", arms=(30, 45), face=0, turn=-1, look=(-2, -1) if t < g else (0, 0), rot=3 * math.sin(t * 6))
    dep(im, 560, 880, .62, 78 + 3 * math.sin(t * 6)); may(im, 630, 1110, 205, t, "cuoi", rot=12, ao=ao(), mieng="cuoi"); d = ImageDraw.Draw(im)
    if t < g: cart(d, 640, 500, .7, t); label(im, "CHỌN ĐÚNG ĐỜI MÁY", 350, 385, C["red"], t, 52, -3, delay=luc(0, "đúng")); arrow_down(d, 90, 1225, t)
    else: label(im, "GỬI ĐỨA CÒN Ở TRẦN!", 360, 385, C["yellow"], t, 54, -4, delay=g + .5); arrow_down(d, 90, 1225, t)
    small_caption(im, "Ảnh và thông tin theo mô tả của shop", 360, 1246, t, .5)
    return im
SC = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
if __name__ == "__main__": run()
