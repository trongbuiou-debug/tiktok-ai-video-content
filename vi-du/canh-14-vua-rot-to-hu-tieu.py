"""Cờ vua nam châm mini, bản 1 phút: "Tin nóng: vua rớt vô tô hủ tiếu". Kiểu hook: phóng viên hiện trường.
Cú lật: vua nam châm dính vô muỗng inox rồi đi tắm hủ tiếu lần hai."""
import os
GOI = os.environ["GOI_SKILL"]; VD = os.environ["THU_MUC_VIDEO"]
TEN_PHU = "Đức vua"
NGHI = {(0, 1): .4, (0, "cuoi"): .1, (1, 1): .1, (1, 2): .1, (1, "cuoi"): .15, (2, 1): .15, (2, "cuoi"): .35, (3, "cuoi"): .15, (4, 1): .15, (4, "cuoi"): .2, (5, 1): .1, (6, 1): .2, (6, 2): .3, (7, 2): .15, (7, "cuoi"): .7}
CHUYEN = {1: ("lao", {"x": 330, "y": 860}), 2: "lia", 3: "lia", 4: "cat", 5: "cat", 6: "lia", 7: ("tron", {"x": 360, "y": 800})}
NHAC = {0: "bua", 2: "cang", 3: "hung", 4: "vui", 5: "vui", 6: "bua"}
AN_PHU_DE = {(0, 0)}
MEME = [(0, 0, "hủ", "dap", .4, 330, 860), (0, 1, ("cuoi", -.1), "dap", .3, 540, 900), (2, 1, "Ủa?", "xam", .5, 360, 760), (3, 1, "Ủa,", "dap", .35, 360, 760), (4, 2, "lén", "dap", .35, 440, 860), (6, 1, "dính", "dap", .35, 400, 760), (6, 2, "Vua", "chop", .2), (7, 2, 0, "dap", .35, 330, 900)]
TIENG = [(0, 0, 0, "bao_dong", .7), (0, 0, "rớt", "huyt_xuong", .8), (0, 0, "hủ", "nuoc"), (0, 0, ("cuoi", 0), "boom"), (0, 1, "cục", "rop"), (0, 1, "nhai", "rop"), (0, 1, ("cuoi", .03), "keng"),
         (1, 0, 0, "pop"), (1, 0, "lắc", "boing"), (1, 0, "bay", "huyt_len"), (1, 1, 0, "nghi", .6), (1, 2, "dưới", "phich"), (1, 2, ("cuoi", 0), "bum"),
         (2, 0, 0, "dung_dia", .7), (2, 0, "xe", "ken", .5), (2, 1, "tướng!", "dam", .8), (2, 1, ("tướng!", .3), "no", .7), (2, 1, "Ủa?", "ngo"), (2, 1, ("cuoi", .05), "clink"),
         (3, 0, -.2, "thien_than"), (3, 0, "nam", "tada", .7), (3, 0, "hít", "click", 1.2), (3, 1, 0, "ken", .5), (3, 1, "Ủa,", "nghi", .8), (3, 1, ("cuoi", 0), "thang", .7),
         (4, 0, "Một,", "ding"), (4, 0, "mở", "whoosh", .7), (4, 1, "Hai,", "ding"), (4, 1, "từng", "click", 1.2), (4, 1, "Ba,", "ding"), (4, 1, "gập", "phich", .7), (4, 1, "túi!", "vut"), (4, 2, "lén", "hihi"), (4, 2, ("cuoi", 0), "buzz", .7),
         (5, 0, "mười", "lap_lanh"), (5, 0, "gập", "vut"), (5, 1, "kiến", "hihi"), (5, 1, ("cuoi", 0), "quac"), (5, 2, "đừng", "buzz", .7),
         (6, 0, "húp", "slurp"), (6, 1, 0, "dun_dun", .8), (6, 1, "dính", "clink"), (6, 2, -.22, "huyt_xuong", .7), (6, 2, "tắm", "nuoc"), (6, 2, ("cuoi", 0), "g_que"),
         (7, 0, "giỏ", "kaching"), (7, 1, "thua", "ngo", .7), (7, 1, "lắc!", "boing"), (7, 2, 0, "drip"), (7, 2, "khăn!", "vut"), (7, 2, ("cuoi", .1), "g_cuoi", .8)]
exec(open(os.path.join(GOI, "scripts", "engine.py"), encoding="utf-8").read())
INK5 = C["ink"]; SP = "sp_01.png"; MO_TA = "Ảnh thật, thông tin theo mô tả của shop"
# mép món hàng đo trên ảnh gốc 630x630
MO_DG = [(280, 281), (290, 280), (301, 284), (318, 288), (345, 294), (375, 302), (405, 311), (430, 316), (450, 318), (480, 325), (497, 335), (525, 338), (531, 337), (538, 342), (560, 347), (578, 353), (590, 359), (587, 385), (578, 440), (568, 500), (556, 545), (546, 566), (528, 563), (500, 552), (470, 545), (440, 536), (400, 523), (375, 516), (362, 516), (345, 511), (310, 502), (270, 490), (235, 482), (205, 477), (192, 470), (191, 455), (197, 447), (205, 428), (215, 405), (226, 378), (240, 352), (252, 325), (263, 300), (272, 286)]
GAP_DG = [(107, 536), (120, 533), (160, 528), (200, 524), (240, 519), (280, 514), (291, 512), (300, 516), (312, 535), (322, 551), (328, 559), (327, 585), (322, 594), (300, 597), (270, 602), (240, 606), (200, 612), (165, 617), (138, 621), (127, 618), (122, 606), (114, 588), (107, 575), (105, 555)]
TAY_DG = [(381, 82), (430, 86), (480, 90), (530, 95), (562, 98), (567, 104), (564, 130), (560, 160), (557, 188), (530, 186), (500, 190), (440, 189), (400, 185), (358, 181), (351, 174), (350, 158), (356, 140), (362, 118), (370, 94)]
BAN = lambda cao: anh_sp(SP, cao, MO_DG, 5)
GAP = lambda cao: anh_sp(SP, cao, GAP_DG, 5)
TAY = lambda cao: anh_sp(SP, cao, TAY_DG, 5)
@lru_cache(maxsize=60)
def _gap_mat(cao, mat, nh, lx):
    """Hộp cờ thật gập lại, thêm cặp mắt nhô lên phía trên, không che mặt hộp."""
    a = GAP(cao); r = cao * .2; L = Image.new("RGBA", (a.width, a.height + int(r * 1.5)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); w = max(3, int(cao * .03)); y0 = r * 1.25 + 3
    for q in (-1, 1):
        x = a.width * .5 + q * r * 1.08; z = r * (1.12 if mat == "so" else 1); d.ellipse((x - z, y0 - z, x + z, y0 + z), fill=(255, 255, 255), outline=INK5, width=w)
        if nh or mat == "cuoi": d.arc((x - r * .5, y0 - r * .4, x + r * .5, y0 + r * .6), 195, 345, fill=INK5, width=w + 1)
        else: p = r * (.28 if mat == "so" else .46); X = x + lx * r * .25; d.ellipse((X - p, y0 - p + r * .1, X + p, y0 + p + r * .1), fill=INK5)
        if mat == "gian": d.polygon([(x - z, y0 - z), (x + z, y0 - z), (x + z, y0 - (z * .1 if q < 0 else z * .7)), (x - z, y0 - (z * .7 if q < 0 else z * .1))], fill=(60, 60, 66), outline=INK5)
    L.alpha_composite(a, (0, L.height - a.height)); return L
def gap_mat(im, x, y, cao, t=0.0, mat="mo", lx=0, rot=0.0): dan_sp(im, _gap_mat(int(cao), mat, mat == "mo" and t % 3.1 < .12, lx), x, y, rot)

# ---------- đồ vật vẽ tay ----------
def quan(im, x, y, h, loai="vua", t=0.0, mat=None, rot=0.0, den=False, k=1.0, soi_=False, noi=0.0):
    """Quân cờ vẽ minh họa. mat: None (không mặt), thuong, so, gian, cuoi. soi_: đội cọng hủ tiếu."""
    nn = int(noi * 2.9); q = f"q{loai}{mat}{den}{soi_}{nn}"
    if q not in _nv:
        m, b = ("#3A3B42", "#22232A") if den else ("#FFF9EC", "#E9DDC2"); o = _r(34, 250, 132, 40, b, 14, 7) + _r(48, 224, 104, 34, m, 12, 7)
        if loai == "tot": o += _p("M66 226 Q92 170 80 138 H120 Q108 170 134 226 Z", m, 7) + _r(66, 124, 68, 22, b, 9, 6) + _c(100, 88, 42, m, 7)
        elif loai == "ma": o += _p("M58 226 Q62 170 96 150 Q70 156 56 142 Q44 126 66 108 Q86 72 114 62 L122 40 L136 66 Q160 110 146 226 Z", m, 7) + _c(98, 104, 6, _IN, 0)
        else:
            o += _p("M62 226 Q84 176 70 116 H130 Q116 176 138 226 Z", m, 7) + _r(56, 100, 88, 24, b, 9, 6)
            o += _p("M58 100 L50 52 L78 72 L100 40 L122 72 L150 52 L142 100 Z", "#FFD640" if not den else "#C99A2E", 7) + (_p("M100 42 V8 M86 22 H114", s=_IN, v=17) + _p("M100 42 V10 M88 22 H112", s="#FFD640", v=8) if loai == "vua" else _c(100, 30, 12, "#E2483D", 5))
        if mat:
            for s_ in (-1, 1):
                X = 100 + s_ * 18; o += {"thuong": _c(X, 146, 8, _IN, 0) + _c(X - 2, 143, 3, "#fff", 0), "cuoi": _p(f"M{X-9} 150 Q{X} 136 {X+9} 150", v=5), "so": _c(X, 146, 13, "#fff", 4) + _c(X, 146, 4, _IN, 0), "gian": _c(X, 148, 7, _IN, 0) + _p(f"M{X - s_*12} 142 L{X + s_*12} 131", v=6)}[mat]
            o += _c(76, 166, 9, "#FF9DAE", 0, 6) + _c(124, 166, 9, "#FF9DAE", 0, 6) + _p("M100 170 q-10 -9 -27 3 q14 9 27 0 q13 9 27 0 q-17 -12 -27 -3 Z", "#8A5532", 3.5) + (_c(100, 188, 8, "#B84A5A", 4, (4, 8, 13)[nn]) if noi > .1 else _p("M92 186 q8 5 16 0", v=5))
        if soi_: o += "".join(_p(d_, s=_IN, v=15) + _p(d_, s="#FFF6DA", v=8) for d_ in ("M40 74 Q60 34 100 58 Q140 84 158 60 Q172 96 160 150", "M54 60 Q36 90 46 140 Q50 160 40 176")) + _p("M120 50 q26 -30 44 -8 q-8 26 -44 8 Z", "#66B354", 4)
        _nv[q] = _svg(o, 200, 300)
    L = _nv[q]; dan_sp(im, L.resize((int(h * 200 / 300), int(h)), Image.BILINEAR), x, y, rot, k)
def to(im, x, y, w, truoc=True):       # tô hủ tiếu; gọi truoc=False trước khi vẽ thứ thò lên khỏi tô, True sau đó
    if "to0" not in _nv:
        sau = _c(250, 90, 236, "#FFFFFF", 8, 72) + _c(250, 94, 208, "#F0B765", 5, 56) + "".join(_p(f"M{a} {b} q26 -22 52 0 t52 0 t52 0", s="#FFF6DA", v=11) for a, b in ((90, 90), (230, 82), (120, 120), (250, 116), (180, 68)))
        sau += "".join(_p(f"M{a} {b} q34 -40 58 -6 q4 26 -26 24 q-20 -2 -32 -18 Z", "#FF9B6B", 4) for a, b in ((84, 100), (352, 106))) + "".join(_c(a, b, 8, "#66B354", 2, 5) for a, b in ((160, 104), (300, 70), (330, 128), (212, 134), (270, 100)))
        tr = _p("M14 90 Q20 250 150 292 H350 Q480 250 486 90 Q470 160 250 164 Q30 160 14 90 Z", "#FFFFFF", 8) + _p("M40 190 q35 -26 70 0 t70 0 t70 0 t70 0 t70 0 t66 0", s="#3E7FC4", v=9) + _r(160, 288, 180, 24, "#E6EDF2", 8, 7); _nv["to0"], _nv["to1"] = _svg(sau, 500, 320), _svg(tr, 500, 320)
    dan_sp(im, _nv["to1" if truoc else "to0"].resize((int(w), int(w * .64)), Image.BILINEAR), x, y)
def khoi(im, x, y, t, n=4):
    d = ImageDraw.Draw(im)
    for q in range(n): u = (t * .5 + q / n) % 1; X = x + (q - n / 2) * 62 + 16 * math.sin(t * 2.6 + q * 2); r = 9 + 15 * u; Y = y - 150 * u; d.arc((X - r, Y - r, X + r, Y + r), 60, 300, fill=(255, 255, 255), width=8)
def muong(im, x, y, s=1.0, rot=0.0):
    if "mu" not in _nv: _nv["mu"] = _svg(_r(42, 110, 20, 180, "#C7CED3", 9, 6) + _c(52, 66, 42, "#DDE4E8", 7, 58) + _c(52, 70, 26, "#B9C3CA", 3, 38), 104, 300)
    dan_sp(im, _nv["mu"].resize((int(104 * s), int(300 * s)), Image.BILINEAR), x, y, rot)
def mic(im, x, y, s=1.0, rot=0.0):
    if "mic" not in _nv: _nv["mic"] = _svg(_r(66, 130, 28, 130, "#33363D", 10, 6) + _r(38, 96, 84, 58, "#E2483D", 8, 6) + _chu(80, 137, 32, "TIN") + _c(80, 58, 42, "#8D939C", 7, 48) + "".join(_p(f"M{44} {y_} H116", s="#5A5D66", v=4) for y_ in (40, 58, 76)), 160, 266)
    dan_sp(im, _nv["mic"].resize((int(160 * s), int(266 * s)), Image.BILINEAR), x, y, rot)
def truc_tiep(im, t, chu="TRỰC TIẾP", x=140, y=480):
    d = ImageDraw.Draw(im); w = font(30).getbbox(chu)[2] / 2 + 34; d.rounded_rectangle((x - w, y - 24, x + w, y + 24), 9, fill=(200, 30, 44), outline=(255, 255, 255), width=4)
    if int(t * 3) % 2 or chu != "TRỰC TIẾP": d.ellipse((x - w + 14, y - 9, x - w + 32, y + 9), fill=(255, 255, 255))
    d.text((x + 13, y + 1), chu, font=font(30), fill=(255, 255, 255), anchor="mm")
def toe(im, x, y, t, t0, n=12, mau=(240, 183, 101)):   # nước lèo văng
    u = (t - t0) / .6
    if 0 < u < 1:
        d = ImageDraw.Draw(im)
        for q in range(n): a = -math.pi * (q + .5) / n; v = 250 + 80 * (q % 3); X = x + v * u * math.cos(a); Y = y + v * 1.2 * u * math.sin(a) + 420 * u * u; r = 15 * (1 - u * .6); d.ellipse((X - r, Y - r * 1.3, X + r, Y + r * 1.3), fill=mau, outline=INK5, width=4)
def ban_an(im, y=1080, mau=(62, 142, 134)):
    d = ImageDraw.Draw(im); d.rectangle((-40, y + 24, 880, 1560), fill=tuple(int(c * .8) for c in mau), outline=INK5, width=6); d.rounded_rectangle((-50, y, 890, y + 34), 10, fill=mau, outline=INK5, width=6)
def ban_co(im, x, y, w, rot=0.0):    # bàn cờ thường, bằng giấy, vẽ minh họa
    if "bc" not in _nv: _nv["bc"] = _svg(_p("M70 10 H430 L494 190 H6 Z", "#C98F5C", 7) + "".join(_p(f"M{90+a*40-(40+0)*b/4*.36*0 - b*8 + a*b*2} {24+b*36} h{40+b*2} l{(a-3.5)*2} 36 h-{42+b*2} Z", "#FFF3E0" if (a + b) % 2 else "#8A5532", 0) for b in range(4) for a in range(8)), 500, 200)
    dan_sp(im, _nv["bc"].resize((int(w), int(w * .4)), Image.BILINEAR), x, y, rot)

def S0(t, ss):    # hook: vua rớt vô tô hủ tiếu, đưa tin trực tiếp
    im = khung(); nen(im, "hutieu", t); s1 = ss[1] - .1; rot_ = luc(0, "hủ"); y = 862 + 7 * math.sin(t * 5)
    M(im, 585, 1160, 380, t, "shock" if t < s1 else "worry", arms=(40, 60) if t < s1 else (110, 40), face=0, turn=-1, look=(-2, 0), rot=0 if t < s1 else 4 * math.sin(t * 15), acc=() if t < s1 else ("phong",)); hb = B(im, 125, 1150, 360, t, "shock" if t < s1 else "normal", arms=(30, 116), face=0, turn=1, look=(2, 0), rot=3 * math.sin(t * 11)); ban_an(im)
    if t < s1:
        to(im, 350, 1000, 340, False); quan(im, 350, y, 320, "vua", t, "so", 8 * math.sin(t * 6), soi_=True, noi=.6 * abs(math.sin(t * 9))); to(im, 350, 1000, 340); khoi(im, 480, 860, t, 3); toe(im, 350, 910, t, rot_)
        chu_hook(im, [("TIN NÓNG: VUA RỚT", C["white"]), ("VÔ TÔ HỦ TIẾU!!!", C["yellow"])], t, 205, 0, 100); truc_tiep(im, t, y=440)
    else:
        to(im, 300, 1005, 320, False); to(im, 300, 1005, 320); khoi(im, 300, 900, t, 3); n = 9 * math.sin(t * 16); quan(im, 490, 955 + n * .5, 190, "vua", t, "gian", 62 + n, noi=0); tay_gau(im, 640, 1150, 462, 1015, 44, "M"); label(im, "NHAI NHẦM ĐỨC VUA!", 360, 400, C["orange"], t, 58, -3, delay=luc(1, "cục")); truc_tiep(im, t)
    mic(im, 235, 960, .55, 20); gap_mat(im, 560, 610, 125, t, "so", -1, 5); return may_quay(im, 1 + .008 * t, 360, 760, rung(t, rot_, .3, 16))

def S1(t, ss):    # phỏng vấn đức vua
    im = khung(); s1 = ss[1] - .06; s2 = ss[2] - .06; nen(im, "hutieu", t + 3); lac = luc(0, "lắc"); bay = luc(0, "bay")
    if t < s2:
        hb = B(im, 160, 1185, 410, t, "normal" if t < s1 else "shock", arms=(30, 112), face=0, turn=1, look=(2, -1)); ban_an(im); to(im, 480, 1000, 360, False); y = 815 - 90 * max(0, math.sin(math.pi * min(1, max(0, (t - bay) / .5)))); quan(im, 465 + (18 * math.sin(t * 30) if lac < t < lac + .5 else 0), y, 440, "vua", t, "gian" if t < lac else "so", 5 * math.sin(t * 4), soi_=True, noi=speaking("A", GT)); to(im, 480, 1000, 360); mic(im, 320, 940, .75, 30); toe(im, 465, 900, t, bay)
        gap_mat(im, 120, 610, 130, t, "mo", 1, -5); label(im, "NHÂN CHỨNG: ĐỨC VUA", 360, 396, C["blue"], t, 54, -3, delay=.15) if t < s1 else label(im, "TÌM QUÂN HẬU!!!", 360, 396, C["red"], t, 62, 3, delay=s1 + .1); truc_tiep(im, t, x=580, y=490); return im
    ban_an(im, 1130, (178, 120, 74)); quan(im, 420, 985, 300, "hau", t, "so", 78 + 3 * math.sin(t * 20)); dep(im, 330, 860 + 8 * math.sin(t * 7), 1.9, 74); quan(im, 120, 890, 330, "vua", t, "gian", -4 + 4 * math.sin(t * 12), soi_=True, noi=speaking("A", GT)); gap_mat(im, 610, 650, 130, t, "so", -1, 5); label(im, "DƯỚI DÉP BÁC TÀI!", 360, 396, C["orange"], t, 62, -4, delay=luc(2, "dưới")); return im

QUAN = [("vua", 0), ("tot", 0), ("ma", 1), ("hau", 1), ("tot", 1), ("tot", 0), ("ma", 0), ("tot", 1)]
def S2(t, ss):    # tua lại: bàn cờ thường trên xe đò, xóc một cái là bay
    im = khung(); s1 = ss[1] - .08; ct = luc(1, "tướng!"); xoc = ct + .28; ua = luc(1, "Ủa?"); nen(im, "xedo", t); b = 7 * math.sin(t * 17)
    B(im, 150, 1290 + b, 370, t, "normal" if t < xoc else "shock", arms=(30, 40) if t < xoc else (112, 112), face=0, turn=1, look=(2, 0 if t < xoc else -2)); M(im, 560, 1290 - b, 380, t, ("smug" if t < s1 else "brave") if t < xoc else "panic", arms=(40 if t < s1 or t > xoc else 96, 40 if t < xoc else 112), face=0, turn=-1, look=(-2, 0 if t < xoc else -2), rot=0 if t < xoc else 5 * math.sin(t * 15))
    d = ImageDraw.Draw(im); d.rounded_rectangle((120, 1120, 610, 1160), 12, fill=(214, 150, 96), outline=INK5, width=6); d.rectangle((150, 1160, 580, 1560), fill=(166, 106, 66), outline=INK5, width=6); ban_co(im, 360, 1076 + b * .4, 330, 0 if t < xoc else 5)
    for q, (l, dn) in enumerate(QUAN):
        x0 = 250 + q * 32; y0 = 1020 + (q % 2) * 34 + b * .4
        if t < xoc: quan(im, x0, y0, 96, l, t, None, 4 * math.sin(t * 17 + q), bool(dn))
        else: u = t - xoc; quan(im, x0 + (q - 3.5) * 175 * u ** .8, y0 - 1050 * u + (760 + 90 * (q % 3)) * u * u, 96 + 90 * min(1, u * 2), l, t, "so" if l == "vua" else None, u * (330 + 90 * q) * (-1) ** q, bool(dn))
    gap_mat(im, 90, 640, 130, t, "mo" if t < xoc else "so", 1, -5 + b * .4)
    if t < s1: label(im, "BÀN CỜ THƯỜNG", 360, 396, C["orange"], t, 60, -3, delay=luc(0, "Bàn")); truc_tiep(im, t, "TUA LẠI", 580, 480)
    elif t < ua: label(im, "CHIẾU TƯỚNG!", 360, 396, C["red"], t, 74, -4, delay=ct)
    else: label(im, "CHIẾU... CÁI SÀN XE", 360, 396, C["blue"], t, 56, 3, delay=ua)
    return may_quay(im, 1.03, 360, 760, rung(t, xoc, .5, 26))

def S3(t, ss):    # lộ hàng thật, xe lắc mà quân đứng yên
    im = khung(); s1 = ss[1] - .06; hit = luc(0, "hít")
    if t < s1:
        nen(im, "loto", t, .04); tia_nhan(im, max(0, 1 - t / .7), 360, 720, r=330, t=t); dan_sp(im, BAN(425), 362, 725 + 7 * math.sin(t * 2.4), 2 * math.sin(t * 1.8), ease_out_back((t + .08) / .4))
        B(im, 130, 1295, 300, t, "happy", arms=(20, 120), face=0, turn=1, look=(1, -2)); M(im, 590, 1295, 290, t, "shock" if t < hit else "love", arms=(60, 60), face=0, turn=-1, look=(-1, -2))
        label(im, "CỜ VUA NAM CHÂM", 360, 362, C["green"], t, 62, -3, delay=.12) if t < hit else label(im, "QUÂN HÍT DÍNH LÊN BÀN", 360, 362, C["orange"], t, 52, 3, delay=hit); small_caption(im, MO_TA, 360, 436, t, .25); return may_quay(im, 1 + .2 * max(0, 1 - t / .4), 360, 700)
    nen(im, "xedo", t); ua = luc(1, "Ủa,"); b = (20 if t < ua else 8) * math.sin(t * 21); B(im, 130, 1290 + b, 350, t, "laugh", arms=(100, 40), face=0, turn=1, look=(1, 0), rot=b * .4); M(im, 580, 1290 - b, 370, t, "brave" if t < ua else "shock", arms=(100, 100), face=0, turn=-1, look=(-2, -1), rot=-b * .5)
    dan_sp(im, BAN(400), 360, 720 + b * .5, b * .22); label(im, "LẮC NỮA! LẮC NỮA!", 360, 392, C["red"], t, 60, -4, delay=ss[1]) if t < ua else label(im, "VUA ĐỨNG YÊN LUÔN!", 360, 392, C["green"], t, 58, -3, delay=ua)
    return may_quay(im, 1.03, 360, 760, (b * .6, 0))

def buoc(im, n, t):   # thanh ba bước, bước xong thì đánh dấu xanh
    d = ImageDraw.Draw(im)
    for q in range(3):
        x = 248 + q * 112; d.line((x + 34, 452, x + 78, 452), fill=INK5, width=8) if q < 2 else None; m = (67, 163, 94) if n > q + 1 else ((255, 206, 60) if n == q + 1 else (236, 232, 224)); r = 32 + (4 * math.sin(t * 9) if n == q + 1 else 0); d.ellipse((x - r, 452 - r, x + r, 452 + r), fill=m, outline=INK5, width=5)
        if n > q + 1: d.line((x - 15, 453, x - 3, 466, x + 17, 438), fill=(255, 255, 255), width=9, joint="curve")
        else: d.text((x, 452), str(q + 1), font=font(44), fill=INK5, anchor="mm")
def tui(im, y=930):      # túi quần
    if "tq" not in _nv: _nv["tq"] = _svg(_r(0, 0, 900, 700, "#5B87B8", 0, 0) + "".join(_p(f"M{x} 0 V700", s="#4F79A8", v=3) for x in range(0, 900, 16)) + _p("M0 8 H900", s="#3D6592", v=16) + _p("M260 60 H680 V330 Q470 420 260 330 Z", "#6E9DCB", 7) + _p("M276 78 H664 V320 Q470 402 276 320 Z", s="#F4B64C", v=5, them='stroke-dasharray="16 11"') + _c(270, 66, 11, "#E2A04A", 4) + _c(670, 66, 11, "#E2A04A", 4), 900, 700)
    dan_sp(im, _nv["tq"], 425, y + 290)
def S4(t, ss):    # hướng dẫn nhanh: mở, đặt, gập bỏ túi; bước 4 đi lén
    im = khung(); h2 = ss[1] - .05; b3 = luc(1, "Ba,") - .05; dl = ss[2] - .06
    if t > dl:
        nen(im, "xedo", t + 3, .2); B(im, 130, 1290, 350, t, "normal" if t < dl + 1.3 else "angry", arms=(20, 20), face=0, turn=-2 if t < dl + 1.3 else 2, look=(-2, -1) if t < dl + 1.3 else (2, 0)); M(im, 560, 1290, 400, t, "smug", arms=(40, 40), face=0, turn=-1, look=(-2, 1), rot=3 * math.sin(t * 9)); dan_sp(im, BAN(330), 330, 690, 0); u = (t - dl) * 2.1 % 1; x = 470 - 130 * u; y = 640 - 60 * math.sin(math.pi * u); quan(im, x, y, 120, "ma", t, None, 0, True); tay_gau(im, 660, 1040, x + 62, y + 46, 42, "M"); label(im, "4. LÉN ĐI 2 NƯỚC!", 360, 392, C["red"], t, 64, -4, delay=luc(2, "lén")); return im
    n = 1 if t < h2 else (2 if t < b3 else 3); nen(im, "caphe", t, .3); d = ImageDraw.Draw(im); d.rounded_rectangle((-40, 1090, 880, 1560), 20, fill=(196, 134, 82), outline=INK5, width=6)
    if n == 1:
        m = luc(0, "mở"); k = (t - m) / .35
        if k < 0: dan_sp(im, GAP(270 + 10 * math.sin(t * 8)), 370, 770, 0)
        else: dan_sp(im, BAN(430), 372, 740, 0, .6 + .4 * ease_out_back(k))
    elif n == 2:
        z = 1.42; dan_sp(im, BAN(430), 372, 740, 0); v = (t - h2) * 1.7; q = int(v) % 3; u = min(1, (v % 1) / .62); X, Y = ((372, 700), (330, 770), (430, 820))[q]
        [quan(im, *((372, 700), (330, 770), (430, 820))[w], 118, "tot") for w in range(q)]; h = 170 * (1 - ease(u)); quan(im, X, Y - h, 118, "tot"); tay_gau(im, 210, 1170, X - 66, Y - h + 26, 40, "B") if u < 1 or v % 1 < .8 else None
        d = ImageDraw.Draw(im); [d.arc((X - r, Y + 34 - r * .4, X + r, Y + 34 + r * .4), 0, 360, fill=(226, 60, 70), width=6) for r in (46, 72)] if u == 1 else None; once(f"q{int(v)}", "click", t, h2 + (int(v) + .5) / 1.7)
        small_caption(im, "Quân trên tay: hình minh họa", 470, 1020, t, h2 + .1)
    else:
        g = luc(1, "gập"); w = luc(1, "bỏ"); k = ease_out_back((t - g + .1) / .3); y = kf(t, (w - .05, 700), (w + .35, 925))
        dan_sp(im, BAN(430), 372, 740, 0, max(.04, 1 - max(0, t - g + .2) / .2)) if t < g else dan_sp(im, GAP(235), 445, y, 0, k); tui(im, 860) if t > g - .05 else None
    B(im, 120, 1300, 330, t, "happy", arms=(20, 60), face=0, turn=1, look=(2, -1)); ten = ("1. MỞ BÀN CỜ RA", "2. ĐẶT QUÂN VÔ Ô", "3. GẬP LẠI, BỎ TÚI")[n - 1]; m1 = luc(0, "Một,")
    if t < m1: label(im, "HƯỚNG DẪN NHANH", 360, 362, C["red"], t, 58, -3, delay=.02)
    else: label(im, ten, 360, 362, (C["blue"], C["orange"], C["green"])[n - 1], t, 54, -3, delay=(m1, h2, b3)[n - 1])
    buoc(im, n if t > m1 else 0, t); return im

def mui_ten(im, a, b, chu, k, lech=(0, 0)):      # mũi tên hai đầu ghi kích thước
    if k <= 0: return
    d = ImageDraw.Draw(im); k = min(1, k); cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; p = [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in (a, b)]; g = math.atan2(b[1] - a[1], b[0] - a[0])
    for w, c in ((20, (255, 255, 255)), (10, (226, 40, 50))):
        d.line(p, fill=c, width=w)
        for (x, y), s in zip(p, (0, math.pi)): [d.line((x, y, x + 34 * math.cos(g + s + e), y + 34 * math.sin(g + s + e)), fill=c, width=w) for e in (-.6, .6)]
    f = font(48); w = f.getbbox(chu)[2] / 2 + 16; x, y = cx + lech[0], cy + lech[1]; d.rounded_rectangle((x - w, y - 32, x + w, y + 32), 12, fill=(226, 40, 50), outline=(255, 255, 255), width=5); d.text((x, y + 2), chu, font=f, fill=(255, 255, 255), anchor="mm")
def S5(t, ss):    # kích thước thật, kiến chơi cờ, lưu ý em bé
    im = khung(); s1 = ss[1] - .06; s2 = ss[2] - .06
    if t < s1:
        nen(im, "loto", t, .04); g = luc(0, "gập") - .08; k = luc(0, "mười")
        if t < g:
            dan_sp(im, BAN(340), 385, 660, 0); mui_ten(im, (145, 768), (548, 878), "13 cm", (t - k + .1) / .3, (0, 4)); mui_ten(im, (100, 705), (200, 495), "13 cm", (t - k - .15) / .3, (-10, 0)); label(im, "SHOP GHI: 13 x 13 CM", 360, 362, C["yellow"], t, 56, -3, delay=.12)
        else:
            q = 560 / 262; a = _sp.get("tay") or _sp.setdefault("tay", Image.open(f"{D}/anh/{SP}").convert("RGB").crop((332, 52, 600, 198))); u = ease_out_back((t - g) / .3); L = _sp.setdefault("tay2", (lambda z: (ImageDraw.Draw(z).rounded_rectangle((0, 0, 639, 367), 22, fill=(255, 255, 255), outline=INK5, width=6), z.paste(a.resize((604, 330), Image.LANCZOS), (18, 18)), z)[2])(Image.new("RGBA", (640, 368), (0, 0, 0, 0)))); dan_sp(im, L, 360, 690, -2, u); label(im, "GẬP LẠI GỌN TRONG TAY", 360, 362, C["green"], t, 52, 3, delay=g)
        small_caption(im, MO_TA, 360, 438, t, .2); B(im, 130, 1295, 300, t, "happy", arms=(20, 118), face=0, turn=1, look=(1, -2)); M(im, 585, 1295, 290, t, "normal" if t < g else "shock", arms=(30, 60), face=0, turn=-1, look=(-2, -2)); return im
    if t < s2:
        nen(im, "caphe", t + 4, .25); M(im, 360, 1340, 470, t, "shock" if t < luc(1, "kiến") else "love", arms=(60, 100), face=0, look=(0, -2)); d = ImageDraw.Draw(im); d.rounded_rectangle((-40, 1110, 880, 1560), 10, fill=(196, 134, 82), outline=INK5, width=6); dan_sp(im, BAN(300), 360, 640, 0)
        for q, x in enumerate((118, 602)): mini(im, x, 700 - 14 * abs(math.sin(t * 8 + q)), 46, t, "cuoi" if q else "le_luoi", (176, 72, 52), "tron", .8, 0, q); d = ImageDraw.Draw(im); [d.line((x + s * 14, 656 - 14 * abs(math.sin(t * 8 + q)), x + s * 34, 618 - 14 * abs(math.sin(t * 8 + q))), fill=INK5, width=7) for s in (-1, 1)]
        kinh = luc(1, "kiến"); label(im, "GIẢI CỜ VUA CỦA KIẾN", 360, 392, C["orange"], t, 54, -3, delay=kinh); return im
    nen(im, "nha", t + 2); B(im, 190, 1330, 440, t, "brave", arms=(30, 124), face=0, turn=1, look=(2, -1), rot=3 * math.sin(t * 7)); quan(im, 455, 720, 300, "vua", t, "so", 6 * math.sin(t * 9)); d = ImageDraw.Draw(im); [d.ellipse((455 - 185 + e, 720 - 185 + e, 455 + 185 - e, 720 + 185 - e), outline=c, width=w) for e, c, w in ((0, (255, 255, 255), 34), (6, (226, 40, 50), 22))]; d.line((455 - 122, 720 - 122, 455 + 122, 720 + 122), fill=(226, 40, 50), width=22); gap_mat(im, 560, 1050, 165, t, "gian", -1, 3); label(im, "ĐỂ XA TẦM TAY EM BÉ", 360, 392, C["red"], t, 54, -3, delay=luc(2, "đừng")); return im

def S6(t, ss):    # cú lật: vua nam châm dính muỗng, tắm hủ tiếu lần hai
    im = khung(); s1 = ss[1] - .06; s2 = ss[2] - .28; nen(im, "hutieu", t + 6); tam = s2 + .24
    if t < s1:
        M(im, 560, 1180, 400, t, "love", arms=(100, 40), face=0, turn=-1, look=(-2, 1), rot=4 * math.sin(t * 9)); ban_an(im); dan_sp(im, BAN(230), 160, 900, 0); to(im, 400, 1005, 320, False); x = kf(t, (0, 330), (s1 - .3, 310), (s1, 380)); y = 800 + 60 * math.sin(t * 4); muong(im, x, y, .9, 205); tay_gau(im, 515, 1010, x + 48, y - 80, 44, "M"); to(im, 400, 1005, 320); khoi(im, 400, 900, t, 3); label(im, "GIẢI LAO HỦ TIẾU", 360, 396, C["orange"], t, 60, -3, delay=luc(0, "húp")); return im
    if t < s2:
        d_ = luc(1, "dính"); M(im, 550, 1230, 440, t, "love" if t < d_ else "shock", arms=(110, 30), face=0, turn=-1, look=(-2, -1)); ban_an(im, 1110); g = 7 * math.sin(t * 13); muong(im, 270, 820, 1.7, g); quan(im, 275 + g, 690, 340, "vua", t, "so", g * 1.6, noi=speaking("A", GT)); tay_gau(im, 470, 1130, 270 - g, 1010, 54, "M"); d = ImageDraw.Draw(im); [d.arc((275 - r, 700 - r, 275 + r, 700 + r), a, a + 46, fill=(226, 60, 70), width=9) for r in (190 + 14 * math.sin(t * 9), 222 + 14 * math.sin(t * 9)) for a in (157, -23)]
        gap_mat(im, 585, 620, 140, t, "so", -1, 5); label(im, "NAM CHÂM + MUỖNG = ...", 360, 396, C["blue"], t, 52, -3, delay=d_); return im
    M(im, 585, 1160, 390, t, "panic", arms=(110, 110), face=0, turn=-1, look=(-2, 0), rot=4 * math.sin(t * 14)); hb = B(im, 125, 1150, 360, t, "shock" if t < tam + .8 else "laugh", arms=(30, 116), face=0, turn=1, look=(2, 0), rot=3 * math.sin(t * 11)); ban_an(im); to(im, 350, 1000, 340, False); y = kf(t, (s2, 430), (tam, 980), (tam + .3, 868)); quan(im, 350, y, 320, "vua", t, "gian" if t > tam + .3 else "so", 300 * max(0, tam - t) + 7 * math.sin(t * 6), soi_=t > tam, noi=.7 * abs(math.sin(t * 9))); to(im, 350, 1000, 340); toe(im, 340, 890, t, tam, 16); khoi(im, 480, 880, t, 3); mic(im, 235, 960, .55, 20); gap_mat(im, 560, 610, 125, t, "so", -1, 5)
    label(im, "VUA TẮM LẦN HAI!", 360, 396, C["red"], t, 66, -4, delay=luc(2, "Vua")); truc_tiep(im, t, y=500) if t > tam else None; return may_quay(im, 1.02, 360, 760, rung(t, tam, .35, 18))

def S7(t, ss):    # chốt đơn
    im = khung(); nen(im, "xedo", t + 8); g = ss[1] - .1; b2 = ss[2] - .06; b = 6 * math.sin(t * 15)
    dan_sp(im, BAN(385), 362, 690 + b * .5, 1.5 * math.sin(t * 2), ease_out_back((t + .02) / .35)); B(im, 140, 1300 + b, 335, t, "happy" if t < g else "laugh", arms=(20, 100 + 8 * math.sin(t * 7)), face=0, turn=1); M(im, 580, 1300 - b, 340, t, "normal" if t < g else ("brave" if t < b2 else "smug"), arms=(40, 45), face=0, turn=-1, look=(-2, -1) if t < g else (0, 0), rot=3 * math.sin(t * 6)); d = ImageDraw.Draw(im); cart(d, 640, 500, .6, t) if t < g else None
    if t > b2 - .15:
        y = kf(t, (b2 - .15, 1500), (b2 + .15, 985)); quan(im, 362, y, 330, "vua", t, "gian", 5 * math.sin(t * 16), soi_=True, noi=speaking("A", GT)); d = ImageDraw.Draw(im)
        for q in range(4): u = (t * 1.7 + q / 4) % 1; X = 290 + q * 48; Y = y + 40 + 120 * u; d.ellipse((X - 8, Y - 12, X + 8, Y + 12), fill=(240, 183, 101), outline=INK5, width=3)
    if t < g: label(im, "ĐI XE ĐÒ NHỚ ĐEM THEO", 350, 368, C["green"], t, 50, -3, delay=luc(0, "đi"))
    elif t < b2: label(im, "GỬI ĐỨA ĐỔ THỪA XE LẮC!", 360, 368, C["yellow"], t, 48, -4, delay=g + .3)
    else: label(im, "KHĂN ĐÂU?!", 360, 368, C["orange"], t, 72, 4, delay=ss[2])
    d = ImageDraw.Draw(im); arrow_down(d, 362, 1085, t) if t < b2 - .15 else None; small_caption(im, "Ảnh và thông tin theo mô tả của shop", 360, 440, t, .3); return im
SC = [S0, S1, S2, S3, S4, S5, S6, S7]
if __name__ == "__main__": run()
