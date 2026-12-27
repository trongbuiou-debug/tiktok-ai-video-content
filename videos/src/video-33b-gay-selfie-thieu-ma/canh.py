"""Gậy selfie: "Nhà này thiếu một người". Cả phim nằm trong cuốn album giấy; người thiếu là má, vì má cầm máy."""
import os
NGHI = {(0, "cuoi"): .2, (1, "cuoi"): .3, (2, "cuoi"): .5, (3, 1): .05, (3, "cuoi"): .35, (4, "cuoi"): .45, (5, "cuoi"): .5, (6, "cuoi"): .4, (7, "cuoi"): .3, (8, 1): .45, (8, "cuoi"): .4, (9, "cuoi"): .7}
exec(open(os.environ.get("DAU_PHIM", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/dau_phim.py"), encoding="utf-8").read())
CHUYEN.update({2: ("chui", 470, 960), 4: ("pha", lat_trang, .2, .3), 5: ("pha", lat_trang, .2, .34), 7: ("pha", lambda A, B, p: xe_doi(A, B, p), .02, .5), 9: ("pha", lambda A, B, p: loe(A, B, p), .1, .3)})
# ---------- giấy album ----------
def giay(c, mau="#B98B5E", x=0): dan(c, hat("g" + mau, mau, do=11), 540, 960, 2.2)
@lru_cache(None)
def _soc(): return lop_svg("".join(p_(f"M{x} -20 V2300", s="#A67A4F", v=3) for x in range(0, 1400, 46)), 1400, 2300, 0, 0, k=1)
@lru_cache(None)
def bang_keo(m1="#F7A6B4", m2="#FFFFFF", w=170): return lop_svg(f'<g opacity=".86">' + p_(f"M4 6 L10 14 L4 22 L10 30 L4 38 L10 46 H{w} L{w-6} 38 L{w} 30 L{w-6} 22 L{w} 14 L{w-6} 6 Z", m1, 0) + "".join(c_(x, 14 + 22 * (i % 2), 5, m2, 0) for i, x in enumerate(range(24, w - 10, 22))) + "</g>", w + 6, 52, .5, 0)
def tay_viet(c, s, x, y, co=64, mau="#FFF6E4", k=1.0, rot=0.0): chu(c, s, x, y, co, mau, k, rot)
# ---------- má ----------
def ma(c, x, y, cao, t, dang="may", mat="cuoi", noi=0.0, mui=1.0, chop=0.0, bong=True):
    """Má: búi tóc, đồ bộ bông. x, y: chân. dang: may (cầm điện thoại trước ngực), vay (giơ một tay), bam (cầm nút bấm), om (dang hai tay)."""
    A, AD, DA, TOC = "#B58AD9", "#8E63B8", "#FFDCC2", "#3B3335"; g = 5 * math.sin(t * 5)
    b = p_("M-62 -160 L-70 -30 H-10 L0 -120 L10 -30 H70 L62 -160 Z", A) + r_(-86, -34, 78, 32, "#E36A7A", 16) + r_(8, -34, 78, 32, "#E36A7A", 16)
    b += p_("M-96 -392 C-128 -300 -122 -200 -112 -128 H112 C122 -200 128 -300 96 -392 Z", A)
    b += "".join(g_("".join(c_(9 * math.cos(q * 1.257), 9 * math.sin(q * 1.257), 7, "#FFF2F7", 0) for q in range(5)) + c_(0, 0, 5, VANG, 0), f"translate({X} {Y})") for X, Y in ((-60, -300), (12, -330), (62, -260), (-20, -240), (-74, -200), (38, -180), (0, -150), (76, -340), (-46, -66), (46, -74)))
    b += p_("M-34 -396 Q0 -352 34 -396", s=AD, v=10)
    # đầu
    h = c_(0, -742, 62, TOC) + p_("M-30 -772 Q0 -792 32 -768 M-40 -740 Q0 -762 42 -738", s="#6A5A5C", v=5) + c_(0, -556, 196, TOC, 7, 186) + c_(-166, -520, 28, DA) + c_(166, -520, 28, DA) + p_("M-160 -560 C-168 -430 -110 -372 0 -370 C110 -372 168 -430 160 -560 C120 -640 60 -676 10 -684 C-60 -670 -130 -630 -160 -560 Z", DA)
    h += p_("M-172 -540 C-160 -650 -70 -700 14 -690 C-30 -640 -110 -600 -172 -540 Z", TOC, 5) + p_("M172 -540 C164 -640 90 -700 6 -692 C50 -640 116 -600 172 -540 Z", TOC, 5) + p_("M-120 -640 Q-70 -676 -20 -684", s="#6A5A5C", v=5) + c_(-104, -446, 28, "#FFB3A8", 0, 17) + c_(104, -446, 28, "#FFB3A8", 0, 17)
    for s in (-1, 1):
        if mat == "cuoi" or chop > .5: h += p_(f"M{s*68-34} -500 q34 -42 68 0", s=MUC, v=9)
        else: h += c_(s * 68, -506, 26, "#FFFFFF", 6, 32) + c_(s * 68 + 3, -500, 16, MUC, 0, 20) + c_(s * 68 - 3, -508, 6, "#FFFFFF", 0)
        h += p_(f"M{s*68-30} {-566 + (6 if mat == 'buon' and s < 0 else 0)} q30 -18 60 {4 if mat != 'buon' else 6}", s=TOC, v=8)
    h += p_(f"M-46 -430 Q0 {-418+30*noi} 46 -430 Q{40} {-394+36*noi} 0 {-388+40*noi} Q-40 {-394+36*noi} -46 -430 Z", "#A33A46", 6) if (mat == "cuoi" or noi > .15) else p_("M-30 -412 Q0 -424 30 -408", s=MUC, v=7)
    mu = p_("M-9 -462 q9 12 20 0", s=MUC, v=6) if mui < 1.15 else c_(0, -466, 17 * mui, "#F28B7D" if mui > 1.7 else "#FFC3A6", 6, 15 * mui) + c_(-6 * mui, -472 - 2 * mui, 4 * mui, "#FFFFFF", 0)
    tay = lambda x0, y0, x1, y1, x2, y2: p_(f"M{x0} {y0} Q{x1} {y1} {x2} {y2}", s=MUC, v=60) + p_(f"M{x0} {y0} Q{x1} {y1} {x2} {y2}", s=A, v=46) + c_(x2, y2, 25, DA, 6)
    if dang == "may": cu = tay(-96, -350, -170, -240, -70, -236) + tay(96, -350, 170, -240, 70, -236) + r_(-52, -316, 104, 170, "#2B2F45", 16) + c_(-26, -290, 13, "#8CA0C0", 5) + c_(4, -290, 9, "#8CA0C0", 4)
    elif dang == "vay": cu = tay(-96, -350, -160, -250, -110, -170) + tay(96, -350, 200, -400, 208 + g, -520)
    elif dang == "bam": cu = tay(-96, -350, -170, -250, -80, -220) + r_(-104, -286, 40, 74, "#26262E", 12, 5) + c_(-84, -262, 9, DO, 3) + tay(96, -350, 200, -400, 208 + g, -520)
    else: cu = tay(-96, -350, -210, -300, -236, -350 + g) + tay(96, -350, 210, -300, 236, -350 - g)
    c.save(); c.translate(x, y); c.scale(cao / 800, cao / 800); f = lambda q: (sv(q, b, bong=False), q.save(), q.rotate(1.6 * math.sin(t * 2.4), 0, -380), sv(q, h + mu, bong=False), q.restore(), sv(q, cu, bong=False)); co_bong(c, f) if bong else f(c); c.restore()
def bong_ma(c, x, y, k, a=120):                                       # cái bóng người chụp đổ trên sân
    c.save(); c.translate(x, y); c.scale(k, k * .62); q = skia.Paint(AntiAlias=True, Color=skia.Color(40, 26, 50, a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7)); p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(-150, -640, 150, -350)); o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(-48, -740, 48, -630)); p = skia.Op(p, o, skia.PathOp.kUnion_PathOp)
    o = skia.Path(); o.moveTo(-170, 60); o.lineTo(-130, -370); o.lineTo(130, -370); o.lineTo(170, 60); o.close(); p = skia.Op(p, o, skia.PathOp.kUnion_PathOp)
    for s in (-1, 1): o = skia.Path(); o.moveTo(s * 110, -350); o.lineTo(s * 250, -470); o.lineTo(s * 180, -640); o.lineTo(s * 225, -650); o.lineTo(s * 300, -460); o.lineTo(s * 120, -260); o.close(); p = skia.Op(p, o, skia.PathOp.kUnion_PathOp)
    c.drawPath(p, q); c.restore()
# ---------- ảnh trong album ----------
NEN_ = ("benthanh", "bensong", "comtam"); TU = (("len_troi", "xoe_phai"), ("tay_hong", "len_phai"), ("xoe", "chi_trai"), ("len_phai", "len_troi"), ("om", "tay_hong"), ("chi_phai", "xoe"))
def _canh_hinh(q, i, co_ma=False, bong=True, trong=False):            # khung vẽ 560x560
    q.save(); q.clipRect(skia.Rect.MakeWH(560, 560)); q.save(); q.scale(.62, .62); q.translate(-88 + 40 * math.sin(i * 2), -560); ve_nen(q, NEN_[i % 3], mo=3.0, dat=1290); q.restore()
    q.drawRect(skia.Rect.MakeLTRB(0, 452, 560, 560), skia.Paint(Color4f=_c4(("#E9C99A", "#D9B8A0", "#CFC6A8")[i % 3]))); a, b = TU[i % 6]
    if bong: bong_ma(q, 285 + 26 * math.sin(i * 1.7), 610, .40, 120)
    if co_ma: ma(q, 280, 540, 420, .3, "om", bong=False); nv(q, "T", 122, 552, 420, i * .37, a, mat="cuoi", bong=False, noi=0, vien_bong=False); nv(q, "G", 446, 552, 400, i * .37, b, mat="cuoi", bong=False, noi=0, vien_bong=False)
    else: nv(q, "T", 165, 540, 420, i * .37, a, mat="cuoi", bong=False, noi=0, vien_bong=False); nv(q, "G", 400, 542, 400, i * .37, b, mat="cuoi" if i % 4 else "vui", bong=False, noi=0, vien_bong=False)
    q.restore()
def hinh(i, co_ma=False, bong=True):
    def f(q):
        q.drawRect(skia.Rect.MakeWH(640, 740), skia.Paint(Color4f=_c4("#FFFDF6"))); q.save(); q.translate(40, 40); _canh_hinh(q, i, co_ma, bong); q.restore(); q.drawRect(skia.Rect.MakeXYWH(40, 40, 560, 560), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color4f=_c4("#00000", .2) if False else skia.Color4f(0, 0, 0, .25))); chu(q, f"Tết {2015+i}" if i < 12 else "Tết này, ĐỦ!", 320, 668, 62, "#5A3B2B")
    return ve_lop(("hinh", i, co_ma, bong), 640, 740, f, k=1.6, bong=1.0)
CHO = [(200 + 340 * (i % 3), 560 + 372 * (i // 3), ((i * 7) % 5 - 2) * 2.2) for i in range(12)]
def trang_album(c, t, tron=0.0, dau_=None, bo=None):
    giay(c); dan(c, _soc(), 540, 960, 1, mo=.35)
    for i, (x, y, g) in enumerate(CHO):
        if i == bo: continue
        dan(c, hinh(i), x, y, .50, g); dan(c, bang_keo(("#F7A6B4", "#8FD3C8", "#FFD36B")[i % 3]), x, y - 182, .62, g + 6 * (-1) ** i)
def S0(c, t):                       # áp sát mặt trong hình, giật lùi ra thấy cả trang mười hai tấm
    a = luc(0, "mười") - .12; b = luc(0, "thiếu") - .08; x0, y0 = CHO[4][:2]; z = kf(t, (0, 4.6), (a, 4.3, em), (a + .34, 1.0), (b, 1.02, em), (9, 1.06, em)); f = kf(t, (0, 1), (a, 1), (a + .34, 0)); m = May(c, z, 540 + (x0 - 40 - 540) * f, 960 + (y0 - 36 - 960) * f, kf(t, (0, -5), (a, -4), (a + .34, 0)), lac(t, b, .3, 9))
    with m.lop(1):
        trang_album(c, t)
        for i, (x, y, g) in enumerate(CHO):
            t0 = b + .05 * i
            if t > t0: k = nay((t - t0) / .25, 2.2); sv(c, c_(0, 0, 52, DO, 7), x, y - 20, k); chu(c, "?", x, y - 18, 84, "#FFFFFF", k)
    if a + .1 < t < b: dan_nhan(c, t, a + .1, 470, 500, "12 TẤM HÌNH TẾT", mau=VANG, chu=MUC, co=92, den=b)
    dan_nhan(c, t, b + .1, 470, 500, "THIẾU 1 NGƯỜI!", mau=DO, co=106); toi_goc(c, .6)
def kinh_lup(c, x, y, R, ve):
    c.save(); p = skia.Path(); p.addCircle(x, y, R); c.clipPath(p, doAntiAlias=True); ve(c); c.drawCircle(x, y, R, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(x - R, y - R), skia.Point(x + R, y + R)], [skia.Color(255, 255, 255, 90), skia.Color(255, 255, 255, 0)]))); c.restore()
    sv(c, p_(f"M{R*.72} {R*.72} L{R*1.5} {R*1.5}", s=MUC, v=74) + p_(f"M{R*.76} {R*.76} L{R*1.48} {R*1.48}", s="#8A4F2B", v=56) + f'<circle r="{R}" fill="none" stroke="{MUC}" stroke-width="42"/><circle r="{R}" fill="none" stroke="#D9A441" stroke-width="26"/>', x, y)
def S1(c, t):                       # kính lúp trượt qua ba tấm, soi cái bóng dưới sân
    b = luc(0, "Tấm") - .1; e = luc(0, "bóng") - .1; x = kf(t, (0, 1300), (.4, 330), (b, 330), (b + .4, 470, em), (b + .9, 640, em), (e, 470, em)); y = kf(t, (0, 1700), (.4, 1010), (9, 1010)); R = 300 + 60 * em((t - e) / .3)
    def nen_(q, z, xx, yy): q.save(); q.translate(xx, yy); q.scale(z, z); q.translate(-xx - 10 * (z > 1), -yy - 80 * (z > 1)); giay(q); [dan(q, hinh(i), X, Y, .98, g) for i, X, Y, g in ((3, 110, 560, -5), (1, 860, 600, 4), (5, 130, 1330, 4), (7, 840, 1330, -4))]; dan(q, hinh(4), 480, 930, 1.12, -1.5); dan(q, bang_keo(), 480, 530, 1.3, -3); q.restore()
    m = May(c, kf(t, (0, 1.12), (.5, 1.0), (9, 1.05, em)))
    with m.lop(1): nen_(c, 1, 0, 0); toi(c, .25 * em(t / .4), "#3A2416")
    with m.lop(1): kinh_lup(c, x, y + 60, R, lambda q: nen_(q, 1.9, x, y + 60))
    if t > e: vong_song(c, t, e, 470, 1090, 230, DO, 16, .6); mui_ten(c, 850, 620, 640, 860, DO, 26)
    dan_nhan(c, t, e, 470, 520, "AI ĐÂY?", mau=DO, co=110); toi_goc(c, .7)
def san(c, m, i=0, dat=1500, mo=5):
    with m.lop(.5): c.save(); c.translate(540, 960); c.scale(1.25, 1.25); c.translate(-540, -960); ve_nen(c, NEN_[i], mo=mo, dat=1420); c.restore()
def S2(c, t):                       # vô trong tấm hình: bóng dài dưới chân, rồi quay máy lại thấy má
    b = luc(1, 0) - .06; k = luc(1, "nên") - .08; g = gio(2, 1, "hình") - .1
    if t < b:
        m = May(c, kf(t, (0, 1.25), (.3, 1.05), (b, 1.12, em)), 540, 1120); san(c, m)
        with m.lop(1): sv(c, r_(-600, 1330, 2300, 1200, "#E9C99A", 0, 0) + p_("M-600 1330 H1700", s="#C99E63", v=6), bong=False); bong_ma(c, 480, 2060, 1.35, 150); nv(c, "T", 260, 1420, 760, t, "gay_co", mat="soc", ny=1.8); nv(c, "G", 720, 1420, 730, t, "xoe", mat="soc", ny=1.8)
        toi_goc(c, .5); return
    u = t - b; L = lac(t, b, .2, 8); m = May(c, kf(t, (b, 1.3), (b + .3, 1.0), (k, 1.05, em), (k + .5, 1.0, em), (9, .98)), 540, 960, 0, L)
    with m.lop(.5): nen_mau(c, t, "#FFE9BE", "#F2A65A", .8, 540, 760)
    with m.lop(.8): [dan(c, _hoa_mai(), x, y, s, 8 * math.sin(t + x)) for x, y, s in ((40, 520, 1.0), (1000, 470, 1.2), (980, 900, .8), (20, 1000, .7))]
    with m.lop(1): ma(c, 480, 1700, 1120, t, "may", "cuoi" if t < k else "buon", chop=_chop(t, .4))
    if t < k: dan_nhan(c, t, b + .08, 480, 500, "LÀ MÁ!", mau="#8E63B8", co=130, den=k)
    else:
        q = em((t - k) / .35); c.drawRect(skia.Rect.MakeWH(1080, 1920), skia.Paint(Color=skia.Color(20, 14, 26, int(150 * q))))
        w = 760; X, Y = 480 - w / 2, 560; c.save(); c.translate(0, 700 * (1 - ra((t - k) / .4))); dan(c, hinh(6, bong=True), 480, 1000, 1.1, -2); nq = c; x0, y0, z0 = 480, 880, 1.0
        a = nay((t - g + .5) / .35); p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(480 - 74, 756, 148, 150)); p.addOval(skia.Rect.MakeXYWH(480 - 26, 706, 52, 50)); p.addRoundRect(skia.Rect.MakeXYWH(480 - 80, 912, 160, 260), 50, 50)
        c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, int(225 * min(1, a))))); c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=9, Color4f=_c4(DO, min(1, a)), PathEffect=skia.DashPathEffect.Make([24, 16], t * 40))); c.restore()
        dan_nhan(c, t, k + .3, 480, 480, "MÁ KHÔNG CÓ TRONG HÌNH", mau="#8E63B8", co=66)
    loe_trang(c, 1 - u / .3); toi_goc(c, .5)
@lru_cache(None)
def _hoa_mai(): return lop_svg("".join(g_(p_("M0 0 C-50 -40 -44 -100 0 -112 C44 -100 50 -40 0 0 Z", "#FFD84A"), f"translate(130 130) rotate({a})") for a in range(0, 360, 72)) + c_(130, 130, 26, "#E8842C") + "".join(c_(130 + 44 * math.cos(a), 130 + 44 * math.sin(a), 6, DO, 3) for a in (0, 1.05, 2.1, 3.1, 4.2, 5.2)), 260, 260)
def khung_may(c, t, rec=True):                                        # khung ngắm máy ảnh
    for x, y, a, b in ((90, 480, 1, 1), (870, 480, -1, 1), (90, 1430, 1, -1), (870, 1430, -1, -1)): sv(c, p_(f"M0 {b*110} V0 H{a*110}", s="#FFFFFF", v=13), x, y, bong=False)
    if rec: sv(c, c_(0, 0, 18, DO, 0) if t % 1 < .6 else "", 140, 540, bong=False)
def S3(c, t):                       # màn hình selfie: tay quá ngắn, mũi phình
    b = luc(1, 0) - .05; n = luc(1, "mũi") - .05; o = luc(1, "chua") - .05; z = kf(t, (0, 1.2), (.3, 1.0), (b, 1.02, em), (b + .22, 1.35), (n, 1.4, em), (o + .2, 1.62), (9, 1.68, em)); m = May(c, z, 480 + 60 / z, kf(t, (0, 1000), (b, 1000), (b + .22, 940), (9, 930)), 0, lac(t, o, .4, 14))
    with m.lop(.5): full(c, "#BFE6F2"); quang(c, 480, 500, 900, "#FFFFFF", .5); [sv(c, c_(0, 0, 70, "#FFFFFF", 0) + c_(80, 14, 56, "#FFFFFF", 0) + c_(-80, 16, 52, "#FFFFFF", 0), x + 14 * math.sin(t + x), y, 1.2, bong=False) for x, y in ((120, 560), (840, 480), (900, 900))]
    with m.lop(.8):
        nv(c, "T", 130, 1580, 560, t, "len_troi", mat="cuoi"); nv(c, "G", 850, 1580, 540, t, "xoe_trai", mat="cuoi") if t < b else None
    with m.lop(1):
        mu = 1 if t < b + .1 else 1 + .9 * em((t - b - .1) / .5) if t < n else 1.9 + 1.7 * nay((t - n) / .4, 2.6) + .1 * math.sin(t * 9)
        c.save(); c.translate(480, 1010); k = kf(t, (0, 1), (b, 1), (b + .22, 1.18)); c.scale(k, k * 1.0); c.translate(-480, -1010); ma(c, 480, 2050, 1500, t, "vay" if t < b else "vay", "cuoi" if t < b else "mo", mui=mu, chop=0 if t > n else _chop(t, .4)); c.restore()
        if t > b: sv(c, p_("M0 0 C-60 -130 -240 -260 -420 -300", s=MUC, v=190) + p_("M0 0 C-60 -130 -240 -260 -420 -300", s="#B58AD9", v=170), 1120, 1960)
    khung_may(c, t); dan_nhan(c, t, .15, 480, 500, "TAY NGẮN QUÁ!", mau="#5C6BC0", co=84, den=n) if t > b else None; dan_nhan(c, t, n + .05, 480, 500, "MŨI CÀ CHUA", mau=DO, co=100); toi_goc(c, .4)
def S4(c, t):                       # vở ô li: máy lùi xa dần, mũi nhỏ lại
    a = luc(0, "ba") - .1; pc = gio(4, 0, "ba", 2) - .15; l = luc(0, "Lùi") - .1; h = luc(0, "hết") - .1; q = em((t - l) / .7); m = May(c, kf(t, (0, 1.06), (9, 1.0, em)))
    with m.lop(1):
        full(c, "#FFFDF2"); [sv(c, p_("".join(f"M{x} -200 V2200 " for x in range(-240, 1400, 60)) + "".join(f"M-300 {y} H1500 " for y in range(-180, 2200, 60)), s="#CFE3EE", v=3), bong=False)]; sv(c, p_("M70 -200 V2200", s="#F3A3A9", v=5), bong=False)
        mu = 3.3 - 2.3 * q; c.save(); c.translate(0, 0); ma(c, 285, 1760, 1050, t, "om", "mo" if t < l else "cuoi", mui=mu, chop=_chop(t, .2)); c.restore()
        X = 640 + 250 * q; D = 1330 - 240 * q; k_ = .62 - .20 * q; yM = 905
        dan(c, dien_thoai("#BFE3EA", c_(60, 62, 20, "#10131F", 5) + c_(110, 62, 14, "#10131F", 5)), X, yM + 40, k_ * 1.6, -8 + 8 * q)
        sv(c, p_(f"M{X-120+70*q} {yM} L330 {yM-190} M{X-120+70*q} {yM} L330 {yM+170}", s="#5C6BC0", v=7, them='stroke-dasharray="20 16"'), bong=False)
        y = 1240; x1 = 640 + 240 * q; sv(c, p_(f"M330 {y-28} V{y+28} M{x1} {y-28} V{y+28} M330 {y} H{x1}", s=DO, v=12), bong=False)
    if t > a: dan_nhan(c, t, a, 600, 1330, "30 CM", mau=DO, co=88, den=l + .25)
    dan_nhan(c, t, l + .3, 600, 1330, "1,5 MÉT", mau=XANH, co=92)
    if t > pc: dan_nhan(c, t, pc, 480, 510, "MŨI TO HƠN 30%", mau=DO, co=92, den=h)
    dan_nhan(c, t, h, 480, 510, "MŨI BÌNH THƯỜNG!", mau=XANH, co=84); dan(c, dong_nho("Nghiên cứu trên JAMA Facial Plastic Surgery, 2018", 26), 480, 1436, em((t - pc) / .2)); toi_goc(c, .3)
def gay(c, x, y, cao, rot=0.0, k=1.0, neo=(.5, 1)): a = anh_that("33"); dan(c, a, x, y, cao / a.h * k, rot, neo=neo)
def S5(c, t):                       # sách dựng: gậy bật lên từ gáy sách, thước dây kéo theo
    a = .12; g = luc(0, "mét") - .1; h = luc(0, "gậy") - .15; q = nay((t - a) / .5, 1.5); L = lac(t, a + .2, .3, 9); m = May(c, kf(t, (0, 1.0), (h, 1.03, em), (h + .2, 1.1), (9, 1.14, em)), 540, 960, 0, L)
    with m.lop(1):
        giay(c, "#C6A27A"); sv(c, p_("M-60 1230 Q250 1150 490 1230 L490 1640 Q250 1560 -60 1640 Z", "#FFF9EA") + p_("M490 1230 Q730 1150 1040 1230 L1040 1640 Q730 1560 490 1640 Z", "#FFF3DA") + p_("M490 1230 V1640", s="#C9A77A", v=8)); 
        for s, mm, d in ((-1, "#8FD3C8", 0), (1, "#F7A6B4", .08), (-1, "#FFD36B", .14), (1, "#B58AD9", .2)):
            k = nay((t - a - d) / .45, 1.4); sv(c, p_(f"M0 0 Q{s*70} -240 {s*(170+500*d)} -300 Q{s*(150+500*d)} -110 0 0 Z", mm), 490, 1400, k)
        if q > .02: tia_ = 0; c.save(); c.translate(490, 1440); c.scale(1, max(.02, q)); bong_san(c, 0, -20, 230, 34, .8); gay(c, 0, 0, 1010); c.restore()
        if t > g:
            k = ra((t - g) / .45); H = 960 * k; sv(c, r_(-34, -H, 68, H, VANG, 8) + "".join(p_(f"M-28 {-y} H{6 if int(y/24)%5 else 22}", s=MUC, v=5) for y in np.arange(24, H - 6, 24)), 800, 1420); dan(c, _hop_thuoc(), 800, 1440, .8)
        lap_lanh(c, t, ((210, 620, 1.0), (730, 560, .8), (250, 1010, .9), (640, 900, .7)) if t > h else ())
    giay_mau(c, t, h, 490, 1000, 40, .9); dan_nhan(c, t, h, 330, 1500 - 60, "GẬY 3 CHÂN", mau=DO, co=92); dan_nhan(c, t, g + .15, 770, 520, "1M70", mau=VANG, chu=MUC, co=92); dan(c, dong_nho("Ảnh thật của shop", 28), 250, 500, em((t - h) / .2)); toi_goc(c, .5)
@lru_cache(None)
def _hop_thuoc(): return lop_svg(r_(10, 10, 180, 150, "#F0525A", 40) + c_(100, 85, 44, "#FFFFFF", 7) + c_(100, 85, 14, MUC, 0), 200, 170)
@lru_cache(None)
def _the(m): return lop_svg(r_(8, 8, 284, 700, "#FFFDF6", 12, 6) + r_(26, 26, 248, 560, m, 6, 0), 300, 716)
def S6(c, t):                       # ba thẻ dán bằng băng keo, rồi má tự bấm từ trong hình
    a, b, d = luc(0, "Bung") - .1, luc(0, "kẹp") - .1, luc(0, "kéo") - .1; n = luc(0, "Nút") - .12; r = luc(0, "bấm", 6) if False else gio(6, 0, "bấm", 2) - .05
    if t < n:
        m = May(c, 1 + .012 * t)
        with m.lop(1):
            giay(c, "#7FB7A8")
            for i, (t0, mm, s) in enumerate(((a, "#FFE9BE", "BUNG CHÂN"), (b, "#FBD0D6", "KẸP MÁY"), (d, "#CFE3F7", "KÉO LÊN"))):
                x = 178 + 302 * i; u = t - t0
                if u < 0: continue
                y, _q = rot_nay(t, t0, -1500, .26); y += 960; rot = (-3, 2, -2)[i]; c.save(); c.translate(x, y); c.rotate(rot); dan(c, _the(mm), 0, 0); c.save(); c.clipRect(skia.Rect.MakeLTRB(-124, -332, 124, 226))
                A = anh_that("33")
                if i == 0:
                    e = em((u - .25) / .4); [sv(c, p_(f"M0 0 L{s_*150*e} {150-30*e}", s="#2A2320", v=20) + p_(f"M0 0 L{s_*150*e} {150-30*e}", s="#6B5344", v=8), 0, 40) for s_ in (-1, 0, 1)]; dan(c, anh_that("33b"), 0, 60, 460 / anh_that("33b").h, neo=(.5, 1))
                elif i == 1: dan(c, A, 0, 40 + 1500 * (1 - .0) * 0 + 740, 1500 / A.h, neo=(.40, .62)) if False else (c.save(), c.translate(30, 0), dan(c, A, 0, 230, 1650 / A.h, neo=(.42, .27)), c.restore())
                else: e = ra((u - .25) / .5); H = 330 + 190 * e; dan(c, A, 0, 216, H / A.h, neo=(.5, 1)); mui_ten(c, 92, 120, 92, 120 - 260 * max(.15, e), DO, 16)
                c.restore(); chu(c, s, 0, 290, 46, MUC); dan(c, bang_keo(("#F7A6B4", "#FFD36B", "#B58AD9")[i]), 0, -350, .9, -6); c.restore(); k = nay((u - .2) / .25); dan(c, _so(i + 1), x - 104, y - 330, k)
        toi_goc(c, .4); return
    u = t - n; m = May(c, kf(t, (n, 1.25), (n + .3, 1.0), (r, 1.03, em), (r + .15, 1.08)), 540, 1000, 0, lac(t, r, .2, 7)); san(c, m, 1, mo=6)
    with m.lop(1):
        sv(c, r_(-600, 1440, 2300, 900, "#D9B8A0", 0, 0) + p_("M-600 1440 H1700", s="#B98F74", v=6), bong=False); ma(c, 640, 1620, 900, t, "bam", "cuoi"); nv(c, "T", 380, 1600, 560, t, "len_troi", mat="cuoi"); nv(c, "G", 890, 1600, 540, t, "len_troi", mat="cuoi"); gay(c, 150, 1700, 1130)
        if t > r: [vong_song(c, t, r + .12 * j, 545, 1370, 120 + 60 * j, "#FFFFFF", 14, .6) for j in range(3)]; tia_s = 0; quang(c, 215, 640, 420 * tat(t, r + .25, .5) + 1, "#FFFFFF", 1)
    dan_nhan(c, t, n + .15, 480, 500, "NÚT BẤM THÁO RỜI", mau="#8E63B8", co=80); loe_trang(c, .9 * tat(t, r + .3, .35)); toi_goc(c, .4)
@lru_cache(None)
def _so(i): return ve_lop(("so", i), 110, 110, lambda q: (sv(q, c_(55, 55, 46, DO), bong=False), chu(q, str(i), 55, 58, 66, "#FFFFFF")))
def S7(c, t):                       # gió thổi, gậy lung lay
    a = luc(0, "lung") - .1; p = luc(0, "phẳng") - .15; g = luc(0, "né") - .1; m = May(c, kf(t, (0, 1.1), (.3, 1.0), (9, 1.04, em)))
    with m.lop(.6): full(c, "#BFD9E8"); quang(c, 500, 500, 900, "#FFFFFF", .5); [sv(c, p_("M-120 0 Q-60 -40 0 0 T120 0", s="#FFFFFF", v=14), (x + 520 * t) % 1500 - 200, y, 1.3, bong=False) for x, y in ((0, 560), (500, 760), (900, 980), (300, 1150))]
    with m.lop(1):
        ph = em((t - p) / .3); y0 = 1440; sv(c, p_(f"M-300 {y0+90*(1-ph)} Q100 {y0-90*(1-ph)} 480 {y0} T1400 {y0-60*(1-ph)} V2300 H-300 Z", "#9CC47A" if ph < .5 else "#D9B8A0"), bong=False)
        r_ot = (13 * math.sin(t * 9) * em((t - a + .6) / .5) + 8 * (1 - ph)) * (1 - ph) + .8 * math.sin(t * 3); gay(c, 480, y0 + 40, 990, r_ot)
        for i in range(9): u = (t * .8 + i * .137) % 1; dan(c, _la(i % 2), -150 + 1400 * u, 560 + (i * 173) % 800 + 60 * math.sin(u * 9 + i), .8, 400 * u + i * 40) if t < g + .5 else None
        if t > g: k = ra((t - g) / .3); sv(c, r_(-26, -760, 52, 760, "#C98B57", 10) + r_(-230, -760, 460, 480, "#F2C48D", 24), -10 + 80 * k - 60, y0 + 20, k)
    dan_nhan(c, t, a, 480, 520, "KÉO HẾT CỠ: DỄ LUNG LAY", mau=DO, co=62, den=p); dan_nhan(c, t, p, 480, 520, "DỰNG CHỖ PHẲNG", mau=XANH, co=88, den=9); toi_goc(c, .4)
@lru_cache(None)
def _la(i): return lop_svg(p_("M10 60 Q40 0 110 10 Q90 80 10 60 Z", ("#E8842C", "#D9A441")[i], 5) + p_("M14 58 Q60 40 100 16", s=MUC, v=4), 120, 80)
def S8(c, t):                       # đếm, chớp, tấm hình có đủ má
    N = [gio(8, 0, w) - .06 for w in ("Một", "hai", "ba", "cười")]; f = N[3] + .28; b = luc(1, 0) - .1
    if t < f:
        m = May(c, 1.02 + .05 * em(t / 2), 540, 1000); san(c, m, 1, mo=5)
        with m.lop(1): sv(c, r_(-600, 1440, 2300, 900, "#D9B8A0", 0, 0), bong=False); ma(c, 480, 1640, 940, t, "om", "cuoi"); nv(c, "T", 190, 1660, 800, t, "xoe_trai" if t > N[3] else "tay_hong", ("tay_hong", N[3]), mat="cuoi"); nv(c, "G", 790, 1660, 770, t, "xoe_phai" if t > N[3] else "tay_hong", ("tay_hong", N[3]), mat="cuoi")
        khung_may(c, t)
        for i in range(3):
            if N[i] <= t < N[i + 1]: k = nay((t - N[i]) / .2, 2.4); dan(c, chu_to(str(3 - i), VANG, 330, 20), 480, 590, .8 * k, mo=1 - .5 * vo((t - N[i]) / (N[i + 1] - N[i])))
        if t > N[3]: no_sao(c, t, N[3], 480, 640, "CƯỜI!", DO, 150)
        loe_trang(c, vo((t - f + .14) / .14)); return
    u = t - f; m = May(c, kf(t, (f, 1.0), (9, 1.05, em)))
    with m.lop(1): giay(c); dan(c, _soc(), 540, 960, 1, mo=.35); [dan(c, hinh(i), x, y, .7, g) for i, x, y, g in ((8, 60, 620, -8), (9, 950, 580, 7), (10, 40, 1400, 6), (11, 960, 1420, -6))]; y, _q = rot_nay(t, f + .02, -1200, .3); dan(c, hinh(12, True, False), 480, 960 + y, 1.28, -2); dan(c, bang_keo("#FFD36B", w=220), 480, 520 + y, 1.3, 4)
    [dan(c, tim(), x, 1240 - 300 * ((u * .6 + p) % 1), .6, mo=1 - ((u * .6 + p) % 1)) for x, p in ((110, 0), (860, .4), (240, .7), (760, .2))]; dan_nhan(c, t, luc(1, "đủ") - .1, 480, 490, "ĐỦ CẢ NHÀ!", mau=XANH, co=104); loe_trang(c, 1 - u / .35); toi_goc(c, .5)
def S9(c, t):                       # tấm thứ mười ba nằm giữa trang, rồi lao vô tấm đầu cho khép vòng
    n = luc(0, "Trong") - .1; e = SC_LEN[9]; z0 = e - .4; q = vo((t - z0) / .4); x0, y0 = CHO[4][:2]; z = kf(t, (0, 1.5), (.45, 1.0), (z0, 1.03, em)); z = z + (4.6 - z) * q; m = May(c, z, 540 + (x0 - 40 - 540) * q, 960 + (y0 - 36 - 960) * q, -5 * q)
    with m.lop(1): trang_album(c, t); k = 1 - em((t - z0 + .1) / .15); dan(c, hinh(12, True, False), 480, 960, .98 * k, -2) if k > 0 else None; dan(c, bang_keo("#FFD36B", w=220), 480, 625, 1.0 * k, 4)
    if t < n: gay(c, 850, 1440, 760, 4, nay((t - .1) / .3)); keu_mua(c, t, luc(0, "giỏ") - .1, 430, 1390)
    elif t < z0: dan_nhan(c, t, n, 480, 500, "AI ĐANG THIẾU?", "ALBUM NHÀ BẠN", mau="#8E63B8", co=92, den=z0)
    quang_cao(c) if t < z0 else None; toi_goc(c, .6)
het([S0, S1, S2, S3, S4, S5, S6, S7, S8, S9])
