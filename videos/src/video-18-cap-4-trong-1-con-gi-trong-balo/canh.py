"""Cáp sạc 4 trong 1 dạng rút: trong balo có con gì, hóa ra là ổ dây sạc rối."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .12, (0, "cuoi"): .1, (1, 1): .1, (4, 1): .1, (4, "cuoi"): .1, (7, "cuoi"): .55, (8, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("chui", 480, 1250), 3: ("quet", 1), 6: ("quet", -1), 8: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
KEMD = "#F3E4D7"
def rut_keo(c, x, y, rong, e=0.0, rot=0.0, k=1.0):                 # cục dây rút: hai đầu kéo ra e điểm mỗi bên
    s = rong / 1829 * k; L = 1829 * s; c.save(); c.translate(x, y); c.rotate(rot); X = lambda q: (q - 960) * s; Y = lambda q: (q - 344) * s
    if e > 2:
        for a, b, ya, sg in ((X(690), X(640) - e, 585, 1), (X(1200), X(1245) + e, 128, 1)):
            for mau, v in ((MUC, 84 * s + 9), (KEMD, 84 * s)): c.drawLine(a, Y(ya), b, Y(ya), skia.Paint(AntiAlias=True, Color=skia.Color(*_hex(mau)[:3]), StrokeWidth=v))
    for t_, d in (("r_trai", -e), ("r_phai", e), ("r_than", 0)): hang(c, t_, d, 0, L)
    c.restore()
@lru_cache(None)
def balo(): return lop_svg(p_("M150 90 C150 10 330 10 330 90", v=24, s="#33211F") + p_("M60 200 C60 70 420 70 420 200 L446 520 Q446 580 390 580 H90 Q34 580 34 520 Z", "#3F6FB5") + p_("M96 330 H384 V500 Q384 530 354 530 H126 Q96 530 96 500 Z", "#5B8BD0") + p_("M96 372 H384", v=6) + r_(220, 360, 40, 46, VANG, 8, 6) + p_("M76 210 C84 120 160 104 240 102", s="#8FB4E6", v=10), 480, 600)
def ran_day(c, x, y, t, k=1.0, mau="#F7F5F0", n=5, bien=26):      # dây sạc bò như con rắn
    P = [(i * 62, bien * math.sin(i * 1.15 - t * 7) * min(1, i / 2)) for i in range(n + 1)]; d = f"M{P[0][0]} {P[0][1]:.1f} " + " ".join(f"Q{(a[0]+b[0])/2-14:.0f} {a[1]:.1f} {b[0]} {b[1]:.1f}" for a, b in zip(P, P[1:])); e = P[-1]
    sv(c, p_(d, s=MUC, v=36) + p_(d, s=mau, v=22) + g_(r_(0, -26, 70, 52, "#FFFFFF", 12) + r_(70, -17, 34, 34, "#C9CDD6", 5) + c_(26, -8, 7, MUC, 0) + c_(26, 12, 7, MUC, 0), f"translate({e[0]} {e[1]:.1f})"), x, y, k)
_MD = ("#F7F5F0", "#3A3D4D", "#FF8FA3", "#7FB4E3", "#FFC93C")
def o_day(c, x, y, k, t):                                         # ổ dây rối
    rd = random.Random(5); b = ""
    for i in range(13):
        P = [(rd.uniform(-330, 330), rd.uniform(-190, 190) + 8 * math.sin(t * 5 + i)) for _ in range(5)]; d = f"M{P[0][0]:.0f} {P[0][1]:.0f} C{P[1][0]:.0f} {P[1][1]:.0f} {P[2][0]:.0f} {P[2][1]:.0f} {P[3][0]:.0f} {P[3][1]:.0f} S{P[4][0]*1.3:.0f} {P[4][1]*1.3:.0f} {rd.choice((-420,420))} {rd.uniform(-160,220):.0f}"; b += p_(d, s=MUC, v=34) + p_(d, s=_MD[i % 5], v=21)
    for i in range(5): a = i * 1.26 + .3; b += g_(r_(0, -28, 84, 56, "#FFFFFF", 12) + r_(84, -18, 40, 36, "#C9CDD6", 5), f"translate({300*math.cos(a):.0f} {180*math.sin(a):.0f}) rotate({math.degrees(a):.0f})")
    sv(c, b, x, y, k)

def S0(c, t):      # balo động đậy, dây sạc thò ra bò; Đời tỉnh bơ
    s1 = luc(1, 0) - .05; m = May(c, kf(t, (0, 1.0), (.25, 1.1), (s1, 1.2, em), (s1 + .22, .98), (9, 1.02, em)), 540, kf(t, (0, 960), (s1, 1000, em), (s1 + .22, 960)), 0, lac(t, 0, .4, 16)); nen(c, m, "phong", 1450, 8)
    with m.lop(1):
        nv(c, "G", 700 if t < s1 else kf(t, (s1, 700), (s1 + .2, 800)), 1700, 1200, t, "la_lang", mat="soc", nx=-1.3, ny=1.8, quay=-.3, dau=-4, bong=False)
        if t > s1 - .02: h = nay((t - s1) / .28, 1.3); nv(c, "T", 240 - 500 * (1 - h), 1830, 1330, t, "tay_hong", mat="nghi", nx=1.2, ny=1.2, quay=.3, bong=False)
    with m.lop(1.25):
        z = 5 * math.sin(t * 31) * (.5 + .5 * math.sin(t * 5)); x = 480 if t < s1 else 560; bong_san(c, x, 1610, 330, 40); ran_day(c, x + 40, 1150 - 20 * math.sin(t * 6), t, 1.05, n=4); ran_day(c, x - 60, 1180, t + 1, -.95, "#FF8FA3", n=3); dan(c, balo(), x + z, 1610, 1.12, z * .6, neo=(.5, .95), sy=1 + .03 * math.sin(t * 17))
    dan(c, chu_to("CÓ CON GÌ KÌA!", VANG, 124), 480, 560, nay((t + .14) / .3, 2.2), -4 + 3 * tat(t, .1, .5) * math.sin(t * 40)) if t < s1 else None
    dan_nhan(c, t, luc(1, "dây"), 480, 540, "SỢI DÂY SẠC THÔI", mau=NGOC, co=80); toi_goc(c, .7)

def S1(c, t):      # chui vô balo: nguyên ổ dây; rồi ba cái máy đòi ba đầu
    s1 = luc(1, 0) - .05
    if t < s1:
        m = May(c, kf(t, (0, 1.3), (.25, 1.0), (s1, 1.08, em)), 540, 960, 3 * math.sin(t * 2))
        with m.lop(.45): nen_mau(c, t, "#5B8BD0", "#26406F", 0, 500, 1000)
        with m.lop(1): o_day(c, 490, 1080, 1.12, t)
        dan_nhan(c, t, luc(0, "nguyên"), 480, 540, "NGUYÊN BẦY!", mau=DO, co=112)
    else:
        u = t - s1; m = May(c, kf(u, (0, 1.1), (.2, 1.0), (9, 1.06, em))); 
        with m.lop(.45): nen_mau(c, t, "#FFE9C7", "#FFB55E", .8, 500, 1000)
        with m.lop(1):
            for i, (x, mau, chu, tr) in enumerate(((190, "#BFE3EA", "Type C!", 0), (480, "#FFD3DA", "Đầu dẹt!", .3), (770, "#FFE9A8", "Micro!", .6))):
                q = nay((u - tr) / .28, 1.8); 
                if u > tr: dan(c, dien_thoai(mau, c_(80, 190, 17, MUC, 0) + c_(168, 190, 17, MUC, 0) + p_("M86 268 Q124 226 162 268", v=10) + p_("M54 150 L98 168 M194 150 L150 168", v=9)), x, 1190 - 26 * abs(math.sin(t * 9 + i)), 1.15 * q, 5 * math.sin(t * 8 + i * 2)); dan(c, bong_thoai(chu, co=50), x + 10, 830 - 26 * abs(math.sin(t * 9 + i)), q * .95)
        dan_nhan(c, u, .1, 480, 540, "MỖI MÁY MỘT ĐẦU", mau="#5C6BC0", co=86)
    toi_goc(c, .5)

def S2(c, t):      # từ trên xuống: cuốn vòng lỏng rồi kẹp
    k = luc(0, "kẹp"); m = May(c, kf(t, (0, 1.12), (.3, 1.0), (k, 1.04, em), (k + .2, 1.18), (9, 1.22, em)), 490, 980)
    with m.lop(.8): c.drawRect(skia.Rect.MakeLTRB(-600, -600, 1700, 2600), skia.Paint(Color=skia.Color(226, 178, 128))); [c.drawLine(-600, y, 1700, y, skia.Paint(Color=skia.Color(196, 144, 96), StrokeWidth=7)) for y in range(-500, 2600, 230)]
    with m.lop(1):
        n = _01(t / (k - .1)); so = 1 + int(n * 2.99); g = 360 * (n * 3 % 1)
        for i in range(3):
            if i > n * 3: break
            f = min(1, n * 3 - i); R = 210 + 26 * i; a0 = -math.pi / 2; a1 = a0 + 2 * math.pi * min(f, .9999); x1, y1 = R * math.cos(a1), R * .92 * math.sin(a1); d = f"M0 {-R*.92:.0f} A{R} {R*.92:.0f} 0 {int(f>.5)} 1 {x1:.1f} {y1:.1f}"; d = d if f < .97 else f"M0 {-R*.92:.0f} A{R} {R*.92:.0f} 0 0 1 0 {R*.92:.0f} A{R} {R*.92:.0f} 0 0 1 0 {-R*.92:.0f}"; sv(c, p_(d, s=MUC, v=42) + p_(d, s=_MD[(3, 2, 4)[i]], v=28), 490, 1000)
        ph = -math.pi / 2 + 2 * math.pi * (n * 3 % 1); 
        if t < k: tay_minh(c, 490 + 250 * math.cos(ph) + 30, 1000 + 230 * math.sin(ph) + 40, 2.1, -22, "chi", "T")
        else: q = nay((t - k) / .25, 2); sv(c, r_(-70, -56, 140, 112, DO, 20) + p_("M-46 -18 H46 M-46 12 H46", s="#FF9AA0", v=8), 490 + 236, 1000, q); dan(c, dau_tich(), 490, 1000, 1.9 * nay((t - k - .15) / .25, 2.6)); tay_minh(c, 860, 1220, 2.1, -30, "xoe", "T")
    dan_nhan(c, t, .12, 480, 540, "CUỐN VÒNG LỎNG", "MẸO KHỎI MUA", mau=XANH, co=88, den=k); dan_nhan(c, t, k + .05, 480, 540, "KẸP LẠI LÀ GỌN", mau=XANH, co=92); toi_goc(c, .5)

def S3(c, t):
    b = luc(0, "bốn"); k = luc(0, "kéo")
    if t < k: canh_buc(c, t, lambda c, y, q: hang(c, "rut", 490, 830 + y, 440, 4 * math.sin(t * 2), sx=1 - q * .5, sy=1 + q), b, "#FFF1E4", "#F2B98E", buc("#F08A3C", "#B85F1E", 300)); dan_nhan(c, t, .4, 480, 540, "CỤC DÂY RÚT", mau=DO, co=92, den=b); dan_nhan(c, t, b, 480, 540, "4 TRONG 1", mau="#5C6BC0", co=112)
    else:
        u = t - k; m = May(c, kf(u, (0, 1.2), (.2, 1.0), (9, 1.05, em)))
        with m.lop(.45): nen_mau(c, t, "#FFF1E4", "#F2B98E", 1, 490, 1000)
        with m.lop(1): rut_keo(c, 490, 1010, 560, 170 * nay((u - .1) / .5, 1.2) if u > .1 else 0, -3); sv(c, p_("M-420 0 H420 M-420 -26 V26 M420 -26 V26", s=MUC, v=9), 480, 1260, em((u - .3) / .2), bong=False); dan(c, chu_to("1 MÉT", VANG, 120), 480, 1340, nay((u - .4) / .25, 2.4))
        dan_nhan(c, u, .05, 480, 540, "KÉO RA", mau=NGOC, co=112)
    toi_goc(c, .4)

def S4(c, t):      # Đời lấy đo bụng, Nợ la
    s1 = luc(1, 0) - .05; b = luc(0, "bụng"); m = May(c, kf(t, (0, 1.1), (b, 1.16, em), (b + .2, 1.36), (s1, 1.4, em), (s1 + .2, 1.0), (9, 1.05, em)), kf(t, (0, 480), (s1, 480), (s1 + .2, 540)), kf(t, (0, 960), (b, 960), (b + .2, 1160), (s1, 1160), (s1 + .2, 960)), 0, lac(t, s1 + .02, .3, 14)); nen(c, m, "phong", 1450, 8)
    with m.lop(1):
        X = 470 if t < s1 else kf(t, (s1, 470), (s1 + .2, 330)); J = nv(c, "T", X, 1900, 1350, t, "xoe", mat="cuoi" if t < s1 else "soc", dau=6 * math.sin(t * 6), dt="nhun", bong=False); e = 150 * nay((t - .3) / .4, 1.2); q = p_("M-215 -20 Q0 80 215 -20", s=MUC, v=52) + p_("M-215 -20 Q0 80 215 -20", s=KEMD, v=38) + "".join(p_(f"M{x} {42-abs(x)*abs(x)/900:.0f} v-20", s="#B8794A", v=5) for x in range(-160, 170, 32)); sv(c, q, X, 1345, em(t / .25)); hang(c, "r_than", X + 150, 1350, 330)
        if t > s1 - .02: h = nay((t - s1) / .28, 1.3); nv(c, "G", 800 + 460 * (1 - h), 1990, 1230, t, "chi_trai", mat="gian", nx=-1.4, quay=-.5, than=-5, bong=False)
    dan_nhan(c, t, b, 480, 540, "BỤNG: MỘT MÉT HƠN", mau=VANG, chu=MUC, co=76, den=s1); dan_nhan(c, t, luc(1, "Dây"), 440, 540, "ĐÂU PHẢI THƯỚC DÂY!", mau=DO, co=74); toi_goc(c, .7)

def S5(c, t):      # hai tay mình: kéo đều, hết cỡ thì ngưng, kéo nhẹ là thu vô
    h_ = luc(0, "hết"); n = luc(0, "Kéo") if False else luc(0, "nhẹ"); e = kf(t, (0, 0), (.1, 0), (h_, 250, em), (n, 250), (n + .12, 285), (n + .5, 0, lambda x: vo(x))); m = May(c, kf(t, (0, 1.1), (.25, 1.0), (n, 1.05, em), (n + .5, 1.15, em)), 490, 960, 0, lac(t, n + .5, .3, 14))
    with m.lop(.8): nen_mau(c, t, "#DDF3F0", "#7CCFC6", 0, 490, 960)
    with m.lop(1): rut_keo(c, 490, 980, 560, e); L = 280 + e; tay_minh(c, 490 - L + 40, 1070, 2.0, 38, "nam", "G"); tay_minh(c, 490 + L - 30, 960, 2.0, -38, "nam", "G")
    if t < h_: q = 12 * math.sin(t * 10); mui_ten(c, 400, 760, 220 - q, 760, NGOC, 22); mui_ten(c, 580, 760, 760 + q, 760, NGOC, 22)
    dan_nhan(c, t, .1, 480, 540, "KÉO ĐỀU HAI ĐẦU", mau=NGOC, co=86, den=h_); dan_nhan(c, t, h_, 480, 540, "TỚI HẾT THÌ NGƯNG", mau=DO, co=80, den=n); dan_nhan(c, t, n, 480, 540, "KÉO NHẸ LÀ THU VÔ", mau=XANH, co=80); toi_goc(c, .5)

@lru_cache(None)
def cu_sac(): return lop_svg(r_(20, 70, 220, 220, "#FFFFFF", 44) + p_("M90 70 V14 M170 70 V14", s=MUC, v=28) + p_("M90 66 V18 M170 66 V18", s="#C9CDD6", v=14) + r_(96, 262, 68, 18, "#5A607C", 8, 4) + p_("M136 116 L98 190 H130 L118 248 L166 168 H134 Z", VANG, 6), 260, 306)
def S6(c, t):      # ba thứ quyết định tốc độ sạc
    m = May(c, kf(t, (0, 1.06), (9, 1.0, em)))
    with m.lop(.45): nen_mau(c, t, "#E8ECFF", "#A9B6F2", .7, 480, 960)
    a, b = luc(0, "cục"), luc(0, "máy")
    with m.lop(1):
        nv(c, "G", 790, 2010, 1000, t, "chi_trai", mat="nghi", nx=-1, quay=-.3, bong=False)
        for i, (t0, ve, chu) in enumerate(((.1, lambda y: hang(c, "rut_ngang", 270, y, 330), "Dây"), (a, lambda y: dan(c, cu_sac(), 270, y, .62), "Cục sạc"), (b, lambda y: dan(c, dien_thoai("#BFE3EA", p_("M136 160 L98 240 H130 L118 300 L166 216 H134 Z", VANG, 6)), 270, y, .5), "Máy"))):
            y = 740 + 240 * i; q = nay((t - t0) / .28, 1.8)
            if t > t0: c.save(); c.translate(270, y); c.scale(q, q); c.translate(-270, -y); ve(y); c.restore(); dan(c, dong_muc_(chu), 500, y, q)
    dan_nhan(c, t, .08, 480, 540, "240W LÀ MỨC TỐI ĐA CỦA DÂY", mau="#5C6BC0", co=54); toi_goc(c, .4)
@lru_cache(None)
def dong_muc_(s): return nhan(s, mau=KEM_, chu=MUC, co=56, xoay=0)

def S7(c, t):      # cục dây thu luôn Đời
    s = luc(0, "thu") - .1; m = May(c, kf(t, (0, 1.0), (s, 1.08, em), (s + .6, 1.0)), 540, 960, 0, lac(t, s + .75, .4, 24)); nen(c, m, "phong", 1450, 8); u = _01((t - s) / .75); v = vo(u); hx, hy = 480, 1470
    with m.lop(1):
        nv(c, "G", 830, 1960, 1050, t, "la_lang" if t > s + .2 else "tay_hong", ("tay_hong", s + .2), mat="soc" if t > s else "nghi", nx=-1.4, ny=.8, quay=-.4, bong=False); bong_san(c, hx, 1590, 200, 26)
        if u < 1:
            x, y = 330 + (hx - 330) * v, 1700 + (hy - 1500) * v * .4 - 300 * v; k = 1 - .93 * v; c.save(); c.translate(x, y - 500 * k); c.rotate(900 * v + 6 * math.sin(t * 40) * (t > s - .3)); c.scale(k, k * (1 + .5 * v * (1 - v))); nv(c, "T", 0, 640, 1200, t, "la_lang", mat="soc", dau=6 * math.sin(t * 9), bong=False); c.restore()
        hang(c, "r_than", hx, hy, 620, 40 * math.sin(t * 50) * tat(t, s + .7, .4), 1 + .25 * tat(t, s + .72, .5)); 
        if u >= 1: dan(c, bong_thoai("Cho tui ra!", co=56), 420, 1160, nay((t - s - 1.0) / .25, 2))
    no_sao(c, t, s + .72, 480, 640, "RỘT!", r=180, mau=VANG); toi_goc(c, .7)

def S8(c, t):
    canh_ket(c, t, lambda c, k: hang(c, "rut_ngang", 480, 1190, 600 + 50 * k, 3 * math.sin(t * 2)), luc(0, "Dây"), luc(0, "giỏ"), ("BALO NHƯ TÔ MÌ GÓI", "GỬI ĐỨA MỞ"), "4 TRONG 1, KÉO 1 MÉT", nen_="comtam", co1=70, co2=68)
CANH = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
TIENG = [(0, 0, 0, "giat_minh", .9, .3), (0, 0, 0, "no_tram", .8), (0, 0, .12, "bong_no", .7), (0, 0, "balo", "vai", .8), (0, 0, "gì", "vai2", .8), (0, 1, (0, -.06), "vut_ngan", .8, -.4), (0, 1, "dây", "bop", .8), (0, 1, ("cuoi", -.02), "de", .6),
         (1, 0, (0, -.1), "vut", .9), (1, 0, .1, "bung_tay", .7), (1, 0, "nguyên", "dam_dong_o", .7), (1, 0, ("nguyên", .02), "bong_no", .8), (1, 0, ("bầy", .1), "chit", .6), (1, 1, (0, -.05), "bop", .8, -.4), (1, 1, .28, "bop2", .9), (1, 1, .58, "bop", .9, .4), (1, 1, "đòi", "ben", .5), (1, 1, ("cuoi", -.1), "tho_dai", .6),
         (2, 0, .04, "vut_ngan", .7), (2, 0, .5, "vut2", .6), (2, 0, "tròn", "vut2", .6), (2, 0, "kẹp", "chup", 1.0, .3), (2, 0, ("kẹp", .15), "len_not", .8), (2, 0, ("cuoi", -.05), "bung_tay2", .6),
         (3, 0, (0, -.1), "vut", .9), (3, 0, .34, "nem", .9), (3, 0, .38, "lap_lanh", .9), (3, 0, "bốn", "bop", .9), (3, 0, ("bốn", .2), "ding", .7), (3, 0, "kéo", "xe_giay", .7), (3, 0, ("kéo", .1), "~huyt_len", .5), (3, 0, ("kéo", .45), "chum_choe", .6),
         (4, 0, .02, "vut_hoat_hinh", .7), (4, 0, .3, "bat_nay", .9), (4, 0, "bụng", "bop", .9), (4, 0, ("bụng", .2), "chit", .7), (4, 1, (0, -.05), "xuoc_dia", 1.0), (4, 1, .05, "no_tram", .7), (4, 1, ("cuoi", 0), "vit", .7),
         (5, 0, .1, "vai2", .7), (5, 0, "đều", "phet", .6), (5, 0, "hết", "tach", 1.0), (5, 0, ("hết", .08), "bop2", .7), (5, 0, "nhẹ", "bung_tay", .8), (5, 0, ("nhẹ", .1), "vut_hoat_hinh", .9), (5, 0, ("nhẹ", .5), "chup", 1.0),
         (6, 0, .1, "bop", .8, -.4), (6, 0, "cục", "bop2", .9, -.4), (6, 0, "máy", "bop", .9, -.4), (6, 0, ("cuoi", -.1), "len_not", .7),
         (7, 0, .03, "hit_ha", .9), (7, 0, ("thu", -.15), "~huyt_len", .7), (7, 0, ("thu", -.05), "vut_hoat_hinh", 1.0), (7, 0, ("thu", .3), "vut", 1.0), (7, 0, ("thu", .62), "bat_nay", 1.1), (7, 0, ("thu", .64), "bong_no", .9), (7, 0, ("thu", .95), "bop", .8), (7, 0, ("cuoi", .1), "ken_buon", .9),
         (8, 0, (0, -.12), "vut", .9), (8, 0, .15, "bop", .8), (8, 0, "gói", "cuoi_khuc_khich", .6), (8, 0, ("Dây", -.05), "chum_choe", .7), (8, 0, ("Dây", .06), "bong_no", .8), (8, 0, ("giỏ", -.15), "bop", .8), (8, 0, "giỏ", "tien", 1.0), (8, 0, ("cuoi", .1), "cuoi_be", .7)]
NEN_TIENG = {0: ("nen_de", .4), 4: ("nen_de", .2), 7: ("nen_de", .2), 8: ("nen_quan", .5)}
NHAC = {0: "cang", 1: "bua", 2: "vui", 4: "bua", 5: "vui", 7: "bua", 8: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
