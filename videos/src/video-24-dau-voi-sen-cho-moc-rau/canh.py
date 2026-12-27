"""Đầu vòi sen tăng áp: Đời đứng chờ nước đầy cái ca từ hôm qua, mọc luôn bộ râu."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .2, (5, 1): .05, (5, "cuoi"): .7, (7, 1): .15, (7, "cuoi"): .6, (8, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("chui", 640, 560), 3: ("quet", 1), 5: ("quet", -1), 8: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
@lru_cache(None)
def gach(): return _mo(r_(0, 0, 1500, 1500, "#CDEBF0", 0, 0) + "".join(r_(x + 6, y + 6, 138, 138, ("#DDF4F7", "#D2EFF3", "#E6F8FA")[(x // 150 * 7 + y // 150 * 3) % 3], 8, 0) for x in range(0, 1500, 150) for y in range(0, 1500, 150)) + r_(0, 0, 1500, 26, "#7CCFC6", 0, 0), 1500, 1500, 5)
@lru_cache(None)
def san(): return _mo(r_(0, 0, 1600, 900, "#A9CBD3", 0, 0) + "".join(p_(f"M{800+i*90} 0 L{800+i*260} 900", s="#93B8C1", v=8) for i in range(-9, 10)) + "".join(p_(f"M0 {y} H1600", s="#93B8C1", v=8) for y in (60, 160, 320, 560)), 1600, 900, 5)
def phong_tam(c, m):                                               # phòng tắm lát gạch, kệ xà bông
    with m.lop(.55): dan(c, gach(), 540, 700, 1.25); dan(c, san(), 540, 1960, 1.1); sv(c, r_(0, 0, 230, 22, "#C98B57", 8) + r_(24, -92, 56, 92, "#FF8FA3", 14) + r_(38, -114, 28, 24, "#FFFFFF", 5) + r_(98, -70, 50, 70, "#FFC93C", 12) + r_(166, -50, 48, 50, "#8FD3A6", 16), 760, 900)
def ong_nuoc(c, x, y, L=900): sv(c, p_(f"M0 0 V{-L}", v=48) + p_(f"M0 0 V{-L}", s="#C9CDD6", v=34) + p_(f"M-8 0 V{-L}", s="#F2F4F8", v=8), x, y, bong=False)
@lru_cache(None)
def voi_cu(can=True): return lop_svg(r_(96, 6, 48, 70, "#C9CDD6", 10) + p_("M96 70 H144 L222 170 Q226 196 200 196 H40 Q14 196 18 170 Z", "#DCE0E8") + p_("M100 84 L48 168", s="#FFFFFF", v=10) + r_(22, 176, 196, 32, "#8C93A8", 12) + ("".join(c_(x, y, r, "#FFFDF4", 5) for x, y, r in ((50, 206, 18), (84, 212, 22), (126, 208, 19), (166, 213, 23), (198, 204, 15))) if can else ""), 240, 240)
def giot_(c, x, y, k): sv(c, p_("M0 -34 C15 -12 24 0 24 14 A24 24 0 0 1 -24 14 C-24 0 -15 -12 0 -34 Z", "#7FD3F0"), x, y, k)
def tia_nuoc(c, t, x, y, w, L, n=9, manh=1.0, xoe=.25):            # chùm tia
    for i in range(n):
        a = (i / (n - 1) - .5); x0 = x + w * a; x1 = x + w * a * (1 + xoe * 2) + 8 * math.sin(t * 20 + i); q = skia.Paint(AntiAlias=True, Color=skia.Color(127, 211, 240, 210), StrokeWidth=13 * manh, StrokeCap=skia.Paint.kRound_Cap); c.drawLine(x0, y, x1, y + L, q)
        for j in range(4): u = (t * 2.6 + j / 4 + i * .37) % 1; q2 = skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, 220), StrokeWidth=6 * manh, StrokeCap=skia.Paint.kRound_Cap); c.drawLine(x0 + (x1 - x0) * u, y + L * u, x0 + (x1 - x0) * min(1, u + .1), y + L * min(1, u + .1), q2)
def van_nuoc(c, t, x, y, r, n=9):                                   # nước văng tóe
    for i in range(n): u = (t * 2.2 + i / n) % 1; a = -math.pi * (i + .5) / n; giot_(c, x + r * u * math.cos(a), y + r * u * math.sin(a) * .8 + 120 * u * u, .7 * (1 - u))
@lru_cache(None)
def ca(day=0.0): return lop_svg(p_("M210 70 C290 60 290 190 204 186", v=30) + p_("M210 70 C290 60 290 190 204 186", s="#FF8FA3", v=16) + p_("M20 30 H220 L204 240 Q202 256 186 256 H54 Q38 256 36 240 Z", "#FF8FA3") + p_("M50 60 L58 220", s="#FFD3DA", v=12) + c_(120, 32, 100, "#E0607A" if day < .5 else "#7FD3F0", 7, 24), 290, 270)
def rau(c, J, cao, t, k=1.0):                                      # bộ râu mọc vì chờ lâu
    X, Y = J["dau"]; s = cao / 1330 * k; z = 8 * math.sin(t * 2.5)
    sv(c, p_(f"M-170 60 C-150 120 -90 142 0 146 C90 142 150 120 170 60 C196 150 170 240 120 {300+z} C96 {280+z} 84 {330+z} 60 {380+z} C40 {330+z} 20 {390+z} 0 {430+z} C-20 {390+z} -40 {330+z} -60 {380+z} C-84 {330+z} -96 {280+z} -120 {300+z} C-170 240 -196 150 -170 60 Z", "#F2EEE6") + p_(f"M-90 180 C-84 240 -70 270 -62 320 M0 180 C4 250 -4 310 0 360 M90 180 C84 240 70 270 62 320", s="#CFC8BC", v=8) + p_("M0 44 C-40 20 -90 34 -120 70 C-80 78 -30 82 0 62 C30 82 80 78 120 70 C90 34 40 20 0 44 Z", "#F2EEE6"), X, Y + 18 * s, s, 0)
def mang_nhen(c, x, y, k): sv(c, p_("M0 0 L200 30 M0 0 L160 150 M0 0 L30 210 M70 10 Q76 50 56 54 Q50 74 10 72 M130 20 Q136 90 106 100 Q90 140 20 140 M188 28 Q190 130 148 140 Q120 190 28 196", s="#FFFFFF", v=6), x, y, k, bong=False)
def canspan(c, x, y, k, t, i=0): sv(c, p_("M-44 20 C-54 -20 -30 -44 0 -40 C34 -48 56 -14 44 20 C36 44 -36 44 -44 20 Z", "#FFFDF4") + c_(-14, -6, 6, MUC, 0) + c_(14, -6, 6, MUC, 0) + p_("M-14 14 Q0 26 14 14", v=6), x, y, k, 7 * math.sin(t * 6 + i))

def S0(c, t):      # chờ nước từ hôm qua
    s1 = luc(1, 0) - .05; h = luc(1, "hôm"); m = May(c, kf(t, (0, .98), (s1, 1.02, em), (s1 + .22, 1.32), (9, 1.4, em)), kf(t, (0, 540), (s1, 540), (s1 + .22, 460)), kf(t, (0, 960), (s1, 960), (s1 + .22, 900))); phong_tam(c, m)
    with m.lop(1):
        ong_nuoc(c, 640, 640); dan(c, voi_cu(), 640, 720, .95); u = (t * .9) % 1; giot_(c, 640, 830 + 560 * u * u, .8 * min(1, u * 4))
        J = nv(c, "T", 400, 1960, 1250, t, "xoe_phai", mat="met" if t < s1 else "nghi", nx=.8 if t < s1 else 0, ny=-1 if t < s1 else 0, bong=False); rau(c, J, 1250, t); mang_nhen(c, J["dau"][0] - 230, J["dau"][1] - 300, 1.0); X, Y = J["tay"][1]; dan(c, ca(), 655, 1440, .8)
        if t < s1 + .1: nv(c, "G", 850 + 300 * em((t - s1 + .1) / .2), 1970, 900, t, "chi_trai", mat="soc", nx=-1.3, ny=-.6, quay=-.4, bong=False)
        hang(c, "sen_dung", 130, 1830, 200)
    dan_nhan(c, t, -.1, 460, 530, "ĐỨNG TỪ HỒI NÀO?!", mau=DO, co=84, den=s1); dan_nhan(c, t, h, 480, 540, "TỪ HÔM QUA", mau="#5C6BC0", co=112); toi_goc(c, .5)

def S1(c, t):      # lưới đóng cặn
    b = luc(0, "đóng"); h = luc(0, "hết"); m = May(c, kf(t, (0, 1.2), (.25, 1.0), (h, 1.05, em), (h + .16, 1.14), (9, 1.18, em)), 480, 960)
    with m.lop(.45): nen_mau(c, t, "#E3F4F8", "#8CCBDD", 0, 480, 900)
    with m.lop(1):
        ong_nuoc(c, 480, 720); sv(c, p_("M-70 0 H70 L330 170 Q344 214 300 214 H-300 Q-344 214 -330 170 Z", "#DCE0E8") + p_("M-60 24 L-270 160", s="#FFFFFF", v=14) + r_(-330, 200, 660, 70, "#8C93A8", 18) + "".join(c_(x, 236, 13, "#4A4F6A", 0) for x in range(-280, 300, 56)), 480, 720)
        for i in range(9):
            if t > b + .06 * i: canspan(c, 200 + 70 * i, 968 + 8 * (i % 2), 1.05 * nay((t - b - .06 * i) / .25, 1.8), t, i)
        for i in range(3): u = (t * .8 + i * .33) % 1; giot_(c, 270 + 210 * i, 1010 + 380 * u * u, .7 * min(1, 5 * u) * (1 if t < h or i == 1 else 0))
    dan_nhan(c, t, .1, 480, 540, "COI LƯỚI ĐẦU VÒI", mau="#5C6BC0", co=88, den=b); dan_nhan(c, t, b, 480, 540, "ĐÓNG CẶN TRẮNG", mau="#F08A3C", co=94, den=h); dan_nhan(c, t, h, 480, 540, "NƯỚC HẾT ĐƯỜNG RA", mau=DO, co=82); dan(c, dong_nho("Hình minh họa", 28), 480, 1430); toi_goc(c, .4)

def S2(c, t):      # ngâm giấm rồi chà
    g = luc(0, "chà") - .06; m = May(c, kf(t, (0, 1.12), (.22, 1.0), (g, 1.03, em), (g + .16, 1.14), (9, 1.18, em)), 480, 1040)
    with m.lop(.8): c.drawRect(skia.Rect.MakeLTRB(-600, -600, 1700, 2600), skia.Paint(Color=skia.Color(226, 240, 214))); [c.drawLine(x, -600, x, 2600, skia.Paint(Color=skia.Color(200, 222, 184), StrokeWidth=7)) for x in range(-600, 1800, 170)]
    with m.lop(1):
        if t < g:
            sv(c, c_(0, 0, 360, "#FFFFFF", 9, 300) + c_(0, 0, 300, "#F6D98A", 6, 246) + p_("M-200 -90 Q-60 -170 90 -150", s="#FFF1C4", v=14), 470, 1080); y = kf(t, (0, 700), (.35, 1080, lambda q: nay(q, 1.1))); dan(c, voi_cu(), 470, y, 1.35, 8 * math.sin(t * 4)); [c.drawCircle(300 + 70 * i, 1180 - 230 * ((t * .9 + i * .21) % 1), 16 * (1 - ((t * .9 + i * .21) % 1)), skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, 190))) for i in range(6)]
            a = luc(0, "giấm"); sv(c, r_(-50, -190, 100, 270, "#F0A24E", 24) + r_(-24, -250, 48, 66, "#C98B57", 8) + r_(-50, -110, 100, 110, "#FFFDF4", 6, 5), 800, 900, nay((t - .1) / .25, 1.6), -24); dan(c, chu_to("GIẤM", "#FFFDF4", 54), 800, 875, nay((t - .15) / .25, 1.6), -24)
            q = luc(0, "một"); u = _01((t - q) / .8); sv(c, c_(0, 0, 96, "#FFFDF4", 9) + p_(f"M0 0 L{66*math.sin(6.28*u):.0f} {-66*math.cos(6.28*u):.0f}", s=DO, v=12) + p_("M0 0 L34 20", v=12) + c_(0, 0, 9, MUC, 0), 200, 780, nay((t - q) / .25, 1.8)) if t > q else None
        else:
            z = 90 * math.sin((t - g) * 16); dan(c, voi_cu(_01((t - g - .5) / .1) < 1), 440, 1040, 2.0, 180); sv(c, r_(-60, -34, 330, 44, "#5C6BC0", 20) + "".join(r_(-54 + 26 * i, 8, 14, 62, "#FFFFFF", 5, 5) for i in range(6)), 420 + z, 800, 1.2); tay_minh(c, 760 + z, 830, 2.0, -40, "nam", "G")
            for i in range(7): u = (t * 1.6 + i / 7) % 1; canspan(c, 440 + (220 + 200 * u) * math.cos(i * 2.2), 880 - 260 * u + 300 * u * u, .5 * (1 - u), t, i)
            dan(c, dau_tich(), 190, 1300, 1.5 * nay((t - g - .6) / .25, 2.6))
    dan_nhan(c, t, .08, 480, 540, "NGÂM GIẤM 1 TIẾNG", "MẸO KHỎI MUA", mau=XANH, co=84, den=g); dan_nhan(c, t, g, 480, 540, "RỒI CHÀ NHẸ", mau=XANH, co=104); toi_goc(c, .4)

def S3(c, t):
    v = luc(0, "vặn") - .05; n = luc(0, "một") - .05
    if t < n: canh_buc(c, t, lambda c, y, q: hang(c, "sen_doi", 480, 930 + y, 660, 2 * math.sin(t * 2), sx=1 - q * .4, sy=1 + q), v, "#FFE8E4", "#FFA79A", buc("#2FAE66", "#1D7A45", 300)); dan_nhan(c, t, .35, 480, 540, "MUỐN TIA MẠNH HƠN?", mau="#5C6BC0", co=76, den=v); dan_nhan(c, t, v, 480, 540, "VẶN THÊM ĐẦU NÀY", mau=DO, co=84)
    else:
        u = t - n; m = May(c, kf(u, (0, .9), (.25, 1.18), (9, 1.3, em)), 440, 1010)
        with m.lop(.45): nen_mau(c, t, "#FFE8E4", "#FFA79A", 1, 480, 900)
        with m.lop(1): hang(c, "sen_mat", 500, 1010, 640, 3 * math.sin(t * 2)); vong_song(c, t, n + .2, 430, 1080, 220, VANG, 24, .8)
        dan_nhan(c, u, .05, 480, 540, "1000 LỖ NHỎ XÍU", mau=XANH, co=96)
    toi_goc(c, .4)

def S4(c, t):      # lỗ nhỏ nên nước vọt mạnh, như bịt ngón tay đầu ống
    b = luc(0, "như") - .06
    if t < b:
        d = luc(0, "vọt"); m = May(c, kf(t, (0, 1.15), (.22, 1.0), (d, 1.03, em), (d + .16, 1.1), (9, 1.14, em)), 480, 980)
        with m.lop(.45): nen_mau(c, t, "#E3F4F8", "#7CC6DE", .7, 480, 760)
        with m.lop(1):
            ong_nuoc(c, 470, 700); k = _01((t - d) / .15); tia_nuoc(c, t, 470, 1080, 300, 300 + 500 * k, 11, .7 + .5 * k, .1 + .25 * (1 - k)); hang(c, "sen_dung", 470, 880, 390)
            for i in range(8): u = (t * 1.3 + i / 8) % 1; giot_(c, 470 + (8 - 16 * (i % 2)), 100 + 560 * u, .5)
    else:
        u = t - b; bit = _01((u - .55) / .12); m = May(c, kf(u, (0, 1.15), (.2, 1.0), (9, 1.05, em)), 480, 1000)
        with m.lop(.45): nen_mau(c, t, "#E3F5E8", "#8FD3A6", 0, 480, 900)
        with m.lop(1):
            ex, ey = 430, 1010
            if bit < 1: [giot_(c, ex + 30 + 90 * ((t * 1.4 + i * .2) % 1), ey + 520 * ((t * 1.4 + i * .2) % 1) ** 2, .9) for i in range(5)]; sv(c, p_("M0 -20 C70 0 100 120 104 460 H50 C40 200 30 80 0 30 Z", "#7FD3F0"), ex, ey)
            else:
                for i in range(9): a = -.55 + .09 * i; L = 520; q = skia.Paint(AntiAlias=True, Color=skia.Color(127, 211, 240, 220), StrokeWidth=15, StrokeCap=skia.Paint.kRound_Cap); c.drawLine(ex + 10, ey, ex + L * math.cos(a), ey + L * math.sin(a) + 8 * math.sin(t * 26 + i), q)
                for i in range(8): w = (t * 2.4 + i / 8) % 1; a = -.55 + .1 * i; giot_(c, ex + 560 * w * math.cos(a), ey + 560 * w * math.sin(a) + 120 * w * w, .7 * (1 - w * .5))
            sv(c, p_("M-600 260 C-400 260 -240 200 -20 0", v=84) + p_("M-600 260 C-400 260 -240 200 -20 0", s="#57A86B", v=66) + p_("M-600 244 C-400 244 -250 190 -34 -12", s="#9BD08A", v=12), ex, ey); tay_minh(c, ex + 30 + 60 * (1 - bit), ey + 150 - 70 * bit, 2.2, -34 + 10 * bit, "chi", "T")
        dan_nhan(c, u, .1, 480, 540, "NHƯ BỊT ĐẦU ỐNG", mau=XANH, co=92)
    if t < b: dan_nhan(c, t, .08, 480, 540, "NƯỚC BỊ DỒN LẠI", mau="#5C6BC0", co=92, den=luc(0, "vọt")); dan_nhan(c, t, luc(0, "vọt"), 480, 540, "VỌT RA MẠNH HƠN", mau=DO, co=90)
    dan(c, dong_nho("Hình minh họa", 28), 480, 1430); toi_goc(c, .4)

def S5(c, t):      # mở hết cỡ
    s1 = luc(1, 0) - .05; e = luc(1, "Từ") + .15; m = May(c, kf(t, (0, 1.1), (.2, 1.0), (e, 1.05, em), (e + .12, 1.18), (9, 1.24, em)), kf(t, (0, 540), (e, 540), (e + .12, 480)), 960, 0, (6 * math.sin(t * 77), 6 * math.sin(t * 91)) if t > e else (0, 0)); phong_tam(c, m); q = _01((t - e) / .12)
    with m.lop(1):
        ong_nuoc(c, 470, 520); 
        J = nv(c, "T", 470, 1960 + 40 * q, 1180, t, "len_phai" if t < e else "la_lang", ("len_phai", e), mat="cuoi" if t < e else "soc", ny=-1, sy=1 - .06 * q if False else 1.0, bong=False) if False else nv(c, "T", 470, 1960 + 60 * q, 1180, t, "len_phai" if t < e else "la_lang", ("len_phai", e), mat="cuoi" if t < e else "soc", ny=-1, bong=False); rau(c, J, 1180, t + 3 * q)
        if t > s1 - .02: h = nay((t - s1) / .28, 1.2); nv(c, "G", 745 + 400 * (1 - h), 1970, 930, t, "la_lang", mat="soc", nx=-1.3, ny=-1, quay=-.3, bong=False)
        if q > 0: tia_nuoc(c, t, 470, 760, 260, 330 * q, 11, 1.5, .5); van_nuoc(c, t, 470, 1080, 520, 16)
        else: giot_(c, 470, 780 + 300 * ((t * 1.2) % 1) ** 2, .7)
        hang(c, "sen_dung", 470, 620, 290, 5 * math.sin(t * 60) * q)
    dan_nhan(c, t, luc(0, "hết"), 480, 1400, "MỞ HẾT CỠ!", mau="#5C6BC0", co=108, den=s1); no_sao(c, t, e, 760, 760, "ÀO!!!", r=180, mau="#3C8FD0"); toi_goc(c, .5)

def S6(c, t):
    b = luc(0, "Nguồn") - .06; a1, a2 = luc(0, "mốt"), luc(0, "bảy")
    if t < b:
        m = May(c, kf(t, (0, 1.12), (.22, 1.0), (9, 1.06, em)), 480, 980)
        with m.lop(.45): nen_mau(c, t, "#FFF6E4", "#F3D9A8", 0, 480, 900)
        with m.lop(1):
            hang(c, "sen_dung", 480, 1130, 560); z = 300 * nay((t - .25) / .3, 1.1); sv(c, p_(f"M{-z/2:.0f} 0 H{z/2:.0f} M{-z/2:.0f} -34 V34 M{z/2:.0f} -34 V34", s=DO, v=14), 468, 720)
            for x, t0, s in ((220, a1, "21"), (740, a2, "27")): 
                if t > t0 - .08: q = nay((t - t0 + .08) / .28, 1.8); sv(c, c_(0, 0, 118, "#FFFFFF", 9) + c_(0, 0, 92, "none", 5), x, 1330, q); dan(c, chu_to(s, VANG, 130), x, 1330, q)
        dan_nhan(c, t, .08, 480, 540, "ĐO REN TRƯỚC", mau=DO, co=108)
    else:
        u = t - b; m = May(c, kf(u, (0, 1.15), (.2, 1.0), (9, 1.05, em))); phong_tam(c, m)
        with m.lop(1): ong_nuoc(c, 700, 1080, 1500); giot_(c, 700, 1130 + 300 * ((t * .8) % 1) ** 2, .8); rang_rac(c, 730, 860, .9 + .2 * math.sin(t * 9)); nv(c, "G", 330, 1990, 1200, t, "chi_phai", mat="nghi", nx=1.2, ny=-.6, quay=.4, bong=False)
        dan_nhan(c, u, .08, 480, 540, "YẾU QUÁ: COI LẠI ỐNG", mau="#F08A3C", co=76)
    toi_goc(c, .4)

def S7(c, t):      # đầy ca, còn bộ râu
    s1 = luc(1, 0) - .05; g = luc(1, "râu"); m = May(c, kf(t, (0, 1.12), (.2, 1.0), (s1, 1.04, em), (g, 1.06, em), (g + .14, 1.14), (9, 1.18, em)), kf(t, (0, 540), (g, 540), (g + .14, 560)), kf(t, (0, 960), (g, 960), (g + .14, 1010))); phong_tam(c, m)
    with m.lop(1):
        X0 = 440 if t < s1 else kf(t, (s1, 440), (s1 + .2, 340)); J = nv(c, "T", X0, 1960, 1250, t, "len_phai" if t < s1 else "tay_hong", ("len_phai", s1), mat="cuoi" if t < g else "soc", dt="nhun" if t < s1 else "dung", nx=0 if t < s1 else 1.2, bong=False); rau(c, J, 1250, t); X, Y = J["tay"][1]; dan(c, ca(1.0), X + 20, Y - 60, .8, 6 * math.sin(t * 7)); van_nuoc(c, t, X, Y - 150, 170, 7) if t < s1 else None
        if t > s1 - .02: h = nay((t - s1) / .28, 1.2); nv(c, "G", 800 + 420 * (1 - h), 1970, 1060, t, "chi_trai", mat="nghi", nx=-1.2, quay=-.4, bong=False)
        ong_nuoc(c, 860, 420, 600); hang(c, "sen_dung", 860, 500, 220); tia_nuoc(c, t, 860, 600, 150, 300, 7, .7, .1) if t < s1 else None
    dan_nhan(c, t, luc(0, "Mất"), 420, 540, "MẤT CÓ 3 GIÂY!", mau=XANH, co=88, den=s1); dan_nhan(c, t, g - .1, 440, 540, "CÒN BỘ RÂU NÀY?!", mau=DO, co=80); toi_goc(c, .5)

def S8(c, t):
    canh_ket(c, t, lambda c, k: hang(c, "sen_doi", 480, 1110, 500 + 26 * k, 2 * math.sin(t * 2)), luc(0, "Đầu"), luc(0, "giỏ"), ("TẮM NHỎ TỪNG GIỌT", "GỬI ĐỨA"), "ĐẦU VÒI TĂNG ÁP", nen_="nha", co1=78, co2=86)
CANH = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
TIENG = [(0, 0, 0, "giat_minh", .8, .3), (0, 0, 0, "bop", .7), (0, 0, .7, "bong_bong", .8), (0, 0, "nào", "de", .6), (0, 1, (0, -.05), "vut", .8), (0, 1, "hôm", "dong_ho", .8), (0, 1, "Chờ", "tho_dai", .8), (0, 1, "đầy", "bong_bong", .8), (0, 1, ("cuoi", -.02), "vit", .7),
         (1, 0, (0, -.1), "vut_hoat_hinh", .8), (1, 0, .12, "bop", .7), (1, 0, "đóng", "bop2", .8, -.3), (1, 0, ("đóng", .2), "bop", .8), (1, 0, ("đóng", .4), "bop2", .8, .3), (1, 0, "hết", "xuoc_dia", .7), (1, 0, ("cuoi", -.1), "bong_bong", .8),
         (2, 0, .05, "vut_ngan", .7), (2, 0, .33, "phet", 1.0), (2, 0, "giấm", "bong_bong", .8), (2, 0, "một", "dong_ho", .9), (2, 0, "chà", "vai", 1.0), (2, 0, "nhẹ", "vai2", .9), (2, 0, ("cuoi", -.1), "ding", .8),
         (3, 0, (0, -.12), "vut", .9), (3, 0, .34, "bich", .8), (3, 0, .38, "lap_lanh", .9), (3, 0, "vặn", "chit", .9), (3, 0, "một", "vut_ngan", .8), (3, 0, "ngàn", "bong_no", .8), (3, 0, "xíu", "lap_lanh", .7),
         (4, 0, .03, "chup", .6), (4, 0, "dồn", "~huyt_len", .5), (4, 0, "vọt", "phet", 1.0), (4, 0, ("vọt", .1), "xe_giay", .5), (4, 0, "như", "vut_ngan", .7), (4, 0, ("như", .5), "bop", .8), (4, 0, ("như", .56), "phet", 1.0), (4, 0, ("cuoi", -.03), "len_not", .7),
         (5, 0, .03, "hit_ha", .7), (5, 0, "hết", "chit", 1.0), (5, 0, "cỡ", "chit", .8), (5, 1, (0, -.05), "giat_minh", .8, .3), (5, 1, ("Từ", .15), "bich_nang", 1.1), (5, 1, ("Từ", .17), "phet", 1.2), (5, 1, ("Từ", .3), "vut2", .9), (5, 1, ("cuoi", .3), "vit", .8),
         (6, 0, .05, "bat_nay", .9), (6, 0, "mốt", "bop", .8, -.3), (6, 0, "bảy", "bop2", .8, .3), (6, 0, "Nguồn", "vut_ngan", .7), (6, 0, "quá", "bong_bong", .8), (6, 0, "ống", "ben", .7), (6, 0, ("cuoi", -.02), "bop", .6),
         (7, 0, .03, "chum_choe", .7), (7, 0, "Mất", "ding", .8), (7, 0, "ba", "bong_no", .8), (7, 1, (0, -.05), "xuoc_dia", .8), (7, 1, "râu", "no_tram", .9), (7, 1, ("râu", .02), "bop2", .8), (7, 1, ("cuoi", .1), "ken_buon", .9),
         (8, 0, (0, -.12), "vut", .9), (8, 0, .15, "bop", .8), (8, 0, "từng", "bong_bong", .8), (8, 0, ("Đầu", -.05), "chum_choe", .7), (8, 0, ("Đầu", .06), "bong_no", .8), (8, 0, ("giỏ", -.15), "bop", .8), (8, 0, "giỏ", "tien", 1.0), (8, 0, ("cuoi", .1), "cuoi_be", .7)]
NEN_TIENG = {8: ("nen_pho", .4)}
NHAC = {0: "bua", 1: "cang", 2: "vui", 5: "bua", 6: "vui", 7: "bua", 8: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
