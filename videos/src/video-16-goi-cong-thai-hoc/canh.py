"""Gối công thái học combo 2: "Sáng nay Sài Gòn bị nghiêng". Video đầu tiên của Nợ và Đời.
Kiểu hook: khoe sai chỗ (đổ thừa thành phố nghiêng). Cú lật: cổ thẳng rồi thì tới tiền nhà, Đời lại nghiêng."""
import os
GOI = os.environ["GOI_SKILL"]; VD = os.environ["THU_MUC_VIDEO"]
NO_DOI = os.environ.get("NO_DOI", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/no_doi.py")
NGHI = {(0, 1): .1}
CHOT = {(2, 1): (.55, 360, 570), (4, 2): (.7, 360, 780), (7, 1): (1.0, 240, 680)}
CHUYEN = {1: "lia", 2: "cat", 3: "cat", 4: "lia", 5: "cat", 6: "lia", 7: ("tron", {"x": 360, "y": 800}), 8: "cat"}
NHAC = {0: "bua", 1: "vui", 3: "vui", 4: "bua", 5: "vui", 7: "bua", 8: "vui"}
AN_PHU_DE = {(0, 0)}
MEME = [(0, 1, 0, "dap", .4, 220, 760), (4, 1, 0, "chop", .2)]
TIENG = [(0, 0, 0, "huyt_xuong", .8), (0, 0, "sáng", "quac", .7), (0, 0, "nghiêng", "boing", .9), (0, 1, 0, "dung_dia", .8), (0, 1, "thẳng", "ding", .7), (0, 1, "vẹo", "rop"), (0, 1, ("cuoi", 0), "boom"),
         (1, 0, 0, "nghi", .7), (1, 1, "Cao", "len_cap", .6), (1, 1, "gập", "bonk"), (1, 2, "xẹp", "bum", .9), (1, 2, "hụt", "huyt_xuong", .7), (1, 2, ("cuoi", -.1), "thud", .8),
         (2, 0, "vai", "pop"), (2, 0, "lấp", "vut", .8), (2, 0, "ngang", "ding"), (2, 1, "hai", "phich"), (2, 1, ("cuoi", .05), "bum"), (2, 1, ("cuoi", .3), "de", .8),
         (3, 0, "cuốn", "vut"), (3, 0, "nhét", "bup"), (3, 0, "dưới", "ding", .8), (3, 1, "sấp,", "thud", .8), (3, 1, "vặn", "gay", .8), (3, 1, ("cuoi", -.1), "buzz", .7),
         (4, 0, "bung", "whoosh"), (4, 0, "đầu", "hihi", .8), (4, 0, ("cuoi", -.05), "ngo", .7), (4, 1, 0, "thien_than"), (4, 1, "lõm", "click"), (4, 1, "mép", "click"), (4, 1, "đỡ", "lap_lanh", .8), (4, 2, "yên", "ken", .8), (4, 2, ("cuoi", .05), "tada", .8),
         (5, 0, "Một,", "ding", .7), (5, 0, "vô", "phich", .7), (5, 0, "Hai,", "ding", .7), (5, 0, "sát", "chut", .6), (5, 1, "Ba,", "ding", .7), (5, 1, "ngang", "len_cap", .7),
         (6, 0, "cao", "tic"), (6, 0, "Mỏi", "nghi", .6), (6, 0, "đi", "chuong", .6),
         (7, 0, "đóng", "kaching"), (7, 0, ("cuoi", -.1), "tim", .7), (7, 1, "Sài", "huyt_xuong", .8), (7, 1, ("cuoi", .05), "boom"), (7, 1, ("cuoi", .4), "hihi"),
         (8, 0, "nghiêng!", "boing", .8), (8, 0, "hai", "pop"), (8, 0, "giỏ", "kaching")]
exec(open(os.path.join(GOI, "scripts", "engine.py"), encoding="utf-8").read())
exec(open(NO_DOI, encoding="utf-8").read())
SP = "sp_01.png"; MO_TA = "Ảnh thật của shop"; MINH_HOA = "Hình minh họa"; I5 = "#4E3229"
_vien = [(17, 265), (22, 220), (45, 180), (85, 145), (140, 113), (215, 82), (300, 57), (390, 42), (480, 36), (575, 38), (650, 54), (720, 84), (800, 132), (880, 178), (960, 213), (1050, 244), (1150, 266), (1270, 290), (1370, 322), (1450, 362), (1510, 410), (1548, 460), (1572, 520), (1582, 600), (1578, 650), (1560, 690), (1500, 735), (1400, 787), (1300, 832), (1200, 876), (1100, 918), (1010, 940), (940, 940), (860, 925), (780, 905), (710, 872), (650, 825), (600, 775), (560, 725), (525, 675), (480, 635), (420, 597), (360, 568), (290, 545), (215, 520), (150, 480), (100, 440), (55, 385), (28, 330)]
GOI_CAT = [(x / 2, y / 2 + 290) for x, y in _vien]      # viền cái gối phía trước trên ảnh gốc 800x800
def goi(cao): return anh_sp(SP, int(cao), GOI_CAT, 6)
def ve_goi(im, x, y, cao, rot=0.0, k=1.0): dan_sp(im, goi(cao), x, y, rot, k)
def tren_goi(x, y, cao, px, py): s = cao / 452; return x + (px - 400) * s, y + (py - 534) * s   # điểm trên ảnh gốc -> chỗ trên hình
@lru_cache(None)
def _goi_sk(): return skia.Image.fromarray(np.array(goi(420)).copy(), colorType=skia.kRGBA_8888_ColorType)
def om_goi(rong=250, dy=6, rot=0):          # Nợ hoặc Đời ôm gối thật trước ngực
    def f(c, x, y): a = _goi_sk(); s = rong / a.width(); c.save(); c.translate(x, y + dy); c.rotate(rot); c.drawImageRect(a, skia.Rect.MakeXYWH(-rong / 2, -a.height() * s / 2, rong, a.height() * s), khop.LAY); c.restore()
    return f
def sv(im, body, x=0, y=0, k=1.0, rot=0.0, defs=""):    # vẽ nét vector lên hình, gốc đặt ở (x, y)
    s = skia.Surface(*im.size); c = s.getCanvas(); o = im.size == (KW, KH); c.translate(x + (OX if o else 0), y + (OY if o else 0)); c.rotate(rot); c.scale(k, k)
    skia.SVGDOM.MakeFromStream(skia.MemoryStream(f'<svg xmlns="http://www.w3.org/2000/svg">{defs}{body}</svg>'.encode(), True)).render(c)
    im.alpha_composite(Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)))
def g(body, them): return f'<g transform="{them}">{body}</g>'
def goi_cu(w=210, h=60, vui=False):         # cái gối cũ của Đời
    o = _p(f"M8 {h*.5} Q-6 6 {w*.16} 6 Q{w*.5} -4 {w*.84} 6 Q{w+6} 4 {w-8} {h*.5} Q{w+4} {h-2} {w*.84} {h-4} Q{w*.5} {h+4} {w*.16} {h-4} Q-6 {h-2} 8 {h*.5} Z", "#FFF6E2", 5)
    return o + "".join(_p(f"M{w*a} {h*.2} Q{w*a+8} {h*.5} {w*a} {h*.8}", s="#E7CFA6", v=4) for a in (.25, .5, .75))
def dau_ben():                              # đầu Đời nhìn ngang, gốc là chân cổ
    return _p("M-26 6 L-22 -44 H24 L26 6 Z", "#F2C49A", 5) + _p("M-46 -112 Q-34 -152 10 -154 Q52 -152 58 -112 L68 -92 Q66 -84 56 -84 Q58 -48 28 -40 Q-20 -34 -42 -70 Z", "#F7CDA4", 5) + _p("M-20 -92 Q-34 -104 -36 -84 Q-34 -66 -18 -72", "#F2BD92", 4) + _p("M-20 -44 Q-66 -56 -70 -104 L-84 -112 L-68 -126 L-74 -148 L-50 -150 L-46 -176 L-20 -164 L0 -186 L16 -166 L44 -172 L48 -150 L68 -142 L52 -126 Q36 -134 22 -120 Q4 -128 -8 -106 L-18 -96 Q-34 -104 -38 -84 Q-34 -68 -20 -66 Z", "#3B3338", 5) + _p("M30 -98 Q40 -90 50 -98", v=5) + _p("M28 -116 L50 -114", v=5) + _p("M34 -60 Q42 -58 48 -62", v=4.5)
def dau_truoc(mat="ngu"):                   # đầu Đời nhìn thẳng, gốc là chân cổ
    m = {"ngu": _p("M-34 -84 Q-24 -74 -14 -84 M14 -84 Q24 -74 34 -84", v=5) + _p("M-9 -56 Q0 -50 9 -56", v=4.5), "kho": _p("M-36 -92 L-14 -84 L-36 -76 M36 -92 L14 -84 L36 -76", v=5) + _p("M-12 -52 Q0 -64 12 -52", v=5)}[mat]
    return _p("M-24 6 L-22 -40 H22 L24 6 Z", "#F2C49A", 5) + _c(-60, -84, 14, "#F2BD92", 4) + _c(60, -84, 14, "#F2BD92", 4) + _p("M-58 -92 Q-56 -30 0 -28 Q56 -30 58 -92 Q50 -150 0 -150 Q-50 -150 -58 -92 Z", "#F7CDA4", 5) + _p("M-62 -90 Q-74 -128 -52 -142 L-58 -164 L-32 -158 L-20 -182 L2 -164 L26 -180 L32 -158 L58 -160 L52 -140 Q74 -124 62 -90 L48 -112 L36 -102 L22 -120 L4 -104 L-10 -122 L-26 -102 L-40 -114 Z", "#3B3338", 5) + m
AO_, AO2 = "#5CC4BD", "#4AA9A4"
def nam(kieu, a, h, t=0.0, mau="#E2483D", net=True, mat="ngu", ten_goi=None):
    """Người nằm trên nệm, đầu bên trái, mặt nệm ở y=0. kieu: ngua, nghieng, sap. a: độ ngóc của đầu. h: chiều cao gối."""
    day = {"ngua": 150, "nghieng": 232, "sap": 140}[kieu]; cy = {"ngua": -100, "nghieng": -118, "sap": -58}[kieu]; th = 3 * math.sin(t * 2.2)
    o = _r(-120, 0, 720, 70, "#8CC7D6", 14, 5) + _r(-120, 0, 720, 20, "#B9E2EA", 8, 5) + _r(-104, 70, 26, 60, "#A5683C", 4, 5) + _r(560, 70, 26, 60, "#A5683C", 4, 5)
    if h: o += g(goi_cu(196, h) if not ten_goi else ten_goi, f"translate(-58 {-h})")
    than = _p(f"M140 {-day*.86} Q170 {-day-th} 260 {-day-th} L420 {-day*.94} Q440 -60 420 0 H150 Q120 -30 140 {-day*.86} Z", AO_, 5)
    quan = _p(f"M410 {-day*.94} Q520 {-day*.9} 640 {-day*.62} V0 H410 Q440 -60 410 {-day*.94} Z", "#4D6FA3", 5)
    tay = _p(f"M200 {-day*.55} Q270 {-day*.32} 350 {-day*.5}", s=I5, v=52) + _p(f"M200 {-day*.55} Q270 {-day*.32} 350 {-day*.5}", s=AO2, v=42) + _c(362, -day * .52, 20, "#F7CDA4", 5)
    dau_ = dau_ben() if kieu == "ngua" else dau_truoc(mat); mui = _p(f"M128 {cy-54} Q176 {cy-62} 190 {cy} Q176 {cy+58} 128 {cy+50} Q150 {cy} 128 {cy-54} Z", AO2, 5)
    o += quan + than + g(dau_, f"translate(150 {cy}) rotate({-90 + a})") + mui + tay
    if net:
        r = math.radians(a); X, Y = 150 - 170 * math.cos(r), cy - 170 * math.sin(r)
        o += _p(f"M520 {cy} H170 Q150 {cy} 140 {cy - 10*math.sin(r)} L{X:.0f} {Y:.0f}", s="#fff", v=17) + _p(f"M520 {cy} H170 Q150 {cy} 140 {cy - 10*math.sin(r)} L{X:.0f} {Y:.0f}", s=mau, v=9, them='stroke-dasharray="20 13" stroke-linecap="round"')
    return o
def khan(cuon):                             # khăn tắm: 0 trải ra, 1 cuốn xong
    w = 330 - 0 * cuon; h = 230 * (1 - cuon); o = _r(-w / 2, -h, w, h, "#FFD98A", 10, 5) + "".join(_r(-w / 2, -h * q - 8, w, 12, "#F08A3C", 0, 0) for q in (.3, .7)) if h > 24 else ""
    r = 14 + 34 * cuon; return o + _r(-w / 2, -h - r, w, 2 * r, "#FFE4A6", r, 5) + _c(-w / 2 + r * .55, -h, r * .55, "#FFD98A", 4, r) + _c(-w / 2 + r * .55, -h, r * .26, "#FFF1CC", 3, r * .5) + _p(f"M{w*.2} {-h-r} V{-h+r} M{w*.32} {-h-r} V{-h+r}", s="#F08A3C", v=8)
def quan_jean(): return _r(-120, -30, 240, 30, "#4D6FA3", 9, 5) + _r(-114, -60, 228, 30, "#6C8FC4", 9, 5) + _p("M-104 -15 H104 M-100 -45 H100", s="#F2C063", v=3, them='stroke-dasharray="9 7"') + _r(60, -56, 34, 20, "#B87A48", 3, 3)
def xe_may():                               # xe máy dựng chân chống, chưa có yên
    o = _p("M-20 -20 L-46 34", v=12) + "".join(_c(x, 0, 62, "#3F3B3D", 6) + _c(x, 0, 40, "#8E8A8C", 4) + _c(x, 0, 26, "#D9D2C6", 4) + _c(x, 0, 8, "#6F6A6C", 3) for x in (-190, 196)) + _r(-300, -44, 130, 16, "#B9B3A8", 8, 4)
    o += _p("M-262 -84 Q-250 -148 -150 -146 L40 -140 L84 -40 L20 -10 H-90 Q-120 -72 -190 -74 Z", "#E2483D", 6) + _p("M120 -250 L150 -240 L206 -60 Q214 -20 176 -18 L70 -20 L60 -46 L140 -60 Z", "#E2483D", 6) + _p("M-200 -112 H20", s="#FFE36B", v=8) + _p("M196 -4 L150 -190", v=14) + _p("M196 -4 L150 -190", s="#D9D2C6", v=6)
    return o + _p("M132 -250 L92 -274 M140 -250 L176 -286", v=13) + _c(180, -292, 22, "#BFE3EA", 5) + _c(172, -210, 24, "#FFF1B5", 5) + _p("M-268 -112 l-20 6 v24 l22 -4 Z", "#FFB74D", 4)
def nhan2(im, chu, x, y, co, mau, t, t0): label(im, chu, x, y, C[mau], t, co, -3, delay=t0)
def muiten(d, x0, y0, x1, y1, mau=(226, 72, 61), v=11):
    a = math.atan2(y1 - y0, x1 - x0)
    for w_, m in ((v + 8, C["ink"]), (v, mau)):
        d.line((x0, y0, x1 - 10 * math.cos(a), y1 - 10 * math.sin(a)), fill=m, width=w_); z = 30 if m != C["ink"] else 38; e = 0 if m != C["ink"] else 6
        d.polygon([(x1 + e * math.cos(a), y1 + e * math.sin(a))] + [(x1 - z * math.cos(a + s), y1 - z * math.sin(a + s)) for s in (-.5, .5)], fill=m)
def buoc(im, n, y=452):
    d = ImageDraw.Draw(im)
    for q in range(3):
        x = 248 + q * 112
        if q < 2: d.line((x + 34, y, x + 78, y), fill=C["ink"], width=8)
        d.ellipse((x - 32, y - 32, x + 32, y + 32), fill=(67, 163, 94) if n > q + 1 else ((255, 206, 60) if n == q + 1 else (236, 232, 224)), outline=C["ink"], width=5)
        if n > q + 1: d.line((x - 15, y + 1, x - 3, y + 14, x + 17, y - 14), fill=(255, 255, 255), width=9, joint="curve")
        else: d.text((x, y), str(q + 1), font=font(44), fill=C["ink"], anchor="mm")
@lru_cache(None)
def dau_doi(cao, mat):                      # riêng cái đầu Đời, lấy từ bộ khớp
    s = skia.Surface(700, 700); c = s.getCanvas(); c.scale(2, 2); c.translate(175 - 645, 175 - 420); khop.dau(c, "T", khop.tu_the(mat=mat), khop.Bien())
    a = Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)); a = a.crop(a.getbbox()); return a.resize((int(a.width * cao / a.height), cao), Image.LANCZOS)

@lru_cache(None)
def giay_tien_nha():
    a = Image.new("RGBA", (150, 176), (0, 0, 0, 0)); d = ImageDraw.Draw(a); d.rounded_rectangle((3, 3, 146, 172), 8, fill=(255, 253, 244), outline=C["ink"], width=5); d.rectangle((6, 6, 143, 48), fill=(226, 72, 61)); d.text((75, 29), "TIỀN NHÀ", font=font(28), fill=(255, 255, 255), anchor="mm")
    [d.line((22, 74 + q * 26, 126 - q * 16, 74 + q * 26), fill=(169, 148, 128), width=7) for q in range(3)]; return a
def S0(t, ss):     # hook: cả Sài Gòn nghiêng trong mắt Đời
    im = khung(); s1 = ss[1] - .05; k = kf(t, (0, -12), (s1, -12), (s1 + .3, 1.6), (s1 + .5, 0)); k += 1.4 * math.sin(t * 3) * (t < s1); nen2(im, "comtam", t, .1, k); v = luc(1, "vẹo")
    a = kf(t, (0, 25), (s1, 25), (s1 + .2, 21), (s1 + .5, 26)) + 1.5 * math.sin(t * 5)
    J = DOI(im, 205, 1150, 650, t, "dung" if t < s1 else "giat", hoa=("dung", s1) if t >= s1 else None, mat="nghi" if .9 < t < s1 else "soc", dau=a, than=5, vaiL=18, **(dict(vaiR=70 + 4 * math.sin(t * 9), khuyuR=150, tayR="xoe") if t < s1 else {}))
    sv(im, _bantron(0, 0, .9), 388, 1200); ve_goi(im, 388, 1082 - 4 * abs(math.sin(t * 6)), 118, 0)
    NO(im, 565, 1150, 600, t, "dung", mat="nghi" if t < s1 else ("cuoi" if t < v else "vui"), vaiL=22 if t < s1 else 74, khuyuL=8 if t < s1 else 108 + 5 * math.sin(t * 9), tayL="nam" if t < s1 else "chi", dau=-4, quay=-.8, nx=-.8)
    if t < s1: chu_hook(im, [("SÀI GÒN", C["white"]), ("BỊ NGHIÊNG???", C["yellow"])], t, 205, 0, 104)
    else:
        x, y = J["tay"][0]; d = ImageDraw.Draw(im)
        if t > luc(1, "cổ"):
            for q in range(9): d.line((205, 520 + q * 44, 205, 542 + q * 44), fill=(255, 255, 255), width=12); d.line((205, 522 + q * 44, 205, 540 + q * 44), fill=(67, 163, 94), width=7)
            d.arc((25, 545, 385, 905), 270, 270 + 26, fill=(226, 72, 61), width=13)
        nhan2(im, "THÀNH PHỐ THẲNG BĂNG", 360, 392, 52, "green", t, s1 + .1) if t < v - .1 else nhan2(im, "CÁI CỔ MỚI NGHIÊNG!", 360, 392, 58, "red", t, v - .1)
    return im

def S1(t, ss):     # gối cao quá, xẹp quá
    im = khung(); s1, s2 = ss[1] - .06, ss[2] - .06; nen2(im, "phong", t, .1 if t < s1 else .4)
    if t < s1:
        J = DOI(im, 205, 1150, 650, t, "cam", mat="nghi", dau=20 + 2 * math.sin(t * 4)); x = sum(p[0] for p in J["tay"]) / 2; y = sum(p[1] for p in J["tay"]) / 2; sv(im, g(goi_cu(270, 92), "translate(-135 -36)"), x, y, 1, 4 * math.sin(t * 4))
        NO(im, 555, 1150, 600, t, "cam", mat="nghi", quay=-.5, nx=-.7, cam=om_goi(270)); nhan2(im, "TẠI SAO TA?", 330, 392, 58, "yellow", t, .15); return im
    c, x = luc(1, "Cao"), luc(2, "xẹp"); gp = luc(1, "gập")
    if t < s2: a, h = kf(t, (c, 2), (c + .35, 14), (gp, 16), (gp + .25, 31)), kf(t, (c, 58), (c + .35, 92), (gp, 95), (gp + .25, 116))
    else: a, h = kf(t, (x - .1, 31), (x + .25, -10), (luc(2, "hụt"), -10), (luc(2, "hụt") + .2, -23)), kf(t, (x - .1, 116), (x + .25, 32), (luc(2, "hụt") + .2, 18))
    sv(im, nam("ngua", a, h, t), 150, 880, 1.2)
    NO(im, 600, 1200, 340, t, "dung", mat="vui" if t < c else "buon", vaiL=88, khuyuL=140 + 5 * math.sin(t * 6), tayL="chi", quay=-.6, nx=-.6); ve_goi(im, 380, 1090, 108, 0)
    d = ImageDraw.Draw(im)
    if t < s2 and t > c: nhan2(im, "GỐI CAO QUÁ", 350, 392, 62, "red", t, c); (muiten(d, 95, 690, 165, 580) if t > gp else None)
    if t >= s2: nhan2(im, "GỐI XẸP QUÁ", 350, 392, 62, "orange", t, x); (muiten(d, 200, 610, 200, 715) if t > luc(2, "hụt") else None)
    small_caption(im, "Nguồn: BV Tâm Anh, Harvard Health", 350, 474, t, s1 + .2); return im

def S2(t, ss):     # nằm nghiêng: lấp khoảng vai
    im = khung(); s1 = ss[1] - .06; nen2(im, "phong", t + 4, .4 if t < s1 else .1); lp = luc(0, "lấp"); ng = luc(0, "ngang")
    if t < s1:
        a, h = kf(t, (0, -22), (lp, -22), (lp + .5, 0)), kf(t, (0, 20), (lp, 20), (lp + .5, 62)); ok = t > ng - .1
        sv(im, nam("nghieng", a, h, t, "#43A35E" if ok else "#E2483D", True, "ngu" if ok else "kho"), 150, 905, 1.2); d = ImageDraw.Draw(im); v = luc(0, "vai")
        if v < t < lp: d.line((350, 634, 350, 900), fill=C["ink"], width=15); d.line((350, 638, 350, 896), fill=(255, 214, 64), width=8); nhan2(im, "VAI CAO", 390, 575, 42, "yellow", t, v)
        if t < ng: nhan2(im, "GỐI PHẢI LẤP KHOẢNG NÀY", 350, 392, 50, "orange", t, luc(0, "gối")); (muiten(d, 200, 1030, 165, 885) if t > luc(0, "gối") else None)
        else: nhan2(im, "ĐẦU NGANG LƯNG", 350, 392, 62, "green", t, ng)
        NO(im, 600, 1200, 340, t, "dung", mat="vui" if not ok else "cuoi", vaiL=88, khuyuL=140 + 5 * math.sin(t * 6), tayL="chi" if not ok else "like", quay=-.6, nx=-.6); ve_goi(im, 380, 1100, 108)
        small_caption(im, "Nguồn: ĐH bang Ohio", 350, 474, t, .3); return im
    ha = luc(1, "hai") - .1
    J = DOI(im, 360, 1165, 640, t, "cam", mat="goc" if t < ha else "nghi", dau=17, quay=0.0, cam=lambda c, x, y: None)
    x = sum(p[0] for p in J["tay"]) / 2; y = sum(p[1] for p in J["tay"]) / 2; sv(im, quan_jean(), x, y + 30 - 60 * max(0, 1 - (t - ha) / .15) * (t > ha), 1.0, 3 * math.sin(t * 4)) if t > ha else None
    ve_goi(im, 135, 1120, 115); nhan2(im, "2 CÁI QUẦN JEAN", 330, 392, 60, "blue", t, ha); return im

def S3(t, ss):     # mẹo khăn tắm, bớt nằm sấp
    im = khung(); s1 = ss[1] - .06; nen2(im, "phong", t + 8, .4); cu, nh, du = luc(0, "cuốn"), luc(0, "nhét"), luc(0, "ngay")
    if t < s1:
        if t < du - .05:
            k = kf(t, (cu, 0), (cu + .8, 1)); u = kf(t, (nh, 0), (nh + .6, 1)); d = ImageDraw.Draw(im)
            if t > nh - .3: sv(im, goi_cu(430, 170), 105, 690, ease_out_back((t - nh + .3) / .3))
            sv(im, khan(k), 330 - 0 * u, 830 - 30 * (k > .99) * math.sin(min(1, (t - cu - .8) / .3) * 3.14) + 0 * u, 1.0 - .28 * u) if u < .55 else sv(im, _r(-120, -26, 240, 52, "#FFE9BD", 26, 4) + _p("M-90 0 H90", s="#F2C063", v=5, them='stroke-dasharray="14 10"'), 322, 800, 1)
        else: sv(im, nam("ngua", 0, 44, t, "#43A35E", True) + _c(122, -46, 30, "#FFE4A6", 5, 28) + _c(122, -46, 12, "#F2C063", 3, 11), 150, 880, 1.2); d = ImageDraw.Draw(im); muiten(d, 296, 1030, 296, 880, (67, 163, 94))
        NO(im, 590, 1190, 380, t, "chao" if t < cu else "dung", hoa=("chao", cu) if t >= cu else None, mat="vui", **(dict(vaiL=80, khuyuL=140 + 6 * math.sin(t * 7), tayL="chi", quay=-.6) if t >= cu else {})); ve_goi(im, 130, 1110, 105)
        nhan2(im, "MẸO KHỎI MUA GÌ", 350, 392, 58, "green", t, .1) if t < cu else (nhan2(im, "CUỐN KHĂN TẮM NHỎ", 350, 392, 56, "yellow", t, cu) if t < nh else (nhan2(im, "NHÉT VÔ VỎ GỐI", 350, 392, 58, "orange", t, nh) if t < du - .05 else nhan2(im, "NGAY DƯỚI CỔ", 350, 392, 62, "green", t, du - .05)))
        small_caption(im, "Nguồn: Spine-health, Torrance Memorial", 350, 474, t, .4); return im
    v = luc(1, "vặn"); sv(im, nam("sap", 4 + 3 * math.sin(t * 9) * (t > v), 0, t, net=False, mat="ngu" if t < v else "kho"), 150, 880, 1.2); d = ImageDraw.Draw(im)
    if t > v: d.arc((135, 690, 335, 890), 200, 200 + min(1, (t - v) / .3) * 250, fill=C["ink"], width=19); d.arc((139, 694, 331, 886), 202, 200 + min(1, (t - v) / .3) * 248, fill=(226, 72, 61), width=11)
    DOI(im, 590, 1200, 380, t, "dung", mat="soc" if t > v else "nghi", dau=14, vaiL=60, khuyuL=150, tayL="xoe", quay=-.6); ve_goi(im, 200, 1110, 108)
    nhan2(im, "BỚT NẰM SẤP", 350, 392, 62, "red", t, luc(1, "sấp,") - .15); small_caption(im, "Nguồn: BV Tâm Anh, Harvard Health", 350, 474, t, s1 + .2); return im

def S4(t, ss):     # khăn bung, lộ hàng, yên xe máy
    im = khung(); s1, s2 = ss[1] - .06, ss[2] - .06
    if t < s1:
        nen2(im, "phong", t + 12, .1); d_ = luc(0, "đầu") - .15; J = DOI(im, 215, 1160, 650, t, "dung", mat="buon", dau=10 + 3 * math.sin(t * 5), vaiL=40, khuyuL=-50, vaiR=48, khuyuR=140, tayR="xoe"); x, y = J["dau"]
        tu = kf(t, (0, 0), (luc(0, "bung"), 0), (d_, 1)); kh = _p("M-92 -4 Q-104 -92 -10 -104 Q92 -100 94 -4 Q60 -34 0 -32 Q-60 -34 -92 -4 Z", "#FFE4A6", 5) + _p("M-80 -40 Q0 -74 82 -38 M-58 -76 Q0 -96 62 -72", s="#F08A3C", v=8) + _p("M70 -30 Q130 -20 118 60 L90 54 Q96 10 62 -6 Z", "#FFD98A", 5)
        sv(im, kh, x + (1 - tu) * 190, y - 34 - 260 * math.sin(tu * 3.14) * (tu < 1) + (1 - tu) * 260, 1.12, (1 - tu) * 200 + 10)
        NO(im, 565, 1160, 590, t, "cam", mat="cuoi" if t > d_ else "nghi", quay=-.4, cam=om_goi(265)); nhan2(im, "KHĂN BUNG RỒI!", 350, 392, 60, "orange", t, luc(0, "bung")); return im
    nen2(im, "hem", t, .12)
    if t < s2:
        lo, me = luc(1, "lõm") - .08, luc(1, "mép") - .08; Y = 685 + 6 * math.sin(t * 2.4); tia_nhan(im, max(0, 1 - (t - s1) / .8), 360, 700, r=330, t=t); k = ease_out_back((t - s1 + .05) / .35); ve_goi(im, 350, Y, 350, 1.2 * math.sin(t * 2), k); d = ImageDraw.Draw(im)
        if t > lo: x, y = tren_goi(350, Y, 350, 385, 405); r = 1 + .06 * math.sin(t * 8); d.ellipse((x - 92 * r, y - 48 * r, x + 92 * r, y + 48 * r), outline=(255, 230, 60), width=10); nhan2(im, "LÕM CHO ĐẦU", 440, 500, 42, "yellow", t, lo)
        if t > me: x, y = tren_goi(350, Y, 350, 200, 500); d.ellipse((x - 112, y - 78, x + 112, y + 78), outline=(110, 220, 130), width=10); nhan2(im, "MÉP ĐỠ CỔ", 330, 905, 42, "green", t, me)
        DOI(im, 140, 1185, 330, t, "dung", mat="soc" if t < lo else "yeu", dau=8, vaiL=30, khuyuL=20, quay=.6); NO(im, 580, 1185, 325, t, "chao" if t < lo else "dung", hoa=("chao", lo) if t >= lo else None, mat="cuoi" if t < lo else "vui", **(dict(vaiL=80, khuyuL=145 + 5 * math.sin(t * 7), tayL="chi") if t >= lo else {}))
        nhan2(im, "GỐI CÔNG THÁI HỌC", 350, 368, 58, "red", t, s1 + .15); small_caption(im, "Ảnh thật của shop, combo 2 chiếc", 350, 440, t, s1 + .25); return im
    ye = luc(2, "yên") - .1; b = 5 * math.sin(t * 30) * (t > ye); sv(im, xe_may(), 330, 1080 + b * .5, 1.05); u = kf(t, (s2, 0), (s2 + .35, 1)); ve_goi(im, 262, 560 + 330 * u + b * .5, 168, -4)
    DOI(im, 590, 1160, 540, t, "giat" if t < ye else "goc", hoa=("giat", ye) if t >= ye else None, dau=11, mat="soc" if t < ye else "yeu"); nhan2(im, "YÊN XE HAY GỐI?", 350, 392, 60, "yellow", t, ye); return im

def S5(t, ss):     # ba bước
    im = khung(); h2 = luc(0, "Hai,") - .06; h3 = ss[1] - .06; n = 1 if t < h2 else (2 if t < h3 else 3); nen2(im, "phong", t + 16, .4)
    if n < 3:
        Y = 775; ve_goi(im, 350, Y, 380); vo = luc(0, "vô"); d = ImageDraw.Draw(im); X, Y0 = tren_goi(350, Y, 380, 395, 390); L = dau_doi(210, "nghi" if t < vo + .2 else "yeu"); y = kf(t, (.15, Y0 - 105), (vo - .2, Y0 - 105), (vo, Y0 - 118), (vo + .25, Y0 - 52), (vo + .4, Y0 - 62))
        if n == 1: d.ellipse((X - 92, Y0 - 42, X + 92, Y0 + 52), outline=(255, 230, 60), width=9)
        dan_sp(im, L, X + 20, y, 18); d = ImageDraw.Draw(im)
        if n == 2:
            x, yy = tren_goi(350, Y, 380, 200, 500); r = 1 + .05 * math.sin(t * 9); d.ellipse((x - 118 * r, yy - 80 * r, x + 118 * r, yy + 80 * r), outline=(110, 220, 130), width=11); muiten(d, 100, 1010, 160, 860, (67, 163, 94)); nhan2(im, "SÁT DƯỚI CỔ", 200, 1040, 42, "green", t, luc(0, "sát"))
    else:
        ng = luc(1, "ngang") - .05; ok = t > ng; a = kf(t, (h3, -14), (ng, -10), (ng + .25, 0)); sv(im, nam("nghieng", a, kf(t, (h3, 36), (ng, 40), (ng + .25, 62)), t, "#43A35E" if ok else "#E2483D", True, "ngu"), 150, 880, 1.1); ve_goi(im, 130, 1100, 118)
    NO(im, 595, 1215, 350, t, "dung", mat="vui" if n < 3 else ("nghi" if t < luc(1, "ngang") else "cuoi"), vaiL=85, khuyuL=142 + 5 * math.sin(t * 7), tayL="chi" if n < 3 or t < luc(1, "ngang") else "like", quay=-.6, nx=-.6)
    label(im, ("1. ĐẦU VÔ CHỖ LÕM", "2. MÉP GỐI SÁT CỔ", "3. NHỜ NGƯỜI NGÓ GIÙM")[n - 1], 350, 362, (C["blue"], C["orange"], C["green"])[n - 1], t, 54, -3, delay=(.02, h2, h3)[n - 1]); buoc(im, n); return im

def S6(t, ss):     # giới hạn
    im = khung(); nen2(im, "caphe", t, .15); m = luc(0, "Mỏi") - .08; k = luc(0, "đi") - .1; d = ImageDraw.Draw(im)
    if t < m:
        ve_goi(im, 330, 640, 260, 2 * math.sin(t * 2)); c = luc(0, "cao"); u = ease((t - c + .2) / .4); d = ImageDraw.Draw(im)
        if u > 0: d.rounded_rectangle((566, 770 - 250 * u, 622, 770), 8, fill=(255, 214, 64), outline=C["ink"], width=5); [d.line((566, 760 - q * 24, 566 + (28 if q % 2 == 0 else 16), 760 - q * 24), fill=C["ink"], width=4) for q in range(int(10 * u))]
        nhan2(im, "HỎI SHOP: CAO MẤY PHÂN?", 350, 392, 50, "yellow", t, .3); small_caption(im, MO_TA, 350, 474, t, .2)
    else: hop_khong(im, t, [("Mỏi mấy bữa hông bớt", False, m), ("Tê tay", False, luc(0, "tê") - .05)], y=520, x=350, rong=520); nhan2(im, "ĐI KHÁM NHA!", 350, 392, 64, "red", t, k); small_caption(im, "Nguồn: BV Tâm Anh", 350, 700, t, m + .3); ve_goi(im, 350, 1120, 108)
    NO(im, 560, 1165, 440, t, "dung", mat="vui", vaiL=80, khuyuL=148 + 6 * math.sin(t * 6), tayL="chi", quay=-.4); DOI(im, 180, 1165, 460, t, "dung", mat="nghi" if t < m else ("soc" if t < k else "vui"), dau=6 + 3 * math.sin(t * 4), gat=.5 * math.sin(t * 7), quay=.4, tayL="nam" if t < k else "like", vaiL=15 if t < k else 60, khuyuL=5 if t < k else 150); return im

def S7(t, ss):     # cú lật: tiền nhà
    im = khung(); s1 = ss[1] - .06; k = kf(t, (s1, 0), (luc(1, "Sài"), -3), (luc(1, "nghiêng") + .1, -13)); nen2(im, "phong", t + 20, .05, k); dg = luc(0, "đóng") - .1; a = kf(t, (s1, 0), (s1 + .5, 27))
    DOI(im, 205, 1155, 650, t, "cam" if t < dg else ("giat" if t < s1 else "dung"), hoa=(("cam", dg) if t < s1 else ("giat", s1)) if t >= dg else None, mat="vui" if t < dg else ("soc" if t < s1 else "met"), dau=a, than=a * .3, hx=a * .5, cam=om_goi(270) if t < dg else None, **(dict(vaiR=66, khuyuR=158, tayR="xoe", vaiL=30, khuyuL=-20) if t >= s1 else {})); ve_goi(im, 385, 1140, 112) if t >= dg else None
    J = NO(im, 575, 1155, 590, t, "dung", mat="vui" if t < dg else ("cuoi" if t < s1 else "gian"), vaiL=45, khuyuL=95 + 5 * math.sin(t * 8), tayL="xoe" if t < s1 else "nam", quay=-.5, nx=-.7)
    if t > dg: x, y = J["tay"][0]; dan_sp(im, giay_tien_nha(), x - 14, y - 74, 6 - 4 * math.sin(t * 9), ease_out_back((t - dg) / .25))
    nhan2(im, "MẤY BỮA SAU...", 350, 392, 56, "blue", t, .05) if t < dg else (nhan2(im, "TỚI TIỀN NHÀ!", 350, 392, 62, "red", t, dg) if t < s1 else nhan2(im, "NGHIÊNG NỮA HẢ???", 350, 392, 60, "yellow", t, luc(1, "nghiêng"))); return im

def S8(t, ss):     # chốt đơn
    im = khung(); c = luc(0, "Combo") - .08; k = -8 * math.sin(min(1, t / 2.2) * math.pi) if t < 2.2 else 0; nen2(im, "bensong", t, 0, k)
    ve_goi(im, 215, 590 + 6 * math.sin(t * 3), 215, -3, ease_out_back((t + .1) / .3)); ve_goi(im, 490, 620 + 6 * math.sin(t * 3 + 2), 215, 3, ease_out_back((t + (.1 if t > c else -9)) / .3) if t < c else ease_out_back((t - c) / .3 + .05))
    DOI(im, 185, 1165, 460, t, "dung" if t < c else "nhun", hoa=("dung", c) if t >= c else None, mat="vui", dau=22 * (t < c) + 5 * math.sin(t * 5), **({} if t >= c else dict(vaiL=60, khuyuL=150, tayL="like"))); NO(im, 535, 1165, 440, t, "chao" if t < c else "nhun", hoa=("chao", c) if t >= c else None, mat="cuoi")
    nhan2(im, "GỬI ĐỨA HAY NGHIÊNG!", 350, 372, 54, "yellow", t, .1) if t < c else nhan2(im, "COMBO 2 CÁI Ở GIỎ HÀNG", 350, 372, 50, "red", t, c); small_caption(im, "Quảng cáo, ảnh thật của shop", 350, 446, t, .3); d = ImageDraw.Draw(im); arrow_down(d, 360, 1085, t) if t > c else None; return im
SC = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
if __name__ == "__main__": run()
