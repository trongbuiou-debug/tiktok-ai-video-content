"""Quạt cầm tay: bản tin thời tiết có nơi rất nóng, Đời chảy thành vũng."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .1, (0, "cuoi"): .15, (5, 0): 0, (5, 1): .25, (7, 1): .35, (7, "cuoi"): .5, (8, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {2: ("chui", 420, 900), 4: ("quet", 1), 6: ("quet", -1), 8: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
def mat_troi(c, x, y, k, t, gian=True):                          # ông mặt trời cười nham nhở
    b = "".join(g_(p_("M0 -96 L-20 -66 H20 Z", "#FF9F2E", 6), f"rotate({a + t * 40:.1f})") for a in range(0, 360, 30)) + c_(0, 0, 64, VANG) + c_(-22, -8, 8, MUC, 0) + c_(22, -8, 8, MUC, 0) + (p_("M-38 -30 L-12 -20 M38 -30 L12 -20", v=8) if gian else "") + p_("M-28 18 Q0 50 28 18 Z", "#FFFFFF", 6); sv(c, b, x, y, k, 5 * math.sin(t * 6))
@lru_cache(None)
def bang_tin(): return lop_svg(r_(10, 10, 860, 620, "#BFE3EA", 34, 14) + p_("M120 430 C180 350 170 250 280 230 C330 130 470 150 500 220 C600 200 680 280 640 370 C720 420 690 520 600 520 C520 590 380 560 330 530 C230 560 120 520 120 430 Z", "#F6E3B4") + p_("M180 470 C300 420 360 480 430 400 C500 330 560 370 660 330", s="#7FB4E3", v=22), 880, 640)
@lru_cache(None)
def nhiet_ke(): return lop_svg(r_(52, 10, 56, 380, "#FFFFFF", 28) + c_(80, 410, 58, DO) + p_("M112 70 h20 M112 130 h20 M112 190 h20 M112 250 h20 M112 310 h20", v=7), 180, 480)
def giot(c, x, y, k, mat="vui", nghieng=0, mau="#7FD3F0"):
    m = p_("M-16 22 Q0 38 16 22", v=7) if mat == "vui" else p_("M-16 32 Q0 16 16 32", v=7) if mat == "buon" else c_(0, 28, 9, MUC, 0); sv(c, p_("M0 -66 C28 -22 46 0 46 28 A46 46 0 0 1 -46 28 C-46 0 -28 -22 0 -66 Z", mau) + p_("M-26 24 C-28 10 -20 -2 -12 -14", s="#FFFFFF", v=8) + c_(-15, 8, 6, MUC, 0) + c_(15, 8, 6, MUC, 0) + m, x, y, k, nghieng)
def gio(c, t, x, y, dai, n=4, cao=60, mau="#FFFFFF", sang=1):     # vệt gió lượn
    for i in range(n):
        u = (t * 1.5 + i / n) % 1; a = x + sang * dai * u; sv(c, p_(f"M0 0 q{26*sang} -22 {52*sang} 0 t{52*sang} 0 t{52*sang} 0", s=mau, v=11), a, y + (i - (n - 1) / 2) * cao, math.sin(math.pi * u), bong=False)
def vung_nuoc(c, x, y, r, t): sv(c, p_(f"M{-r} 0 C{-r} {-r*.24} {-r*.4} {-r*.3+4*math.sin(t*4):.0f} 0 {-r*.26} S{r} {-r*.2} {r*1.04} 0 S{r*.5} {r*.3+4*math.sin(t*3):.0f} 0 {r*.24} S{-r} {r*.22} {-r} 0 Z", "#9ADFF2") + p_(f"M{-r*.6} {-r*.08} Q{-r*.3} {-r*.18} 0 {-r*.15}", s="#FFFFFF", v=10), x, y)

def S0(c, t):      # bản tin thời tiết, quạt làm mic
    s1 = luc(1, 0) - .05; nn = luc(0, "rất"); m = May(c, kf(t, (0, 1.0), (nn - .05, 1.06, em), (nn + .15, 1.3), (s1, 1.34, em)), kf(t, (0, 540), (nn, 540), (nn + .15, 620)), kf(t, (0, 960), (nn, 960), (nn + .15, 1000)), 0, lac(t, nn, .4, 14))
    if t < s1:
        with m.lop(.45): nen_mau(c, t, "#4A63C8", "#1E2B66", .7, 540, 860)
        with m.lop(1):
            dan(c, bang_tin(), 480, 780, 1.0); a, b, d = luc(0, "sáng"), luc(0, "trưa"), luc(0, "chiều")
            for i, (t0, x, y) in enumerate(((a, 200, 720), (b, 430, 600), (d, 680, 700))): k = nay((t - t0) / .28, 2); mat_troi(c, x, y, (.62 + .16 * i) * k, t + i) if t > t0 else None
            dan(c, nhiet_ke(), 830, 930, .95); h = kf(t, (0, 110), (nn, 200, em), (nn + .3, 330)); sv(c, r_(-15, -h, 30, h, DO, 14, 0), 830, 1115, .95, bong=False)
            J = nv(c, "G", 330, 1830, 1200, t, "xoe_phai", mat="cuoi" if t < nn else "soc", dt="nhun", nx=.3, bong=False); X, Y = J["dau"]; hang(c, "quat", X + 185, Y + 190, 210, -14, neo=(.4, .3))
            sv(c, r_(-300, 0, 1700, 700, "#33438F", 0) + r_(-300, 0, 1700, 34, "#5B73D8", 0, 0), 0, 1310, bong=False)
        dan(c, nhan("DỰ BÁO THỜI TIẾT", "SÀI GÒN HÔM NAY", mau="#D9304A", co=78, xoay=0), 440, 1400, 1) if t < nn else None
        dan(c, chu_to("RẤT NÓNG!", VANG, 150), 460, 540, nay((t - nn) / .25, 2.6), -4 + 5 * tat(t, nn, .5) * math.sin(t * 40)) if t > nn else None
    else:
        u = t - s1; m = May(c, kf(u, (0, 1.25), (.2, 1.08), (9, 1.14, em)), 520, 980); nen(c, m, "hem", 1500, 8)
        with m.lop(1):
            c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2000, 2900), skia.Paint(Color=skia.Color(255, 150, 40, 60))); mat_troi(c, 800, 620, 1.35, t); nv(c, "T", 440, 2010, 1330, t, "len_phai", mat="met", dau=8 + 3 * math.sin(t * 2), than=4, bong=False)
            for i in range(5): v = (t * .7 + i * .2) % 1; giot(c, (250, 380, 520, 600, 330)[i], 1000 + 600 * v, .42 * min(1, v * 5), "vui")
        dan_nhan(c, u, .15, 480, 540, "CÓ NƠI = CHỖ NÀY", mau="#F08A3C", co=84)
    toi_goc(c, .6)

def S1(c, t):      # chảy thành vũng
    v = luc(0, "vũng"); h = kf(t, (0, 60), (v, 640, em), (9, 700, em)); m = May(c, kf(t, (0, 1.05), (v, 1.0, em), (v + .2, 1.16), (9, 1.2, em)), kf(t, (0, 540), (v, 540), (v + .2, 480)), kf(t, (0, 960), (v, 960), (v + .2, 1080)), 0, lac(t, v, .35, 14)); nen(c, m, "hem", 1500, 8)
    with m.lop(1):
        nv(c, "G", 800, 1780, 960, t, "la_lang", mat="soc", nx=-1.4, ny=1, quay=-.3, bong=False)
        vung_nuoc(c, 370, 1600, 230 + h * .3, t); c.save(); c.clipRect(skia.Rect.MakeLTRB(-400, -400, 1400, 1600)); c.translate(370, 1600); c.scale(1 + h / 2600, 1); nv(c, "T", 0, h + 40, 1180, t, "xoe", mat="met", dau=7 * math.sin(t * 2), bong=False, noi=0); c.restore()
        vung_nuoc(c, 370, 1625, 90 + h * .12, t + 1); hang(c, "quat", 610, 1690, 120, 70)
        for i in range(3): u = (t * .8 + i * .33) % 1; giot(c, 250 + 120 * i, 1180 + 380 * u, .35 * min(1, 4 * u))
    dan_nhan(c, t, v - .05, 480, 540, "CHẢY THÀNH VŨNG!", mau=DO, co=86); toi_goc(c, .7)

def S2(c, t):      # chui vô làn da: có gió thì giọt bay, đứng gió thì giọt chen chúc
    d = luc(0, "Đứng"); g = t < d; m = May(c, kf(t, (0, 1.2), (.3, 1.0), (d, 1.03, em), (d + .2, 1.12), (9, 1.16, em)), 500, 1000, 0, lac(t, d, .25, 8))
    with m.lop(.45): nen_mau(c, t, "#DDF3F8" if g else "#FFD9B0", "#7CCBE6" if g else "#F08A3C", 0, 500, 900)
    with m.lop(1):
        sv(c, p_("M-300 60 Q540 -90 1400 60 V900 H-300 Z", "#FFD3AE", 9) + p_("M-300 170 Q540 20 1400 170 V900 H-300 Z", "#F9BE93", 0) + "".join(c_(x, 210 - 40 * math.sin((x + 300) / 1700 * 3.14), 11, "#E09A6C", 0) for x in range(-100, 1300, 130)), 0, 1140, bong=False)
        if g:
            hang(c, "quat", 820, 930, 240); gio(c, t, 690, 860, 640, 5, 62, "#FFFFFF", -1)
            for i in range(6): u = (t * .62 + i / 6) % 1; q = max(0, u - .35) / .65; giot(c, 660 - 105 * i + 60 - 260 * q, 1030 - 400 * q * q, 1.05 * min(1, u * 6) * (1 - q), "vui", -20 * q)
        else:
            u = t - d
            for i in range(11): q = nay((u - .05 * i) / .25, 1.6); x = 90 + 84 * i; giot(c, x + 4 * math.sin(t * 20 + i), 1050 - 80 * (i % 2) - 8 * abs(math.sin(t * 5 + i)), .92 * q, "buon", 6 * math.sin(t * 9 + i)) if u > .05 * i else None
    dan_nhan(c, t, luc(0, "bay"), 480, 540, "MỒ HÔI BAY = MÁT", mau=NGOC, co=88, den=d); dan_nhan(c, t, d, 480, 540, "ĐỨNG GIÓ = ĐỌNG LẠI", mau=DO, co=80); dan(c, dong_nho("Hình minh họa", 28), 480, 1430); toi_goc(c, .4)

@lru_cache(None)
def khan_co(): return lop_svg(p_("M20 40 C120 110 280 110 380 40 L408 100 C300 190 100 190 -8 100 Z", "#8FD3E8") + p_("M30 90 L10 300 L96 312 L112 140 Z", "#8FD3E8") + p_("M18 262 L100 274 M22 232 L102 244", s="#FFFFFF", v=9), 420, 330)
def S3(c, t):      # mẹo khăn ướt
    q_ = luc(0, "quạt"); m = May(c, kf(t, (0, 1.12), (.22, 1.0), (q_, 1.04, em), (q_ + .2, 1.18), (9, 1.22, em)), kf(t, (0, 540), (q_, 540), (q_ + .2, 500)), kf(t, (0, 960), (q_, 960), (q_ + .2, 980))); nen(c, m, "caphe", 1500, 8)
    with m.lop(1):
        J = nv(c, "T", 380, 1990, 1330, t, "tay_hong", mat="met" if t < luc(0, "gáy") else "cuoi", nx=1, dau=5 * math.sin(t * 3), bong=False); X, Y = J["co"]; dan(c, khan_co(), X, Y + 10 - 260 * (1 - ra((t - .1) / .3)), 1.0 * nay((t - .05) / .25, 1.4), neo=(.5, .3))
        for i in range(3): u = (t * .9 + i / 3) % 1; giot(c, X - 130 + 20 * i, Y + 250 + 160 * u, .26 * min(1, 5 * u) * (1 - u * .3))
        if t > q_ - .1: hang(c, "quat", 800 + 400 * (1 - nay((t - q_ + .1) / .3, 1.3)), 1000, 260, 4 * math.sin(t * 3)); gio(c, t, 640, 900, 380, 4, 80, "#FFFFFF", -1)
    dan_nhan(c, t, .1, 480, 540, "KHĂN ƯỚT SAU GÁY", "MẸO MÁT LẸ", mau=XANH, co=82, den=q_); dan_nhan(c, t, q_, 480, 540, "RỒI QUẠT!", mau=XANH, co=120); toi_goc(c, .5)

def S4(c, t):
    b = luc(0, "nhỏ"); g = luc(0, "chỉnh")
    canh_buc(c, t, lambda c, y, q: hang(c, "quat", 490, 870 + y, 330, 3 * math.sin(t * 2), sx=1 - q * .5, sy=1 + q), b, "#E3F6F4", "#8AD6CF", buc("#35B5AC", "#1E7F78", 300))
    if t > g: 
        k = int((t - g) * 3.2) % 4 + 1; [sv(c, r_(-22, -40 - 34 * i, 44, 40 + 34 * i, XANH if i < k else "#C9CDD6", 10), 210 + 62 * i, 1330, nay((t - g - .04 * i) / .25, 2)) for i in range(4)]; gio(c, t, 330, 740, 330, 2 + k // 2, 74, "#FFFFFF", -1)
    dan_nhan(c, t, .35, 480, 540, "BẠN ĐI ĐƯỜNG", mau=DO, co=96, den=b); dan_nhan(c, t, b, 480, 540, "NHỎ BẰNG BÀN TAY", mau="#5C6BC0", co=84, den=g); dan_nhan(c, t, g, 480, 540, "CHỈNH MẠNH, NHẸ", mau=NGOC, co=88); toi_goc(c, .4)

def S5(c, t):      # giọng người máy trước quạt
    s1 = luc(1, 0) - .05; m = May(c, kf(t, (0, 1.2), (s1, 1.34, em), (s1 + .2, 1.0), (9, 1.04, em)), kf(t, (0, 520), (s1, 520), (s1 + .2, 540)), kf(t, (0, 900), (s1, 900), (s1 + .2, 960)), 0, (3 * math.sin(t * 90), 0) if t < s1 else (0, 0)); nen(c, m, "phong", 1500, 8)
    with m.lop(1):
        x = 330; z = 3 * math.sin(t * 70) if t < s1 else 0; nv(c, "T", x + z, 1960, 1330, t, "tay_hong", mat="cuoi" if t < s1 else "nghi", nx=1.5, dau=-5 + z, quay=.4, bong=False); hang(c, "quat", 770 if t < s1 else kf(t, (s1, 770), (s1 + .2, 600)), 950, 250, 3 * math.sin(t * 60) * (t < s1))
        if t < s1:
            gio(c, t, 640, 900, 300, 4, 80, "#FFFFFF", -1)
            for i in range(5): u = (t * 1.3 + i / 5) % 1; dan(c, chu_to("A", (VANG, "#7FD3F0")[i % 2], 130), 600 + 260 * u, 1290 + 50 * math.sin(i * 2 + t * 9) + 60 * u, (.5 + .7 * u) * min(1, (1 - u) * 4), 20 * math.sin(t * 20 + i))
        else: h = nay((t - s1) / .28, 1.2); nv(c, "G", 800 + 460 * (1 - h), 1990, 1180, t, "xoe", mat="nghi", nx=0, bong=False)
    dan_nhan(c, t, luc(0, "người"), 480, 540, "TUI LÀ NGƯỜI MÁY!", mau="#5C6BC0", co=84, den=s1); dan_nhan(c, t, luc(1, "trò"), 480, 540, "AI CŨNG VẬY", mau=DO, co=100); toi_goc(c, .6)

@lru_cache(None)
def du_(): return lop_svg(p_("M400 90 V1000", v=34) + p_("M400 90 V1000", s="#C98B57", v=20) + p_("M20 330 C40 120 220 20 400 20 S760 120 780 330 Q716 270 653 330 Q590 270 527 330 Q463 270 400 330 Q337 270 273 330 Q210 270 147 330 Q84 270 20 330 Z", DO) + p_("M273 330 C280 160 330 60 400 24 C470 60 520 160 527 330 Q463 270 400 330 Q337 270 273 330 Z", "#FFF6E4", 6), 800, 1010)
@lru_cache(None)
def ly_nuoc(): return lop_svg(p_("M20 30 H180 L160 270 Q158 284 144 284 H56 Q42 284 40 270 Z", "#E6F6FB") + p_("M30 100 H170 L156 262 Q154 274 142 274 H58 Q46 274 44 262 Z", "#9ADFF2", 0) + r_(60, 116, 44, 44, "#FFFFFF", 8, 5, 'transform="rotate(12 82 138)"') + r_(100, 150, 44, 44, "#FFFFFF", 8, 5, 'transform="rotate(-10 122 172)"') + p_("M120 10 L104 150", s=DO, v=14), 200, 300)
def S6(c, t):
    q_ = luc(0, "Quạt"); u_ = luc(0, "uống"); m = May(c, kf(t, (0, 1.12), (.22, 1.0), (q_, 1.03, em), (q_ + .2, 1.14), (9, 1.18, em)), 520, kf(t, (0, 960), (q_, 960), (q_ + .2, 1000)))
    if t < q_:
        nen(c, m, "song", 1500, 8)
        with m.lop(1):
            mat_troi(c, 790, 560, 1.0, t); dan(c, du_(), 420, 640, .98 * nay((t + .02) / .3, 1.3), 2 * math.sin(t * 2), neo=(.5, .02)); nv(c, "G", 360, 1990, 1120, t, "xoe_phai", mat="vui", nx=.5, bong=False); dan(c, ly_nuoc(), 690, 1330, 1.15 * nay((t - u_) / .28, 1.8), 4 * math.sin(t * 4)) if t > u_ else None
        dan_nhan(c, t, .1, 480, 540, "VÔ BÓNG MÁT", mau=XANH, co=104, den=u_); dan_nhan(c, t, u_, 480, 540, "UỐNG NƯỚC", mau="#3C8FD0", co=110)
    else:
        with m.lop(.45): nen_mau(c, t, "#FFF3C9", "#FFD27A", .7, 480, 900)
        with m.lop(1):
            hang(c, "quat", 260, 1090, 250, 3 * math.sin(t * 3)); dan(c, chu_to("≠", DO, 190), 480, 1050, nay((t - q_ - .1) / .25, 2)); may_ = r_(-190, -80, 380, 170, "#F7F5F0", 30) + p_("M-160 50 H160", v=9) + c_(140, -40, 9, XANH, 4) + p_("M-120 -46 H-20", s="#C9CDD6", v=10); sv(c, may_, 710, 1000, nay((t - q_ - .05) / .28, 1.7)); gio(c, t, 640, 1190, 120, 2, 60, "#9ADFF2")
            pass
        dan_nhan(c, t, q_ + .02, 480, 540, "KHÔNG PHẢI MÁY LẠNH", mau="#F08A3C", co=76)
    toi_goc(c, .4)

def S7(c, t):      # phơi đồ thì mưa tới
    s1 = luc(1, 0) - .3; m = May(c, kf(t, (0, 1.1), (.2, 1.0), (s1, 1.04, em), (s1 + .2, 1.0), (9, 1.05, em)), 540, 960, 0, lac(t, s1 + .05, .5, 18)); nen(c, m, "nha", 1500, 8, toi=int(95 * _01((t - s1) / .25)))
    with m.lop(1):
        sv(c, p_("M-200 760 Q540 830 1300 760", v=14) + p_("M-200 760 Q540 830 1300 760", s="#E9DFC9", v=5), bong=False)
        for i, (x, mau) in enumerate(((620, "#FFC93C"), (850, "#7FB4E3"))): sv(c, p_("M-70 0 L-120 60 L-84 92 L-70 76 V220 H70 V76 L84 92 L120 60 L70 0 Q0 40 -70 0 Z", mau) + r_(-64, -22, 18, 44, "#C98B57", 4, 5) + r_(46, -22, 18, 44, "#C98B57", 4, 5), x, 806 - 4 * i, 1.0, 7 * math.sin(t * 3 + i) + (14 * math.sin(t * 9) if t > s1 else 0))
        nv(c, "T", 300, 1990, 1330, t, "len_phai" if t < s1 else "xoe", ("len_phai", s1), mat="cuoi" if t < s1 else "soc", ny=-.5 if t < s1 else -1.8, dt="nhun" if t < s1 else "dung", bong=False); hang(c, "quat", 80, 1500, 130, -10)
        if t > luc(1, 0) - .05: h = nay((t - luc(1, 0) + .05) / .28, 1.2); sv(c, p_("M0 0 V-420", v=22) + p_("M0 0 V-420", s="#C9CDD6", v=10) + p_("M-300 -330 C-260 -520 260 -520 300 -330 Q225 -380 150 -330 Q75 -380 0 -330 Q-75 -380 -150 -330 Q-225 -380 -300 -330 Z", "#5C6BC0"), 960 + 500 * (1 - h), 1330, 1.12, 5); J = nv(c, "G", 790 + 500 * (1 - h), 1990, 1120, t, "xoe_trai", mat="nghi", nx=0, bong=False); X, Y = J["dau"]; hang(c, "quat", X - 150, Y + 330, 165, 14, sx=-1, neo=(.4, .3))
    if t > s1: mua_roi(c, t, 110)
    loe_trang(c, .8 * tat(t, s1, .25)); dan_nhan(c, t, .15, 480, 540, "MÁT RỒI, PHƠI ĐỒ!", mau=XANH, co=84, den=s1); dan_nhan(c, t, luc(1, "Tin"), 480, 540, "TIN MỚI: MƯA!", mau="#D9304A", co=104); toi_goc(c, .7)

def S8(c, t):
    canh_ket(c, t, lambda c, k: hang(c, "quat", 480, 1080, 285 + 14 * k, 3 * math.sin(t * 2)), luc(0, "Quạt"), luc(0, "giỏ"), ("RA ĐƯỜNG LÀ ƯỚT", "GỬI ĐỨA"), "QUẠT CẦM TAY MINI", nen_="benthanh", co1=84, co2=80)
CANH = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
TIENG = [(0, 0, 0, "chum_choe", .7), (0, 0, 0, "bop", .8), (0, 0, "sáng", "bop", .8, -.4), (0, 0, "trưa", "bop2", .8), (0, 0, "chiều", "bop", .9, .4), (0, 0, ("rất", -.05), "vut_ngan", .8), (0, 0, "rất", "bong_no", .9), (0, 0, ("rất", .02), "no_tram", .8), (0, 1, (0, -.06), "xuoc_dia", .8), (0, 1, .4, "tho_dai", .7), (0, 1, "nơi", "ben", .6),
         (1, 0, 0, "giat_minh", .8, .3), (1, 0, .3, "bong_bong", .7, -.3), (1, 0, "chảy", "~huyt_xuong", .7), (1, 0, "vũng", "phet", .9, -.3), (1, 0, ("vũng", .05), "bong_no", .7), (1, 0, ("cuoi", -.05), "bong_bong", .6),
         (2, 0, (0, -.1), "vut", .9), (2, 0, .1, "vut2", .5), (2, 0, "bay", "len_not", .8), (2, 0, "người", "bong_bong", .6), (2, 0, "mát", "lap_lanh", .7), (2, 0, "Đứng", "xuoc_dia", .7), (2, 0, ("Đứng", .12), "bop2", .8, -.3), (2, 0, ("Đứng", .34), "bop", .8), (2, 0, ("Đứng", .55), "bop2", .8, .3), (2, 0, ("cuoi", -.05), "de", .7),
         (3, 0, .05, "vut_ngan", .7), (3, 0, .2, "phet", .9), (3, 0, "gáy", "ding", .8), (3, 0, ("quạt", -.1), "vut", .9, .4), (3, 0, "quạt", "bung_tay", .8), (3, 0, "mát", "len_not", .7),
         (4, 0, (0, -.12), "vut", .9), (4, 0, .34, "bich", .8), (4, 0, .38, "lap_lanh", .9), (4, 0, "nhỏ", "bop", .9), (4, 0, "chỉnh", "tach", 1.0), (4, 0, "mạnh", "tach", 1.0), (4, 0, "nhẹ", "ding", .8),
         (5, 0, 0, "~boing", .6), (5, 0, .5, "vut2", .5, -.4), (5, 0, "người", "bop", .8), (5, 0, "máy", "ben", .7), (5, 1, (0, -.05), "chup", .8), (5, 1, "trò", "bop", .8), (5, 1, ("cuoi", 0), "vit", .8),
         (6, 0, .03, "bung_tay2", .8), (6, 0, "bóng", "bop", .7), (6, 0, "uống", "ly", .9, .3), (6, 0, "nước", "bong_bong", .7), (6, 0, "Quạt", "xuoc_dia", .6), (6, 0, ("Quạt", .1), "bop2", .8), (6, 0, "máy", "ben", .6),
         (7, 0, .03, "hit_ha", .8), (7, 0, "phơi", "vai", .9, .3), (7, 0, "đồ", "bop", .7), (7, 1, (0, -.3), "no_tram", 1.1), (7, 1, (0, -.24), "bich_nang", .9), (7, 1, "Tin", "bong_no", .8), (7, 1, ("cuoi", .08), "ken_buon", .9),
         (8, 0, (0, -.12), "vut", .9), (8, 0, .15, "bop", .8), (8, 0, "ướt", "phet", .7), (8, 0, ("Quạt", -.05), "chum_choe", .7), (8, 0, ("Quạt", .06), "bong_no", .8), (8, 0, ("giỏ", -.15), "bop", .8), (8, 0, "giỏ", "tien", 1.0), (8, 0, ("cuoi", .1), "cuoi_be", .7)]
NEN_TIENG = {1: ("nen_pho", .4), 8: ("nen_pho", .5)}
NHAC = {0: "cang", 1: "bua", 2: "vui", 5: "bua", 6: "vui", 7: "bua", 8: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
