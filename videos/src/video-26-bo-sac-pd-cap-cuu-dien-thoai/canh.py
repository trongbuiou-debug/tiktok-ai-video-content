"""Bộ cáp sạc PD 30W: cấp cứu cái điện thoại còn một phần trăm pin."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .08, (0, "cuoi"): .1, (5, 1): .2, (5, "cuoi"): .3, (7, 1): .45, (7, "cuoi"): .6, (8, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("chui", 480, 1000), 4: ("quet", -1), 6: ("quet", 1), 8: ("quet", -1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
@lru_cache(None)
def tuong_bv(): return _mo(r_(0, 0, 1500, 1500, "#E4F4F1", 0, 0) + r_(0, 980, 1500, 520, "#B7E0D8", 0, 0) + r_(0, 960, 1500, 26, "#5FBFAE", 0, 0) + r_(140, 330, 380, 480, "#C9E9F5", 14, 10) + p_("M330 330 V810 M140 560 H520", v=9) + r_(980, 380, 300, 190, "#FFFFFF", 18, 9) + r_(1040, 425, 90, 90, XANH, 10, 0) + p_("M1085 440 V500 M1055 470 H1115", s="#FFFFFF", v=18) + p_("M1160 450 H1250 M1160 490 H1230", s="#9FB8C2", v=12), 1500, 1500, 7)
def benh_vien(c, m, toi=0):
    with m.lop(.5): dan(c, tuong_bv(), 540, 760, 1.25); sv(c, r_(-900, 0, 3000, 1500, "#D5E3E6", 0, 0) + p_("M-900 0 H2100", s="#9FB8C2", v=9), 0, 1600, bong=False)
    if toi: 
        with m.lop(.5): c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, 3400), skia.Paint(Color=skia.Color(30, 40, 90, toi)))
def may(c, x, y, k, t, pin=.01, mat="met", rot=0.0, day=False):      # điện thoại bệnh nhân
    man = "#FFD9D6" if pin < .2 else "#D9F2DD"; mm = DO if pin < .2 else XANH; n = {"met": p_("M66 196 l30 18 M66 214 l30 -18 M152 196 l30 18 M152 214 l30 -18", v=9) + p_("M94 284 Q124 262 154 284", v=9), "vui": p_("M66 212 Q82 190 98 212 M150 212 Q166 190 182 212", v=9) + p_("M86 254 Q124 306 162 254 Z", "#C4424E", 7), "nong": c_(82, 205, 13, MUC, 0) + c_(166, 205, 13, MUC, 0) + c_(124, 280, 16, MUC, 0)}[mat]
    p = r_(74, 70, 92, 46, "#FFFFFF", 9, 6) + r_(168, 84, 10, 18, MUC, 3, 0) + r_(80, 76, max(8, 80 * pin), 34, mm, 5, 0); a = r_(8, 8, 230, 440, "#2B2F45", 34) + r_(24, 30, 214 - 16, 396, man, 20, 4) + p + n + (r_(100, 446, 46, 16, "#8C93A8", 4, 5)); sv(c, g_(a, "translate(-123 -228)"), x, y, k, rot)
def cang(c, x, y, t, k=1.0):                                       # băng ca có bánh
    sv(c, r_(-330, 0, 660, 62, "#FFFFFF", 26) + r_(-330, 50, 660, 26, "#5FBFAE", 10) + p_("M-240 76 L-150 230 M240 76 L150 230 M-240 230 L-150 76 M240 230 L150 76", s="#7D869C", v=14) + r_(-280, 224, 560, 18, "#7D869C", 8, 5) + "".join(c_(q, 268, 30, "#40393B") + c_(q, 268, 11, "#C9CDD6", 4) + p_(f"M{q} 268 L{q+20*math.cos(t*20):.0f} {268+20*math.sin(t*20):.0f}", s="#C9CDD6", v=5) for q in (-220, 220)) + r_(-316, -44, 130, 56, "#DDF3F7", 24), x, y, k)
def bac_si(c, J, cao, G=True):                                     # ống nghe, gương trán
    s = cao / 1230; X, Y = J["co"]; sv(c, p_("M-62 -8 C-80 90 -40 130 0 132 C40 130 80 90 62 -8 M0 132 V176", v=19) + p_("M-62 -8 C-80 90 -40 130 0 132 C40 130 80 90 62 -8 M0 132 V176", s="#5C6BC0", v=9) + c_(0, 196, 25, "#C9CDD6", 7), X, Y + 20 * s, s)
    X, Y = J["dau"]; sv(c, p_("M-190 26 Q0 -40 190 26", v=27) + p_("M-190 26 Q0 -40 190 26", s="#FFFFFF", v=14) + c_(0, -10, 46, "#DDEAF0", 8) + c_(0, -10, 15, "#8C93A8", 5) + p_("M-26 -26 q8 -12 20 -14", s="#FFFFFF", v=6), X, Y - 158 * s, s)
def dien_tim(c, x, y, k, t, phang=False):
    P = [(i * 16, 0 if phang else (-70 if (i + int(t * 26)) % 13 == 5 else 46 if (i + int(t * 26)) % 13 == 6 else 0)) for i in range(17)]; sv(c, r_(-160, -110, 320, 220, "#22264B", 24) + p_("M" + " L".join(f"{a-128} {b*.8:.0f}" for a, b in P), s="#6BE38F" if not phang else DO, v=9) + p_("M0 110 V160", v=16), x, y, k)
def day_noi(c, x0, y0, x1, y1, v=26, mau="#C9CDD6", vong=200): d = f"M{x0} {y0} C{x0} {y0+vong} {x1} {y1+vong} {x1} {y1}"; sv(c, p_(d, v=v) + p_(d, s=mau, v=v - 13) + p_(d, s="#EDEFF4", v=5, them='stroke-dasharray="6 9"'), bong=False)

def S0(c, t):      # cấp cứu cái điện thoại
    s1 = luc(1, 0) - .05; p = luc(0, "một"); z = 9 * math.sin(t * 30); m = May(c, kf(t, (0, 1.05), (p, 1.1, em), (p + .16, 1.34), (s1, 1.38, em), (s1 + .2, 1.0), (9, 1.06, em)), kf(t, (0, 500), (p, 500), (p + .16, 470), (s1, 470), (s1 + .2, 540)), kf(t, (0, 960), (p, 960), (p + .16, 1160), (s1, 1160), (s1 + .2, 960)), 1.2 * math.sin(t * 17), lac(t, 0, .5, 16)); benh_vien(c, m)
    with m.lop(1):
        do = .5 + .5 * math.sin(t * 11); c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2000, 2900), skia.Paint(Color=skia.Color(240, 60, 60, int(46 * do))))
        nv(c, "T", 260 if t < s1 else kf(t, (s1, 260), (s1 + .25, 170)), 1880, 1230, t, "la_lang", mat="soc" if t > .5 else "buon", nx=1, ny=1.2, bong=False)
        if t > s1 - .02: h = nay((t - s1) / .28, 1.2); J = nv(c, "G", 800 + 460 * (1 - h), 1900, 1130, t, "chi_trai", mat="gian", nx=-1, ny=.6, quay=-.3, bong=False); bac_si(c, J, 1130)
        x = 520 + 12 * math.sin(t * 9); cang(c, x, 1500, t); may(c, x + 40, 1395 + .4 * z, .92, t, .01, "met", -90 + 3 * math.sin(t * 12)); hang(c, "sac1", 830, 1850, 210)
    if t < p: dan(c, chu_to("BÁC SĨ ƠI!", "#FFFFFF", 150), 480, 540, nay((t + .14) / .3, 2.2), -4 + 3 * tat(t, .1, .5) * math.sin(t * 40))
    dan_nhan(c, t, p, 480, 530, "CÒN 1% THÔI!", mau=DO, co=112, den=s1); dan_nhan(c, t, luc(1, "phòng"), 440, 540, "PHÒNG CẤP PIN!", mau=XANH, co=92); toi_goc(c, .6)

def S1(c, t):      # cục sạc đời nào
    y_ = luc(0, "Yếu") - .05; m = May(c, kf(t, (0, 1.12), (.22, 1.0), (y_, 1.03, em), (y_ + .16, 1.26), (9, 1.32, em)), kf(t, (0, 540), (y_, 540), (y_ + .16, 640)), kf(t, (0, 960), (y_, 960), (y_ + .16, 1020))); benh_vien(c, m)
    with m.lop(1):
        J = nv(c, "G", 270, 1930, 1180, t, "chi_phai", mat="nghi" if t < y_ else "gian", nx=1.3, quay=.4, bong=False); bac_si(c, J, 1180)
        lg = 14 * math.sin(t * 6); sv(c, r_(-120, -120, 240, 220, "#CFC3A2", 26) + p_("M-54 -120 V-176 M54 -120 V-176", v=24) + p_("M-54 -124 V-172 M54 -124 V-172", s="#C9CDD6", v=11) + p_("M-50 -30 l30 18 M-50 -12 l30 -18 M22 -30 l30 18 M22 -12 l30 -18", v=9) + p_("M-34 50 Q0 24 34 50", v=9) + r_(-96, 66, 60, 20, "#B5622F", 4, 4, 'transform="rotate(-14 -66 76)"') + p_("M80 -100 q20 40 -8 70", s="#A2936B", v=7), 700, 980, 1.05, lg * .3)
        P = f"M0 0 C20 130 -160 130 {-60+lg} 250 S120 340 40 430"; sv(c, p_(P, v=25) + p_(P, s="#CFC3A2", v=12) + r_(-46, 170, 76, 34, "#F0A24E", 6, 5, 'transform="rotate(30 -8 187)"'), 700, 1090, bong=False); may(c, 740, 1640, .66, t, .01, "met", 6 * math.sin(t * 3))
        if t > y_: u = ((t - y_) * 1.1) % 1; sv(c, p_("M0 -26 L-18 6 H0 L-6 30 L18 -4 H2 Z", VANG, 6), 690 - 30 * u, 1130 + 330 * u, .8 * min(1, 4 * u) * (1 if u < .8 else (1 - u) * 5))
    dan_nhan(c, t, luc(0, "đời"), 480, 540, "CỤC SẠC ĐỜI NÀO?!", mau="#F08A3C", co=82, den=y_); dan_nhan(c, t, y_, 480, 540, "YẾU XÌU HÀ", mau=DO, co=112); toi_goc(c, .5)

def S2(c, t):      # đầy tới 80% là tự chậm lại
    b = luc(0, "tám") - .05; d = luc(0, "chậm"); pin = kf(t, (0, .06), (.3, .06), (b, .8, lambda x: x), (9, .9, lambda x: x)) if t > .3 else .06; m = May(c, kf(t, (0, 1.2), (.25, 1.0), (b, 1.03, em), (b + .16, 1.14), (9, 1.18, em)), 480, 990, 0, lac(t, b, .25, 8))
    with m.lop(.45): nen_mau(c, t, "#E3F5E8" if t < b else "#FFF3C9", "#8FD3A6" if t < b else "#FFD27A", .6, 480, 900)
    with m.lop(1):
        H = 620; y0 = 1400; sv(c, r_(-84, -H - 62, 168, 66, "#5A607C", 16) + r_(-210, -H, 420, H, "#FFFFFF", 48, 11), 480, y0); hh = (H - 44) * pin; c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(292, y0 - H + 22, 668, y0 - 22), 34, 34), True)
        mau = DO if pin < .2 else XANH if pin < .795 else "#F0B02E"; sv(c, p_(f"M-200 0 V{-hh:.0f} Q-100 {-hh-14+10*math.sin(t*9):.0f} 0 {-hh:.0f} T200 {-hh:.0f} V0 Z", mau, 0), 480, y0 - 22, bong=False); toc = 2.4 if t < b else .5
        for i in range(9): u = (t * toc + i / 9) % 1; Y = y0 - 30 - hh * u; c.drawCircle(320 + 40 * i, Y, 9 + 5 * (i % 3), skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, 120)))
        c.restore(); sv(c, p_("M-250 0 H250", s=DO, v=11, them='stroke-dasharray="26 18"'), 480, y0 - 22 - (H - 44) * .8, bong=False); dan(c, chu_to(f"{int(pin*100)}%", "#FFFFFF", 150), 480, 1170)
        if t < b: [sv(c, p_("M0 -40 L-28 8 H0 L-10 46 L28 -8 H4 Z", VANG, 7), (180, 790)[i % 2], 1330 - 540 * ((t * 1.6 + i * .25) % 1), 1.1) for i in range(4)]
        else: q = nay((t - b - .1) / .3, 1.7); sv(c, p_("M-120 0 C-120 -120 120 -120 120 0 Z", "#57A86B") + p_("M-60 -8 L-34 -64 L30 -64 L58 -8", s="#3E8E57", v=8) + c_(158, -26, 40, "#9BD08A") + c_(170, -34, 6, MUC, 0) + "".join(r_(a - 18, -6 + 7 * math.sin(t * 5 + a), 36, 34, "#9BD08A", 14) for a in (-80, 70)), 470 + 20 * (t - b), y0 - H - 66, .95 * q)
    dan_nhan(c, t, .1, 480, 530, "PIN CẠN: NẠP LẸ", mau=XANH, co=94, den=b); dan_nhan(c, t, b, 480, 510, "TỚI 80% TỰ CHẬM LẠI", mau="#F08A3C", co=76); dan(c, dong_nho("Hình minh họa, tùy máy", 28), 480, 1435); toi_goc(c, .4)

def S3(c, t):      # máy nóng: gỡ ốp, đừng để dưới gối
    d = luc(0, "đừng") - .06; g = luc(0, "gỡ")
    if t < d:
        u = em((t - g) / .35); m = May(c, kf(t, (0, 1.12), (.22, 1.0), (9, 1.06, em)), 480, 980)
        with m.lop(.45): nen_mau(c, t, "#FFE8D9" if t < g else "#E3F4F8", "#F59A6A" if t < g else "#8CCBDD", .5, 480, 900)
        with m.lop(1):
            may(c, 480 - 110 * u, 1010, 1.45, t, .5, "nong" if t < g + .2 else "vui", 4 * math.sin(t * (24 if t < g else 3)))
            sv(c, r_(-196, -350, 392, 700, "none", 62, 58).replace(MUC, "#8B6FB8") + r_(-226, -380, 452, 760, "none", 84) + r_(-166, -320, 332, 640, "none", 40), 480 + 210 * u, 1010 + 26 * u, 1, 4 * math.sin(t * (24 if t < g else 3)) + 14 * u); tay_minh(c, 760 + 120 * u, 1150, 2.1, -30, "nam", "G") if t > g - .2 else None
            if t < g + .1: [sv(c, p_("M0 0 q-24 -34 0 -68 t0 -68", s=DO, v=15), 300 + 180 * i, 660 - 40 * ((t * 1.4 + i * .3) % 1), .9) for i in range(3)]
            else: dan(c, dau_tich(), 200, 1330, 1.4 * nay((t - g - .3) / .25, 2.6))
        dan_nhan(c, t, .08, 480, 540, "MÁY NÓNG?", mau=DO, co=112, den=g); dan_nhan(c, t, g, 480, 540, "GỠ ỐP DÀY RA", mau=XANH, co=100)
    else:
        u = t - d; m = May(c, kf(u, (0, 1.15), (.2, 1.0), (9, 1.06, em)), 480, 1040); nen(c, m, "phong", 1500, 9, toi=60)
        with m.lop(1): giuong(c, 1330, "#8E9BD8"); may(c, 640, 1255, .8, t, .5, "nong", 84); goi_xep(c, 150, 1300, 190 + 8 * math.sin(t * 6), 520); [sv(c, p_("M0 0 q-24 -34 0 -68 t0 -68", s=DO, v=15), 300 + 150 * i, 1040 - 40 * ((t * 1.4 + i * .3) % 1), .9) for i in range(3)]; dan(c, dau_tich(False), 480, 900, 2.0 * nay((u - .15) / .25, 2.6))
        dan_nhan(c, u, .05, 480, 540, "ĐỪNG ĐỂ DƯỚI GỐI", mau=DO, co=88)
    toi_goc(c, .4)

def S4(c, t):
    b = luc(0, "ba") - .03; g = luc(0, "chân") - .03; d = luc(0, "dây") - .03
    if t < b: canh_buc(c, t, lambda c, y, q: hang(c, "sac1", 490, 960 + y, 700, 2 * math.sin(t * 2), sx=1 - q * .3, sy=1 + q), 9e9, "#E6ECFF", "#9DB0F2", buc("#5C6BC0", "#39458C", 300)); dan_nhan(c, t, .35, 480, 540, "CỨU TINH NÈ!", mau=DO, co=108)
    elif t < d:
        m = May(c, kf(t, (b, 1.25), (b + .2, 1.0), (g, 1.03, em), (g + .16, 1.16), (9, 1.2, em)), 480, 980)
        with m.lop(.45): nen_mau(c, t, "#E6ECFF", "#9DB0F2", 1, 480, 960)
        with m.lop(1): hang(c, "cuc", 480, 1000, 620, 2 * math.sin(t * 3)); vong_song(c, t, g + .1, 450, 890, 190, DO, 24, .7)
        dan_nhan(c, t, b, 480, 540, "30W", mau=DO, co=140, den=g); dan_nhan(c, t, g, 480, 540, "CHÂN GẬP GỌN", mau="#5C6BC0", co=98)
    else:
        u = t - d; m = May(c, kf(u, (0, 1.3), (.2, 1.05), (9, 1.14, em)), 480, 1000)
        with m.lop(.45): nen_mau(c, t, "#E6ECFF", "#9DB0F2", 1, 480, 960)
        with m.lop(1): hang(c, "day", 480, 1030, 640, 3 * math.sin(t * 3))
        dan_nhan(c, u, .02, 480, 540, "DÂY BỌC DÙ", mau=XANH, co=112)
    toi_goc(c, .4)

def S5(c, t):      # Đời đòi sạc luôn cho mình
    s1 = luc(1, 0) - .05; n = luc(1, "ngủ"); m = May(c, kf(t, (0, 1.1), (.2, 1.0), (s1, 1.05, em), (n, 1.07, em), (n + .14, 1.24), (9, 1.3, em)), kf(t, (0, 540), (n, 540), (n + .14, 600)), kf(t, (0, 960), (n, 960), (n + .14, 1000))); benh_vien(c, m)
    with m.lop(1):
        J = nv(c, "T", 310, 1950, 1290, t, "chi_phai" if False else "tay_hong", mat="buon" if t < s1 else "soc", nx=1.2, dau=5 * math.sin(t * 4), bong=False); X, Y = J["dau"]
        day_noi(c, X - 60, Y - 190, 60, 1250, 30, vong=-330); hang(c, "cuc", 130, 1350, 230); sv(c, r_(-30, -46, 60, 72, "#F7F5F0", 12) + r_(-17, 26, 34, 26, "#C9CDD6", 4), X - 60, Y - 196, 1, 8)
        for i in range(3): a = -2.4 + i * .8; sv(c, p_("M0 -26 L-18 6 H0 L-6 30 L18 -4 H2 Z", VANG, 6), X - 60 + 130 * math.cos(a), Y - 220 + 110 * math.sin(a), .9 * abs(math.sin(t * 9 + i)))
        J = nv(c, "G", 790, 1960, 1120, t, "tay_hong" if t < s1 else "chi_trai", ("tay_hong", s1), mat="nghi" if t < s1 else "gian", nx=-1.2, quay=-.4, bong=False); bac_si(c, J, 1120)
    dan_nhan(c, t, luc(0, "cho"), 460, 540, "SẠC LUÔN CHO TUI!", mau="#5C6BC0", co=82, den=s1); dan_nhan(c, t, n, 440, 540, "ĐI NGỦ DÙM!", mau=DO, co=112); toi_goc(c, .5)

def S6(c, t):      # hai đầu Type C, coi máy có hợp
    k = luc(0, "coi") - .06; m = May(c, kf(t, (0, 1.12), (.22, 1.0), (k, 1.03, em), (k + .16, 1.1), (9, 1.14, em)), 480, 980)
    dau_c = r_(-46, -120, 92, 150, "#F7F5F0", 20) + r_(-32, -196, 64, 80, "#C9CDD6", 26) + r_(-16, -186, 32, 14, "#5A607C", 7, 0)
    with m.lop(.45): nen_mau(c, t, "#FFF6E4", "#F6CE8B", .5, 480, 900)
    with m.lop(1):
        if t < k: 
            q = nay((t - .1) / .3, 1.6); d = "M-250 40 C-250 330 250 330 250 40"; sv(c, p_(d, v=52) + p_(d, s="#C9CDD6", v=36) + p_(d, s="#EDEFF4", v=12, them='stroke-dasharray="10 12"') + g_(dau_c, "translate(-250 40)") + g_(dau_c, "translate(250 40)"), 480, 1010, q); [vong_song(c, t, luc(0, "hai") + .15 * i, x, 860, 110, DO, 20, .8) for i, x in enumerate((230, 730))]; [dan(c, chu_to("C", VANG, 120), x, 700, nay((t - luc(0, "hai") - .12 * i) / .25, 2.4)) for i, x in enumerate((230, 730)) if t > luc(0, "hai") + .12 * i]
        else:
            u = t - k; q = _01((u - .3) / .3)
            sv(c, r_(-170, -420, 340, 470, "#2B2F45", 44) + r_(-148, -400, 296, 424, "#BFE3EA", 28, 4) + r_(-44, 26, 88, 26, "#11142B", 13, 5), 250, 1010); sv(c, dau_c, 250, 1300 - 60 * q); dan(c, dau_tich(), 250, 800, 1.5 * nay((u - .55) / .25, 2.6))
            sv(c, r_(-170, -420, 340, 470, "#2B2F45", 44) + r_(-148, -400, 296, 424, "#FFD9D6", 28, 4) + r_(-70, 34, 140, 11, "#11142B", 5, 3), 710, 1010); sv(c, dau_c, 710 + (12 * math.sin(t * 40) if q >= 1 and u < 1.6 else 0), 1300 - 18 * q); dan(c, dau_tich(False), 710, 800, 1.5 * nay((u - .75) / .25, 2.6))
    dan_nhan(c, t, .08, 480, 540, "HAI ĐẦU ĐỀU TYPE C", mau="#5C6BC0", co=78, den=k); dan_nhan(c, t, k, 480, 520, "COI MÁY CÓ HỢP HÔNG", mau=DO, co=74); toi_goc(c, .4)

def S7(c, t):      # máy đầy pin, tới lượt Đời nằm băng ca
    s1 = luc(1, 0) - .22; u_ = luc(0, "Ủa"); m = May(c, kf(t, (0, 1.12), (.2, 1.0), (s1, 1.03, em), (s1 + .25, 1.22), (9, 1.3, em)), kf(t, (0, 540), (s1, 540), (s1 + .25, 420)), kf(t, (0, 960), (s1, 960), (s1 + .25, 1150))); benh_vien(c, m, 0 if t < s1 else 50)
    with m.lop(1):
        if t < s1:
            J = nv(c, "G", 330, 1950, 1230, t, "len_phai" if t < u_ else "tay_hong", ("len_phai", u_), mat="cuoi" if t < u_ else "nghi", nx=0 if t < u_ else 2 * math.sin(t * 7), dt="nhun" if t < u_ else "dung", bong=False); bac_si(c, J, 1230); may(c, 730, 1090 - 20 * abs(math.sin(t * 7)), 1.0, t, 1.0, "vui", 6 * math.sin(t * 6)); hang(c, "sac1", 730, 1530, 330)
        else:
            u = t - s1; X = 440 + 700 * (1 - ra(u / .35)); J = nv(c, "G", 655, 1720, 960, t, "la_lang", mat="soc", nx=-1.3, ny=.8, quay=-.4, bong=False); bac_si(c, J, 960); cang(c, X, 1480, t * (u < .4), 1.12); dau_nam(c, X - 30, 1385, 1.05, 4 + 2 * math.sin(t * 3), "met", chop=.9, noi=noi_muc("T", GT)); chan_men(c, X - 40, 1486, t, "#5FBFAE", 190); hang(c, "sac1", X - 250, 1700, 230); q = nay((u - .5) / .25, 2)
            if u > .5: sv(c, r_(-90, -46, 180, 92, "#FFFFFF", 18) + r_(92, -20, 18, 40, MUC, 5, 0) + r_(-76, -32, 26, 64, DO, 7, 0), X - 170, 1010, q * (1 + .06 * math.sin(t * 12)))
    dan_nhan(c, t, .1, 480, 540, "MÁY ĐẦY PIN!", mau=XANH, co=108, den=u_); dan_nhan(c, t, u_, 480, 540, "ỦA, ÔNG ĐÂU?", mau="#5C6BC0", co=100, den=s1); dan_nhan(c, t, luc(1, "một"), 440, 540, "TUI CÒN 1%", mau=DO, co=118); toi_goc(c, .6)

def S8(c, t):
    canh_ket(c, t, lambda c, k: hang(c, "sac3", 480, 1120, 580 + 30 * k, 2 * math.sin(t * 2)), luc(0, "Bộ"), luc(0, "giỏ"), ("PIN ĐỎ MỚI KIẾM SẠC", "GỬI ĐỨA"), "BỘ SẠC PD 30W", nen_="caphe", co1=74, co2=92)
CANH = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
TIENG = [(0, 0, 0, "giat_minh", .9, -.3), (0, 0, 0, "coi", .5), (0, 0, .2, "xe_giay", .6), (0, 0, "một", "bong_no", .8), (0, 0, ("một", .02), "no_tram", .8), (0, 1, (0, -.05), "vut", .9, .4), (0, 1, "Đưa", "xe_giay", .6), (0, 1, "phòng", "chuong_ban", .8), (0, 1, ("cuoi", -.05), "bop", .7),
         (1, 0, (0, -.1), "vut", .8), (1, 0, .15, "bop", .7), (1, 0, "đời", "xuoc_dia", .7), (1, 0, "vậy", "ben", .7), (1, 0, "Yếu", "~huyt_xuong", .7), (1, 0, "xìu", "chit", .8), (1, 0, ("cuoi", -.05), "vit", .7),
         (2, 0, (0, -.1), "vut_hoat_hinh", .8), (2, 0, .3, "~huyt_len", .5), (2, 0, "lẹ", "len_not", .8), (2, 0, "tám", "ding", .9), (2, 0, ("tám", .1), "bong_no", .7), (2, 0, "tự", "de", .6), (2, 0, "chậm", "tho_dai", .7), (2, 0, ("cuoi", -.02), "bop2", .6),
         (3, 0, .03, "phet", .7), (3, 0, "gỡ", "bat_nay", 1.0), (3, 0, ("gỡ", .15), "nem", .8), (3, 0, "dày", "ding", .8), (3, 0, "đừng", "chup", .7), (3, 0, ("đừng", .2), "bop2", .9), (3, 0, "gối", "vai2", .9), (3, 0, ("cuoi", -.02), "ben", .6),
         (4, 0, (0, -.12), "vut", .9), (4, 0, .34, "bich", .8), (4, 0, .38, "lap_lanh", .9), (4, 0, "ba", "bong_no", .9), (4, 0, "chân", "tach", 1.0), (4, 0, "gọn", "tach", .8), (4, 0, "dây", "vai", .9), (4, 0, "dù", "len_not", .7),
         (5, 0, .05, "tach", .9, -.3), (5, 0, .3, "chum_choe", .5), (5, 0, "tui", "bop", .8), (5, 1, (0, -.05), "xuoc_dia", .8), (5, 1, "ngủ", "no_tram", .9), (5, 1, ("ngủ", .02), "bop2", .8), (5, 1, ("cuoi", .05), "vit", .7),
         (6, 0, (0, -.1), "vut", .8), (6, 0, .12, "bop", .8), (6, 0, "hai", "ding", .7, -.3), (6, 0, ("hai", .15), "ding", .7, .3), (6, 0, "coi", "chup", .7), (6, 0, ("coi", .55), "tach", 1.0, -.3), (6, 0, ("coi", .75), "ben", .8, .3), (6, 0, ("cuoi", -.05), "bop2", .6),
         (7, 0, .03, "chum_choe", .8), (7, 0, "đầy", "len_not", .8), (7, 0, "Ủa", "xuoc_dia", .6), (7, 0, "đâu", "bop", .7), (7, 1, (0, -.22), "xe_giay", .8), (7, 1, (0, .1), "tho_dai", .8), (7, 1, "một", "no_tram", .9), (7, 1, ("cuoi", .1), "ken_buon", .9),
         (8, 0, (0, -.12), "vut", .9), (8, 0, .15, "bop", .8), (8, 0, "đỏ", "cuoi_khuc_khich", .6), (8, 0, ("Bộ", -.05), "chum_choe", .7), (8, 0, ("Bộ", .06), "bong_no", .8), (8, 0, ("giỏ", -.15), "bop", .8), (8, 0, "giỏ", "tien", 1.0), (8, 0, ("cuoi", .1), "cuoi_be", .7)]
NEN_TIENG = {8: ("nen_quan", .5)}
NHAC = {0: "cang", 1: "bua", 2: "vui", 5: "bua", 6: "vui", 7: "bua", 8: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
