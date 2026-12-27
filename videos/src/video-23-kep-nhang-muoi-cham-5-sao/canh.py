"""Kẹp nhang muỗi: con muỗi đi chấm sao nhà Đời như chấm quán ăn."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .1, (0, "cuoi"): .15, (3, 1): .15, (3, "cuoi"): .1, (7, 1): .15, (7, "cuoi"): .5, (8, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 4: ("quet", -1), 6: ("chui", 480, 900), 8: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
def muoi(c, x, y, k, t, mat="vui", rot=0.0, gio=None, bung=1.0, noi=None):      # muỗi khách khó tính, đội nón phê bình ẩm thực
    n = float(TALK["X"][min(NF - 1, max(0, int(GT * FPS_)))]) if noi is None else noi; v = math.sin(t * 70); y += 14 * math.sin(t * 7)
    canh = "".join(g_(f'<ellipse cx="{sg*110}" cy="-60" rx="120" ry="44" fill="#DDF1FA" fill-opacity=".8" stroke="{MUC}" stroke-width="6"/>', f"rotate({sg*(-14+26*v):.1f} 0 -20)") for sg in (-1, 1))
    chan = "".join(p_(f"M{sg*50} {40+i*26} q{sg*(60+i*6)} {-26+5*math.sin(t*9+i)} {sg*(74+i*8)} {46+6*math.sin(t*8+i)}", v=9) for sg in (-1, 1) for i in range(3))
    than = c_(0, 84, 58 * bung, "#8B6FB8", 7, 78) + p_(f"M{-52*bung} 60 Q0 80 {52*bung} 60 M{-56*bung} 92 Q0 114 {56*bung} 92 M{-44*bung} 124 Q0 144 {44*bung} 124", s="#6A4F98", v=11)
    moi = p_("M0 -14 L-6 46 L0 62 L6 46 Z", "#F7C9A8", 6)
    dau = c_(0, -62, 80, "#A58ACF") + c_(-32, -76, 28, "#FFFFFF", 6) + c_(32, -76, 28, "#FFFFFF", 6) + c_(-28, -72, 11, MUC, 0) + c_(36, -72, 11, MUC, 0) + (p_("M-62 -108 L-14 -96 M62 -108 L14 -96", v=10) if mat == "gian" else p_("M-60 -112 Q-34 -126 -10 -112 M60 -112 Q34 -126 10 -112", v=9)) + c_(-58, -46, 12, "#F08AA8", 0) + c_(58, -46, 12, "#F08AA8", 0)
    mieng = p_(f"M-26 -30 Q0 {-22+34*n:.0f} 26 -30 Q0 -34 -26 -30 Z", "#8E2F45", 6) if n > .08 else p_("M-24 -32 Q0 -16 24 -32" if mat == "vui" else "M-24 -20 Q0 -36 24 -20", v=8)
    non = p_("M-58 -128 H58 V-150 Q92 -160 84 -192 Q74 -222 40 -212 Q26 -240 0 -238 Q-26 -240 -40 -212 Q-74 -222 -84 -192 Q-92 -160 -58 -150 Z", "#FFFFFF") + p_("M-58 -146 H58", s="#D8D2C6", v=7)
    rau = p_("M-50 -130 Q-90 -170 -110 -160 M50 -130 Q90 -170 110 -160", v=8); c.save(); c.translate(x, y); c.rotate(rot + 3 * math.sin(t * 5)); c.scale(k, k); sv(c, rau + canh + chan + than + dau + mieng + moi + non); 
    if gio: gio(c)
    c.restore()
@lru_cache(None)
def sao_(sang=True): return lop_svg(p_("M60 6 L76 42 L114 46 L86 72 L94 110 L60 90 L26 110 L34 72 L6 46 L44 42 Z", VANG if sang else "#C9CDD6"), 120, 118)
def nam_sao(c, t, t0, x, y, n, k=1.0, buoc=.12):
    for i in range(5):
        if t > t0 + buoc * i: dan(c, sao_(i < n), x + 128 * k * (i - 2), y, k * nay((t - t0 - buoc * i) / .25, 2.6), 6 * math.sin(t * 5 + i))
def khoi(c, x, y, t, k=1.0):                                       # khói nhang lượn lên
    for i in range(5): u = (t * .5 + i / 5) % 1; c.drawCircle(x + 34 * k * math.sin(t * 2 + u * 7), y - 420 * k * u, (14 + 46 * u) * k, skia.Paint(AntiAlias=True, Color=skia.Color(235, 235, 245, int(150 * (1 - u) * min(1, u * 8))), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9)))
@lru_cache(None)
def xo(): return lop_svg(p_("M60 120 C60 -10 380 -10 380 120", v=20) + p_("M60 120 C60 -10 380 -10 380 120", s="#C9CDD6", v=9) + p_("M30 120 L80 460 Q84 486 110 486 H330 Q356 486 360 460 L410 120 Z", "#F0525A") + p_("M72 170 L112 440", s="#FF9AA0", v=14) + c_(220, 120, 190, "#7FC7DE", VIEN, 46), 440, 500)
def lang_quang(c, x, y, k, t, i): sv(c, p_(f"M0 0 q{12*math.sin(t*9+i):.0f} 18 0 34 q{-12*math.sin(t*9+i):.0f} 16 0 32", s=MUC, v=19) + p_(f"M0 0 q{12*math.sin(t*9+i):.0f} 18 0 34 q{-12*math.sin(t*9+i):.0f} 16 0 32", s="#8B6FB8", v=9) + c_(0, -4, 17, "#A58ACF", 5) + c_(-6, -6, 4, MUC, 0) + c_(6, -6, 4, MUC, 0), x, y + 8 * math.sin(t * 5 + i), k, 20 * math.sin(t * 4 + i))
@lru_cache(None)
def khoanh(): return lop_svg(c_(150, 70, 138, "none", 0) + "".join(f'<ellipse cx="150" cy="70" rx="{r}" ry="{r*.42:.0f}" fill="none" stroke="{MUC}" stroke-width="17"/><ellipse cx="150" cy="70" rx="{r}" ry="{r*.42:.0f}" fill="none" stroke="#3E8E57" stroke-width="8"/>' for r in (134, 92, 50)) + c_(286, 70, 12, "#FF6A3C", 5), 304, 140)
@lru_cache(None)
def banh_mi(): return lop_svg(p_("M20 130 C10 60 90 30 200 34 C320 24 440 50 440 124 C440 176 350 190 230 188 C110 194 28 180 20 130 Z", "#E8A552") + p_("M110 60 Q140 90 128 120 M200 48 Q232 82 220 114 M296 50 Q326 82 312 114", s="#B97228", v=11) + p_("M60 88 Q120 54 210 52", s="#FBD28C", v=10), 460, 210)

def S0(c, t):      # muỗi chấm năm sao; Đời ngó lên
    s1 = luc(1, 0) - .05; b = luc(0, "buffet"); m = May(c, kf(t, (0, 1.0), (b, 1.06, em), (b + .16, 1.16), (s1, 1.2, em), (s1 + .2, 1.0), (9, 1.05, em)), 520, kf(t, (0, 960), (b, 960), (b + .16, 1000), (s1, 1000), (s1 + .2, 960))); nen(c, m, "phong", 1500, 8, toi=60)
    with m.lop(1):
        if t < s1:
            muoi(c, 480, 1080, 1.8, t, "vui"); nam_sao(c, t, .02 if t > 0 else -1, 480, 1440, 5, 1.15, .16)
            if t > b: dan(c, bong_thoai("Mở cửa suốt đêm!", co=56), 660, 840, nay((t - b - .3) / .25, 1.8)) if t > b + .3 else None
        else: nv(c, "T", 330, 1960, 1330, t, "tay_hong", mat="soc", nx=1.4, ny=-1.6, dau=5, quay=.3, bong=False); muoi(c, 740, 860, .95, t, "vui"); nam_sao(c, t, 0, 740, 610, 5, .45, 0)
    dan(c, nhan("NHÀ NÀY 5 SAO!", "ĐÁNH GIÁ TỪ KHÁCH:", mau=DO, co=108), 480, 530, nay((t + .14) / .3, 2)) if t < s1 else dan_nhan(c, t, luc(1, "đứa"), 480, 1360, "AI ĐÁNH GIÁ VẬY?!", mau="#8B6FB8", co=90); toi_goc(c, .7)

def S1(c, t):      # xô nước đọng
    a = luc(0, "nước"); d = luc(0, "đẻ"); m = May(c, kf(t, (0, 1.1), (.22, 1.0), (a, 1.02, em), (a + .2, 1.22), (9, 1.28, em)), kf(t, (0, 540), (a, 540), (a + .2, 520)), kf(t, (0, 960), (a, 960), (a + .2, 1180))); nen(c, m, "hem", 1500, 8, toi=50)
    with m.lop(1):
        nv(c, "G", 270, 1980, 1150, t, "chi_phai", mat="gian", nx=1.3, ny=1.2, quay=.4, bong=False); bong_san(c, 690, 1720, 240, 34); dan(c, xo(), 690, 1720, 1.05, neo=(.5, .97))
        for i in range(6): lang_quang(c, 560 + 52 * i, 1310 + 14 * (i % 2), .8 * nay((t - a - .08 * i) / .25, 1.6), t, i) if t > a + .08 * i else None
        muoi(c, 790, 1080, .62, t, "vui", noi=0) if t > a - .1 else None
    dan_nhan(c, t, a, 480, 540, "XÔ NƯỚC ĐỌNG", mau="#3C8FD0", co=98, den=d); dan_nhan(c, t, d, 480, 540, "Ổ MUỖI Ở ĐÂY!", mau=DO, co=100); toi_goc(c, .6)

def S2(c, t):      # đổ nước, mỗi tuần một lần
    d = luc(0, "đổ") - .1; m = May(c, kf(t, (0, 1.1), (.22, 1.0), (9, 1.06, em)), 480, 1000)
    with m.lop(.45): nen_mau(c, t, "#E3F5E8", "#8FD3A6", .5, 480, 900)
    with m.lop(1):
        g = -108 * em((t - d) / .4); sv(c, p_("M-300 0 H1500", v=12) + p_("M60 30 H400 M560 60 H860", s="#6FBF8A", v=12), 0, 1560, bong=False)
        if t > d + .22:
            q = min(1, (t - d - .22) / .3); z = 10 * math.sin(t * 24); sv(c, p_(f"M0 0 C-60 20 {-110+z} 120 {-120+z} {560*q:.0f} H{20-z} C{10} 200 40 90 50 40 Z", "#7FC7DE") + p_(f"M-30 60 Q{-70+z} 160 {-70+z} {500*q:.0f}", s="#DDF3F8", v=12), 400, 1010)
            for i in range(5): u = ((t - d) * 1.6 + i * .2) % 1; lang_quang(c, 350 - 30 * math.sin(i * 2), 1030 + 470 * u, .7, t, i)
        dan(c, xo(), 600, 950, .92, g); tay_minh(c, 800, 1010 if t > d + .2 else 860, 2.1, -30, "nam", "G")
        for i in range(7): dan(c, nhan(str(i + 2) if i < 6 else "CN", mau="#FFFFFF" if i < 6 else DO, chu=MUC if i < 6 else "#FFFFFF", co=46, xoay=0), 120 + 120 * i, 1400, .95 * nay((t - .05 * i) / .22, 1.8)) if .05 * i < t < d + .1 else None
        if t > luc(0, "một"): dan(c, dau_tich(), 780, 720, 1.4 * nay((t - luc(0, "một")) / .25, 2.6))
    dan_nhan(c, t, .08, 480, 540, "MỖI TUẦN 1 LẦN", "MẸO KHỎI MUA", mau=XANH, co=96, den=luc(0, "nước")); dan_nhan(c, t, luc(0, "nước"), 480, 540, "ĐỔ NƯỚC ĐỌNG", mau=XANH, co=104); toi_goc(c, .4)

def S3(c, t):      # cắm nhang vô bánh mì
    s1 = luc(1, 0) - .05; b = luc(0, "bánh"); m = May(c, kf(t, (0, 1.08), (b, 1.12, em), (b + .16, 1.34), (s1, 1.38, em), (s1 + .2, 1.0), (9, 1.06, em)), kf(t, (0, 480), (s1, 480), (s1 + .2, 540)), kf(t, (0, 960), (b, 960), (b + .16, 1160), (s1, 1160), (s1 + .2, 960)), 0, lac(t, s1, .3, 12)); nen(c, m, "phong", 1500, 8)
    with m.lop(1):
        nv(c, "T", 470 if t < s1 else kf(t, (s1, 470), (s1 + .2, 290)), 1840, 1250, t, "len_troi" if t < s1 else "tay_hong", ("len_troi", s1), mat="cuoi" if t < s1 else "soc", ny=.6, dt="nhun" if t < s1 else "dung", bong=False)
        if t > s1 - .02: h = nay((t - s1) / .28, 1.3); nv(c, "G", 790 + 460 * (1 - h), 1900, 1130, t, "chi_trai", mat="gian", nx=-1.2, ny=1, quay=-.4, bong=False)
        ban_go(c, 1500); x = 480; dan(c, banh_mi(), x, 1450, 1.1); sv(c, p_("M0 0 V-170", v=15) + p_("M0 0 V-170", s="#C9CDD6", v=6), x + 20, 1400); dan(c, khoanh(), x + 20, 1220, 1.25, 4 * math.sin(t * 3)); khoi(c, x + 190, 1200, t, .8)
        for i in range(12):
            u = (t * 1.1 + i * .083) % 1; sv(c, r_(-10, -6, 20, 12, "#A6A2A0", 5, 4), x - 150 + 27 * i, 1240 + 250 * u * u, min(1, 6 * u), 90 * u + i * 40)
        if t > s1: [sv(c, c_(0, 0, 30 + 12 * (i % 3), "#A6A2A0", 5, 11), x - 330 + 95 * i, 1530 + 14 * (i % 2), nay((t - s1 - .04 * i) / .2, 1.6)) for i in range(8)]
    dan_nhan(c, t, b, 480, 540, "CẮM VÔ BÁNH MÌ?!", mau="#F08A3C", co=92, den=s1); dan_nhan(c, t, luc(1, "Tàn"), 480, 540, "TÀN RỚT ĐẦY BÀN!", mau=DO, co=88); toi_goc(c, .6)

def S4(c, t):
    k = luc(0, "kẹp"); h = luc(0, "khay")
    canh_buc(c, t, lambda c, y, q: (hang(c, "kep", 480, 905 + y, 600, 0, sx=1 - q * .4, sy=1 + q), khoi(c, 700, 800 + y, t, .8) if t > .5 else None), k, "#FFF0E0", "#F6BE8E", buc("#E0703C", "#A3451C", 300))
    vong_song(c, t, k + .1, 520, 800, 110, DO, 22, .7); vong_song(c, t, h + .1, 480, 1090, 300, DO, 22, .7, ry=110)
    dan_nhan(c, t, .35, 480, 520, "XÀI CÁI NÀY", mau=DO, co=100, den=k); dan_nhan(c, t, k, 480, 520, "KẸP GIỮ KHOANH NHANG", mau="#5C6BC0", co=72, den=h); dan_nhan(c, t, h, 480, 1370, "KHAY HỨNG TÀN", mau=XANH, co=96); toi_goc(c, .4)

def S5(c, t):      # ba bước
    b, d = luc(0, "kẹp") - .05, luc(0, "đặt") - .05; m = May(c, kf(t, (0, 1.12), (.22, 1.0), (b, 1.02, em), (b + .16, 1.3), (d, 1.34, em), (d + .2, .96), (9, 1.0, em)), kf(t, (0, 480), (b, 480), (b + .16, 520), (d, 520), (d + .2, 480)), kf(t, (0, 980), (b, 980), (b + .16, 880), (d, 880), (d + .2, 980)))
    with m.lop(.8): nen_mau(c, t, "#FFF6E4", "#F3D9A8", 0, 480, 900); sv(c, r_(-500, 1330, 2200, 1200, "#D79B62", 0) + r_(-500, 1330, 2200, 40, "#EBB77F", 0, 0), bong=False)
    with m.lop(1):
        z = 5 * math.sin(t * 8) * (t < b); bong_san(c, 480, 1370, 310, 50); hang(c, "kep", 480, 1385 - (40 * tat(t, d + .25, .3) if t > d else 0), 660, z, neo=(.5, .97))
        if t < b: tay_minh(c, 330 + 20 * math.sin(t * 8), 790, 2.0, 26, "nam", "G"); mui_ten_cong(c, 330, 720, .9, 0, NGOC)
        elif t < d: tay_minh(c, 660, 1000, 2.0, -34, "chi", "G"); vong_song(c, t, b + .1, 520, 910, 110, DO, 22, .7)
        else: khoi(c, 740, 1010, t, .8); sv(c, r_(-330, -10, 660, 36, "#7FB4E3", 14) + r_(-50, -4, 100, 24, "#E6F6E0", 12, 4) + c_(6 * math.sin(t * 3), 8, 10, XANH, 3), 480, 1480, nay((t - d - .1) / .25, 1.6)); dan(c, dau_tich(), 780, 1480, nay((t - d - .3) / .25, 2.6))
    dan_nhan(c, t, .08, 480, 540, "UỐN CÁI CỔ", "BƯỚC 1", mau=XANH, co=100, den=b); dan_nhan(c, t, b, 480, 540, "KẸP NGAY GIỮA", "BƯỚC 2", mau=XANH, co=96, den=d); dan_nhan(c, t, d, 480, 540, "ĐẶT CHỖ BẰNG", "BƯỚC 3", mau=XANH, co=96); toi_goc(c, .4)

def S6(c, t):      # mở cửa sổ, xa rèm
    a = luc(0, "để"); m = May(c, kf(t, (0, 1.12), (.22, 1.0), (a, 1.02, em), (a + .2, 1.1), (9, 1.14, em)), 500, 980); nen(c, m, "phong", 1500, 10, z=1.4)
    with m.lop(1):
        sv(c, r_(-230, -290, 460, 580, "#A96F40", 12) + r_(-200, -260, 400, 520, "#26305F", 6, 5) + c_(90, -150, 44, "#FFF1B5", 0) + p_("M-200 260 V150 H-110 V90 H-30 V180 H70 V120 H150 V260 Z", "#3B477F", 4), 330, 900); mo_ = nay((t - .15) / .4, 1.1)
        for sg in (-1, 1): sv(c, g_(r_(0, -262, 200, 524, "#BFE3EA", 6) + p_("M100 -262 V262 M0 0 H200", v=9) + p_("M30 -220 L30 -60", s="#FFFFFF", v=10), f"translate({sg*200} 0) scale({-sg*(1-1.7*mo_):.3f} 1)"), 330, 900)
        rem = 820; lg = 10 * math.sin(t * 3); sv(c, p_(f"M0 -330 H190 C180 -100 {200+lg} 200 {180+lg} 480 Q150 500 120 480 Q90 500 60 480 Q30 500 {lg} 480 Z", DO) + p_("M50 -320 C44 -80 60 200 50 460 M110 -320 C104 -80 120 200 110 460", s="#C93A46", v=7), rem, 900)
        ban_go(c, 1500); X = kf(t, (0, 700), (a - .1, 700), (a + .25, 260, lambda q: nay(q, 1.1))); bong_san(c, X, 1520, 170, 26); hang(c, "kep", X, 1535, 350, neo=(.5, .97)); khoi(c, X + 130, 1330, t, .7)
        if t > a + .2: mui_ten(c, 480, 1400, 800, 1400, XANH, 20); mui_ten(c, 700, 1400, 460, 1400, XANH, 20)
    dan_nhan(c, t, luc(0, "mở"), 480, 540, "MỞ CỬA SỔ", mau="#3C8FD0", co=108, den=a); dan_nhan(c, t, a, 480, 520, "XA RÈM, XA ĐỒ DỄ CHÁY", mau=DO, co=70); toi_goc(c, .6)

def S7(c, t):      # một sao, khách bỏ về
    s1 = luc(1, 0) - .05; m = May(c, kf(t, (0, 1.12), (.2, 1.0), (s1, 1.05, em), (s1 + .2, 1.0), (9, 1.05, em)), 540, 960, 0, lac(t, .1, .3, 10)); nen(c, m, "hem", 1500, 8, toi=60)
    vali = lambda c: sv(c, p_("M-26 -60 V-90 H26 V-60", v=11) + r_(-66, -60, 132, 110, "#F08A3C", 16) + p_("M-66 -10 H66", v=7), 130, 150, 1.0, 8 * math.sin(t * 8))
    with m.lop(1):
        if t < s1: muoi(c, 440, 1130, 1.7, t, "gian", gio=vali); nam_sao(c, t, .02, 480, 1440, 1, 1.15, .06)
        else:
            u = t - s1; nv(c, "T", 340, 1960, 1330, t, "len_phai", mat="cuoi", dt="nhun", dau=-3, nx=1.2, bong=False); muoi(c, 720 + 150 * u, 900 - 60 * u, max(.35, .95 - .2 * u), t, "gian", rot=-10, gio=vali); hang(c, "kep", 790, 1640, 300, neo=(.5, .97)); khoi(c, 900, 1450, t, .8)
    dan_nhan(c, t, -.05, 480, 530, "MỘT SAO!", mau=DO, co=130, den=s1); dan_nhan(c, t, luc(1, "đừng"), 480, 540, "ĐỪNG GHÉ LẠI!", mau=XANH, co=104); toi_goc(c, .7)

def S8(c, t):
    canh_ket(c, t, lambda c, k: (hang(c, "kep", 480, 1110, 470 + 26 * k), khoi(c, 660, 1030, t, .6)), luc(0, "Kẹp"), luc(0, "giỏ"), ("ĐƯỢC MUỖI CHẤM 5 SAO", "GỬI ĐỨA"), "KẸP NHANG CÓ KHAY", nen_="song", co1=70, co2=76)
CANH = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
TIENG = [(0, 0, 0, "chum_choe", .6), (0, 0, 0, "ding", .8), (0, 0, .18, "ding", .7), (0, 0, .34, "ding", .7), (0, 0, .5, "ding", .8), (0, 0, "buffet", "bong_no", .8), (0, 0, "suốt", "ly", .8), (0, 1, (0, -.05), "xuoc_dia", .8), (0, 1, "đứa", "bop", .8), (0, 1, ("cuoi", 0), "vit", .7),
         (1, 0, (0, -.1), "vut", .9), (1, 0, "nước", "vut_ngan", .8), (1, 0, ("nước", .1), "bong_bong", 1.0), (1, 0, "đọng", "bong_bong", .8, .3), (1, 0, "đẻ", "bong_no", .8), (1, 0, ("cuoi", -.1), "de", .8),
         (2, 0, .05, "bop", .7, -.4), (2, 0, .2, "bop2", .7), (2, 0, .34, "bop", .7, .4), (2, 0, "đổ", "vai", .8), (2, 0, "nước", "phet", 1.0), (2, 0, ("nước", .25), "bong_bong", .9), (2, 0, "một", "ding", .9), (2, 0, ("cuoi", -.05), "len_not", .7),
         (3, 0, .03, "tat_giay", .7), (3, 0, "nhang", "phet", .6), (3, 0, "bánh", "gion", 1.0), (3, 0, ("bánh", .05), "bong_no", .7), (3, 1, (0, -.05), "giat_minh", .8, .3), (3, 1, .1, "no_tram", .7), (3, 1, "Tàn", "rac", 1.0), (3, 1, "bàn", "bop2", .7),
         (4, 0, (0, -.12), "vut", .9), (4, 0, .34, "bich_nang", .8), (4, 0, .38, "lap_lanh", .9), (4, 0, "kẹp", "tach", 1.0), (4, 0, "khay", "ly", .9), (4, 0, ("cuoi", -.05), "len_not", .7),
         (5, 0, .08, "chit", .8), (5, 0, .4, "chit", .6), (5, 0, "kẹp", "tach", 1.0), (5, 0, ("kẹp", .1), "vut_ngan", .7), (5, 0, "đặt", "bich", .9), (5, 0, "bằng", "ding", .9),
         (6, 0, .15, "chit", .9, -.4), (6, 0, "mở", "bop", .7), (6, 0, "sổ", "de", .7), (6, 0, "để", "vut_hoat_hinh", .8), (6, 0, "rèm", "vai", .8, .4), (6, 0, "cháy", "ben", .7), (6, 0, ("cuoi", -.02), "bop2", .7),
         (7, 0, 0, "no_tram", .9), (7, 0, .03, "bong_no", .8), (7, 0, "Khách", "bop", .7), (7, 0, "ăn", "vit", .7), (7, 1, (0, -.05), "chup", .7), (7, 1, "khách", "chuong_ban", .8), (7, 1, "đừng", "bong_no", .7), (7, 1, ("cuoi", -.1), "vut_cao", .8, .5), (7, 1, ("cuoi", .12), "ken_buon", .8),
         (8, 0, (0, -.12), "vut", .9), (8, 0, .15, "bop", .8), (8, 0, "sao", "cuoi_khuc_khich", .6), (8, 0, ("Kẹp", -.05), "chum_choe", .7), (8, 0, ("Kẹp", .06), "bong_no", .8), (8, 0, ("giỏ", -.15), "bop", .8), (8, 0, "giỏ", "tien", 1.0), (8, 0, ("cuoi", .1), "cuoi_be", .7)]
NEN_TIENG = {0: ("nen_de", .4), 1: ("nen_de", .4), 6: ("nen_de", .3), 7: ("nen_de", .4)}
NHAC = {0: "bua", 1: "cang", 2: "vui", 3: "bua", 4: "vui", 7: "bua", 8: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
