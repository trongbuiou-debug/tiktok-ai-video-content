"""Máy hút bụi cầm tay: úp bàn phím rớt ra nguyên dĩa cơm tấm."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .12, (0, "cuoi"): .15, (5, 1): .1, (5, "cuoi"): .35, (7, 1): .1, (7, "cuoi"): .45, (8, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 3: ("quet", -1), 6: ("quet", 1), 8: ("quet", -1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
@lru_cache(None)
def ban_phim(lung=False):
    b = r_(10, 10, 980, 330, "#4A4F6A", 34, 9)
    if lung: b += r_(60, 50, 880, 250, "#3D4260", 20, 5) + "".join(c_(x, y, 20, "#22264B", 5) for x in (90, 910) for y in (80, 270)) + r_(400, 130, 200, 90, "#C9CDD6", 8, 5) + p_("M430 160 H570 M430 188 H530", s="#8C93B8", v=8)
    else:
        for i in range(4): b += "".join(r_(40 + 71 * j + 10 * (i % 2), 34 + 72 * i, 60, 60, ("#F7F5F0", "#E4E8F2", "#FFD27A", "#8FD3E8")[0 if (i * 5 + j * 3) % 9 else 2 + i % 2], 12, 4) for j in range(12 if i % 2 else 13)) if i < 3 else r_(40, 250, 130, 60, "#E4E8F2", 12, 4) + r_(184, 250, 520, 60, "#F7F5F0", 12, 4) + r_(718, 250, 232, 60, "#E4E8F2", 12, 4)
    return lop_svg(b, 1000, 350)
@lru_cache(None)
def suon(): return lop_svg(p_("M30 120 C10 40 90 8 170 20 C260 30 320 70 300 130 C286 178 200 190 130 184 C70 180 40 160 30 120 Z", "#B5622F") + p_("M70 66 L120 160 M130 44 L186 172 M196 44 L246 158", s="#6E3516", v=11) + p_("M40 126 C20 134 -4 120 4 100 C12 84 34 92 38 106", "#FFF6E4") + p_("M80 40 Q150 20 220 40", s="#E09A5C", v=8), 330, 200)
@lru_cache(None)
def trung(): return lop_svg(p_("M20 90 C0 40 60 4 110 16 C170 0 220 50 200 100 C210 150 130 172 100 150 C50 164 20 130 20 90 Z", "#FFFFFF") + c_(108, 86, 40, "#FFB82E") + p_("M88 72 Q98 58 114 62", s="#FFFFFF", v=8), 220, 175)
@lru_cache(None)
def dua_leo(): return lop_svg(c_(60, 60, 50, "#CDEBB0") + c_(60, 60, 50, "none", 12) + p_("M60 60 m-24 0 a24 24 0 1 0 48 0 a24 24 0 1 0 -48 0", s="#9CCB77", v=6) + "".join(c_(60 + 22 * math.cos(a), 60 + 22 * math.sin(a), 5, "#FFFDF0", 0) for a in range(0, 6)), 120, 120)
@lru_cache(None)
def dia(day=3): 
    b = c_(330, 120, 320, "#FFFFFF", 8, 100) + c_(330, 112, 240, "#EAF2F6", 5, 70)
    if day > 0: b += p_("M150 110 C150 20 240 -20 320 -14 C420 -20 500 30 506 110 C470 160 200 160 150 110 Z", "#FFFDF0") + "".join(p_(f"M{x} {y} l12 5", s="#D9CDB0", v=6) for x, y in ((230, 40), (290, 20), (350, 34), (410, 50), (250, 80), (330, 76), (400, 90), (470, 96)))
    return lop_svg(g_(b, "translate(0 30)"), 660, 260)
def dia_com(c, x, y, k, rot=0.0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); dan(c, dia(), 0, 0); dan(c, trung(), 110, -70, .8, 8); dan(c, suon(), -70, -46, .95, -6); [dan(c, dua_leo(), 170 + 46 * i, 20 + 6 * i, .6) for i in range(3)]; c.restore()
MV = ("#FFD27A", "#F0A24E", "#D98B57", "#FFF1C9")
def vun(c, x, y, k, i=0, mat="vui", rot=0.0):                       # bé vụn
    m = p_("M-14 16 Q0 30 14 16", v=6) if mat == "vui" else c_(0, 20, 8, MUC, 0); sv(c, p_(("M-40 0 L-22 -36 L20 -38 L42 -4 L26 34 L-20 36 Z", "M-38 10 L-30 -28 L8 -40 L40 -18 L36 24 L0 40 Z")[i % 2], MV[i % 4], 6) + c_(-13, -4, 5, MUC, 0) + c_(13, -4, 5, MUC, 0) + m, x, y, k, rot)
@lru_cache(None)
def vo_chan(): return lop_svg(p_("M60 10 H160 V170 C160 200 180 210 220 214 C268 220 268 290 214 292 H110 C70 290 56 262 58 220 Z", "#FF8FA3") + p_("M60 44 H160 M60 76 H160", s="#FFFFFF", v=14) + p_("M200 214 C190 240 194 274 210 290", s="#E0607A", v=8) + r_(52, 4, 116, 34, "#FFFFFF", 12), 280, 305)
def gio_hut(c, t, x, y, n=4):                                       # vạch bị hút về (x, y) từ bên trái
    for i in range(n): u = (t * 2.2 + i / n) % 1; a = (i - (n - 1) / 2) * 130; sv(c, p_(f"M{-420*(1-u)-60:.0f} {a*(1-u):.0f} L{-420*(1-u)+50*(1-u):.0f} {a*(1-u)*.86:.0f}", s="#FFFFFF", v=11), x, y, bong=False)

def S0(c, t):      # úp bàn phím, rớt ra cả dĩa cơm
    s1 = luc(1, 0) - .05; r_t = luc(0, "rớt"); com = luc(0, "cơm"); m = May(c, kf(t, (0, 1.0), (com, 1.05, em), (com + .16, 1.25), (s1, 1.28, em), (s1 + .2, 1.0), (9, 1.05, em)), kf(t, (0, 540), (com, 540), (com + .16, 490), (s1, 490), (s1 + .2, 540)), kf(t, (0, 960), (com, 960), (com + .16, 1160), (s1, 1160), (s1 + .2, 960)), 0, lac(t, com, .4, 16)); nen(c, m, "phong", 1500, 8)
    with m.lop(1):
        J = nv(c, "G", 400 if t < s1 else kf(t, (s1, 400), (s1 + .2, 270)), 1770, 1130, t, "xoe", mat="soc" if t < s1 else "nghi", ny=1.6 if t < s1 else 0, nx=0 if t < s1 else 1.3, bong=False); (a, b), (d, e) = J["tay"]; kx, ky = (a + d) / 2, (b + e) / 2 + 60; z = 6 * math.sin(t * 38) * (t < com)
        if t > s1 - .02: h = nay((t - s1) / .28, 1.2); nv(c, "T", 760 + 460 * (1 - h), 1850, 1330, t, "len_phai", mat="cuoi", nx=-1, ny=1.4, dt="nhun", bong=False)
        ban_go(c, 1500)
        P = [(0, suon, -70, .95), (.12, trung, 100, .85), (.2, dua_leo, 200, .7), (.26, dua_leo, -210, .7)]
        if t < com:
            dan(c, dia(0), kx, 1500, .98)
            for i, (q, L, dx, k) in enumerate(P): u = _01((t + .35 - q) / (com + .1)); y = ky + 60 + (1450 - ky) * u * u; dan(c, L(), kx + dx, min(1440, y), k, 240 * u)
            for i in range(26): u = (t * 1.5 + i * .137) % 1; sv(c, r_(-9, -5, 18, 10, "#FFFDF0", 5, 4), kx - 260 + 520 * ((i * 37) % 26) / 26, ky + 40 + (1420 - ky) * u * u, 1, i * 40 + 200 * u)
        else: dia_com(c, kx if t < s1 else kf(t, (s1, kx), (s1 + .2, 430)), 1470, 1.0 + .16 * tat(t, com, .35))
        dan(c, ban_phim(True), kx + z, ky, .66, -4 + z * .5); hang(c, "hut", 790 if t < s1 else 860, 1560, 300, neo=(.5, .97))
    dan_nhan(c, t, -.12, 480, 540, "TRONG NÀY CÓ GÌ?!", mau=VANG, chu=MUC, co=92, den=luc(0, "nguyên")); dan_nhan(c, t, luc(0, "nguyên"), 480, 540, "NGUYÊN DĨA CƠM TẤM!", mau=DO, co=76, den=s1); dan_nhan(c, t, luc(1, "sườn"), 480, 540, "SƯỜN THÁNG TRƯỚC?!", mau="#F08A3C", co=78); toi_goc(c, .6)

def S1(c, t):      # vừa ăn vừa gõ, rồi cắt ngang bàn phím
    l = luc(0, "vụn") - .06
    if t < l:
        m = May(c, kf(t, (0, 1.12), (.2, 1.0), (9, 1.07, em))); nen(c, m, "phong", 1500, 8, toi=70)
        with m.lop(1):
            nv(c, "T", 430, 1830, 1330, t, "tay_hong", mat="cuoi", dt="nhun", ny=1, bong=False); ban_go(c, 1460); dan(c, ban_phim(), 560, 1480, .62, 2 * math.sin(t * 30)); dia_com(c, 200, 1370, .56, 3 * math.sin(t * 5))
            for i in range(7): u = (t * 1.6 + i * .143) % 1; vun(c, 440 + 40 * i - 60 * u, 1130 + 300 * u * u, .4 * min(1, 6 * u), i, rot=200 * u)
        dan_nhan(c, t, .1, 480, 540, "VỪA ĂN VỪA GÕ", mau=DO, co=96)
    else:
        u_ = t - l; k = luc(0, "kẹt"); m = May(c, kf(t, (l, 1.25), (l + .25, 1.0), (k, 1.05, em), (k + .15, 1.25), (9, 1.3, em)), kf(t, (l, 480), (k, 480), (k + .15, 480)), kf(t, (l, 1000), (k, 1000), (k + .15, 960)), 0, lac(t, k, .35, 12))
        with m.lop(.45): nen_mau(c, t, "#E4E8F8", "#9AA6DC", 0, 480, 900)
        with m.lop(1):
            sv(c, r_(-100, 1130, 1300, 260, "#4A4F6A", 0) + r_(-100, 1340, 1300, 60, "#2F3353", 0), bong=False)
            for i, x in enumerate((30, 480, 930)):
                g_k = (t > k and i == 1); dy = 60 + 5 * math.sin(t * 50) if g_k else 26 * max(0, math.sin(t * 9 + i * 2)) if i != 1 else 0
                sv(c, r_(-22, 60, 44, 150 - dy, "#C9CDD6", 8, 5) + p_("M-150 100 L-176 -20 Q-180 -60 -140 -60 H140 Q180 -60 176 -20 L150 100 Z", "#FFB3BC" if g_k else "#F7F5F0") + p_("M-130 -36 H130", s="#FFFFFF", v=12), x, 990 + dy)
            for i in range(9): q = _01((t - l - .1 * i) / .5); x = (255, 705)[i % 2] + (-34, 30, 0)[i % 3]; y0 = 1300 - 58 * (i // 2 % 4); vun(c, x, 700 + (y0 - 700) * vo(q), .95, i, "o" if t > k else "vui", 200 * (1 - q)) if q > 0 else None
        dan_nhan(c, t, l + .1, 480, 540, "VỤN LỌT XUỐNG KHE", mau="#F08A3C", co=80, den=k); no_sao(c, t, k, 480, 640, "KẸT!", r=165); dan(c, dong_nho("Hình minh họa", 28), 480, 1430)
    toi_goc(c, .5)

def S2(c, t):      # ba bước khỏi mua
    a, b = luc(0, "úp") - .05, luc(0, "vỗ") - .05; m = May(c, kf(t, (0, 1.1), (.22, 1.0), (b, 1.03, em), (b + .15, 1.1), (9, 1.14, em)), 480, 1000, 0, lac(t, b + .15, .3, 8))
    with m.lop(.8): c.drawRect(skia.Rect.MakeLTRB(-600, -600, 1700, 2600), skia.Paint(Color=skia.Color(143, 211, 166))); [c.drawLine(-600, y, 1700, y, skia.Paint(Color=skia.Color(115, 190, 142), StrokeWidth=6)) for y in range(-500, 2600, 190)]
    with m.lop(1):
        lat = _01((t - a) / .3); sy = math.cos(math.pi * lat); vo_ = max(0, math.sin((t - b) * 13)) if t > b else 0
        dan(c, ban_phim(lat > .5), 480, 950 + 8 * vo_, .86, -3, sy=max(.06, abs(sy)))
        if t < a: q = nay((t - .05) / .25, 2); sv(c, c_(0, 0, 92, DO) + p_("M-34 -30 A48 48 0 1 0 34 -30 M0 -58 V-8", s="#FFFFFF", v=17), 480, 960, q * (1 - .12 * tat(t, .35, .3))); tay_minh(c, 620, 1090 - 30 * tat(t, .35, .3), 2.0, -16, "chi", "G")
        if t > a + .3:
            for i in range(14): u = ((t - a - .3) * (1.5 if t > b else .8) + i * .071) % 1; vun(c, 130 + 54 * ((i * 5) % 14), 1090 + 330 * u * u, .5 * min(1, 5 * u) * min(1, 6 * (1 - u)), i, "o", 200 * u)
        if t > b: tay_minh(c, 700, 960 - 120 * (1 - vo_), 2.2, -34, "xoe", "G")
    dan_nhan(c, t, .08, 480, 540, "TẮT MÁY", "BƯỚC 1", mau=XANH, co=112, den=a); dan_nhan(c, t, a, 480, 540, "ÚP XUỐNG", "BƯỚC 2", mau=XANH, co=112, den=b); dan_nhan(c, t, b, 480, 540, "VỖ NHẸ", "BƯỚC 3", mau=XANH, co=120); toi_goc(c, .5)

def S3(c, t):
    b = luc(0, "hút"); g = luc(0, "tám")
    canh_buc(c, t, lambda c, y, q: hang(c, "hut", 480, 900 + y, 720, 2 * math.sin(t * 2), sx=1 - q * .4, sy=1 + q), b, "#E6ECFF", "#9DB0F2", buc("#3E55C9", "#263487", 300)); gio_hut(c, t, 150, 1100, 3) if t > b else None
    dan_nhan(c, t, .35, 480, 540, "TRỊ VỤN CỨNG ĐẦU", mau=DO, co=84, den=b); dan_nhan(c, t, b, 480, 540, "HÚT KHÔNG DÂY", mau="#3E55C9", co=94, den=g); dan_nhan(c, t, g, 480, 540, "8 ĐẦU THAY", mau="#F08A3C", co=114); toi_goc(c, .4)

def S4(c, t):      # ba chỗ, ba đầu
    b, d = luc(0, "bàn") - .06, luc(0, "nệm") - .06; i = 0 if t < b else 1 if t < d else 2; u = t - (0, b, d)[i]; mau = (("#FFF1D6", "#F6C48B"), ("#E4E8F8", "#9AA6DC"), ("#FFE3E8", "#FF9FB2"))[i]
    m = May(c, kf(u, (0, 1.16), (.2, 1.0), (9, 1.08, em)), 480, 1040, 0, lac(u, .12, .2, 8))
    with m.lop(.45): nen_mau(c, t, *mau, 0, 480, 900)
    with m.lop(1):
        v = 60 * math.sin(u * 7)
        if i == 0: sv(c, r_(-200, 1180, 560, 700, "#D98B6A", 0) + r_(470, 1180, 900, 700, "#D98B6A", 0) + r_(360, 1180, 110, 700, "#6E3B22", 0, 0), bong=False); [vun(c, 415 + 14 * math.sin(j), 1380 - 90 * j - 240 * ((u * 1.4 + j * .2) % 1), .55, j, "o", 40 * j) for j in range(3)]; hang(c, "hut", 745, 1010 + .5 * v, 720, -26)
        elif i == 1: dan(c, ban_phim(), 460, 1300, .92, -2); [vun(c, 200 + v - 110 + 30 * j, 1190 - 20 * j, .5, j, "o") for j in range(3)]; hang(c, "hut", 540 + v, 960, 720, -8)
        else: giuong(c, 1270, "#F7E3C8"); [vun(c, 160 + v + 34 * j, 1190 - 14 * j, .45, j, "o") for j in range(3)]; hang(c, "hut", 540 + v, 930, 720, -6)
        gio_hut(c, t, *((420, 1230), (200 + v, 1190), (200 + v, 1170))[i], 3)
    for j, (s, t0) in enumerate((("ĐẦU DẸP: KHE NHỎ", .1), ("ĐẦU CHỔI: BÀN PHÍM", b), ("ĐẦU NỆM: NỆM", d))):
        if j == i: dan_nhan(c, t, t0, 480, 540, s, mau=("#D9704A", "#5C6BC0", "#E0607A")[j], co=82)
    toi_goc(c, .4)

def S5(c, t):      # Đời hút hăng quá, hút luôn chiếc vớ của Nợ
    s1 = luc(1, 0) - .12; m = May(c, kf(t, (0, 1.1), (.2, 1.0), (s1, 1.05, em), (s1 + .2, 1.22), (9, 1.28, em)), kf(t, (0, 540), (s1, 540), (s1 + .2, 430)), kf(t, (0, 960), (s1, 960), (s1 + .2, 1110)), 0, (3 * math.sin(t * 80), 2 * math.sin(t * 91)) if t < s1 else lac(t, s1, .4, 16)); nen(c, m, "phong", 1500, 8)
    with m.lop(1):
        nv(c, "T", 780, 1980, 1330, t, "tay_hong", mat="cuoi" if t < s1 + .2 else "soc", nx=-1.4, ny=1, quay=-.4, bong=False)
        if t > s1 - .5: h = nay((t - s1 + .5) / .3, 1.2); nv(c, "G", 220 - 460 * (1 - h), 1960, 1080, t, "chi_phai" if t > s1 else "tay_hong", mat="nghi" if t < s1 else "gian", nx=1.4, ny=.6, quay=.4, bong=False)
        for i in range(9): u = (t * 1.3 + i / 9) % 1; a = i * 1.7; vun(c, 470 - 500 * (1 - u) * (.6 + .4 * abs(math.cos(a))), 1560 + 240 * (1 - u) * math.sin(a), .62 * min(1, 5 * (1 - u) + .15), i, "o", 300 * u) if t < s1 else None
        if t > s1 - .1: q = _01((t - s1 + .1) / .4); dan(c, vo_chan(), 240 + 200 * vo(q), 1800 - 230 * vo(q), 1.0 - .35 * q, 200 * q, sx=1 + .5 * q * (q < 1)) if q < 1 else dan(c, vo_chan(), 425 + 5 * math.sin(t * 60), 1580, .62, 214 + 8 * math.sin(t * 40))
        hang(c, "hut", 720, 1400, 620, -4 + 2 * math.sin(t * 50)); gio_hut(c, t, 440, 1560, 4)
    dan_nhan(c, t, .12, 480, 540, "BAY VÔ HẾT ĐI!", mau="#3E55C9", co=96, den=s1); dan_nhan(c, t, luc(1, "vớ"), 480, 540, "CHIẾC VỚ!!!", mau=DO, co=120); toi_goc(c, .6)

@lru_cache(None)
def luoi_loc(): return lop_svg(r_(40, 20, 180, 46, "#2F3353", 14) + p_("M56 66 H204 L180 250 Q178 264 164 264 H96 Q82 264 80 250 Z", "#EAF2F6") + p_("M66 110 H194 M72 150 H188 M78 190 H182 M84 230 H176 M100 66 L108 262 M130 66 V262 M160 66 L152 262", s="#9FB3C2", v=5), 260, 280)
def S6(c, t):
    g = luc(0, "Xài") - .06; n = luc(0, "đừng")
    if t < g:
        m = May(c, kf(t, (0, 1.1), (.2, 1.0), (9, 1.05, em)), 480, 1000)
        with m.lop(.45): nen_mau(c, t, "#FFF3C9", "#FFD27A", .6, 480, 900)
        with m.lop(1):
            hang(c, "hut", 480, 840, 480, 2 * math.sin(t * 3))
            for t0, x, ok in ((.05, 250, True), (n, 710, False)):
                q = nay((t - t0) / .28, 1.8)
                if t > t0: c.save(); c.translate(x, 1200); c.scale(q, q); sv(c, r_(-190, -130, 380, 280, "#FFFFFF", 40)); [vun(c, -80 + 80 * j, -10 + 20 * (j % 2), .95, j) for j in range(3)] if ok else sv(c, p_("M0 -100 C44 -34 70 -4 70 40 A70 70 0 0 1 -70 40 C-70 -4 -44 -34 0 -100 Z", "#7FD3F0") + p_("M-40 36 C-42 16 -30 0 -18 -16", s="#FFFFFF", v=11)); dan(c, dau_tich(ok), 170, -120, 1.1); c.restore()
        dan_nhan(c, t, .1, 480, 540, "CHỈ HÚT ĐỒ KHÔ", mau=XANH, co=92, den=n); dan_nhan(c, t, n, 480, 540, "ĐỪNG HÚT NƯỚC", mau=DO, co=94)
    else:
        u = t - g; gi = luc(0, "giũ"); m = May(c, kf(u, (0, 1.15), (.2, 1.0), (9, 1.06, em)), 480, 1000)
        with m.lop(.45): nen_mau(c, t, "#E3F5E8", "#8FD3A6", 0, 480, 900)
        with m.lop(1):
            z = 34 * math.sin(t * 30) if t > gi else 0; tay_minh(c, 640 + z, 960, 2.2, -28, "nam", "G"); dan(c, luoi_loc(), 480 + z, 960, 1.35, 8 + z * .3)
            if t > gi - .1: [vun(c, 330 + 50 * j + 20 * math.sin(j * 3), 1130 + 330 * ((t * 1.4 + j * .16) % 1) ** 2, .5, j, "vui", 200 * ((t + j) % 1)) for j in range(7)]
        dan_nhan(c, u, .08, 480, 540, "GIŨ LƯỚI LỌC", "XÀI XONG NHỚ", mau=XANH, co=98)
    toi_goc(c, .4)

def S7(c, t):
    s1 = luc(1, 0) - .05; m = May(c, kf(t, (0, 1.12), (.2, 1.0), (s1, 1.05, em), (s1 + .2, 1.0), (9, 1.05, em)), 540, 960, 0, lac(t, s1, .35, 16)); nen(c, m, "phong", 1500, 8)
    with m.lop(1):
        J = nv(c, "T", 480 if t < s1 else kf(t, (s1, 480), (s1 + .2, 300)), 1960, 1330, t, "len_phai", mat="cuoi" if t < s1 else "soc", dt="nhun" if t < s1 else "dung", bong=False); X, Y = J["tay"][1]; dia_com(c, X + 20, Y - 60, .62, 5 * math.sin(t * 6)); [vun(c, X - 120 + 60 * i, Y + 20 + 260 * ((t * 1.2 + i * .25) % 1), .36, i, rot=90 * t) for i in range(4)]
        if t > s1 - .02: h = nay((t - s1) / .28, 1.3); nv(c, "G", 780 + 460 * (1 - h), 1990, 1180, t, "om", mat="gian", nx=-1.3, quay=-.4, bong=False, cam=lambda c, x, y: dan(c, ban_phim(), x, y - 40, .46, -10)); 
        else: dan(c, ban_phim(), 800, 1500, .5, 6)
        hang(c, "hut", 150, 1800, 270)
    dan_nhan(c, t, luc(0, "Ăn"), 480, 540, "ĂN MỪNG DĨA NỮA!", mau=XANH, co=84, den=s1); dan_nhan(c, t, luc(1, "Tránh"), 480, 540, "TRÁNH XA RA!", mau=DO, co=112); toi_goc(c, .6)

def S8(c, t):
    canh_ket(c, t, lambda c, k: hang(c, "hut", 480, 1100, 560 + 30 * k, 2 * math.sin(t * 2)), luc(0, "Máy"), luc(0, "giỏ"), ("NUÔI CƠM TRONG BÀN PHÍM", "GỬI ĐỨA"), "MÁY HÚT BỤI 8 ĐẦU", nen_="comtam", co1=60, co2=80)
CANH = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
TIENG = [(0, 0, 0, "giat_minh", .8, .3), (0, 0, 0, "vai", .8), (0, 0, .3, "rac", .9, -.2), (0, 0, "xuống", "bop2", .7), (0, 0, "rớt", "~huyt_xuong", .6), (0, 0, "cơm", "bich_nang", 1.0), (0, 0, ("cơm", .05), "ly", .8), (0, 1, (0, -.06), "vut_ngan", .8, .4), (0, 1, "sườn", "ding", .8), (0, 1, ("cuoi", -.05), "cuoi_be", .6),
         (1, 0, (0, -.1), "vut", .9), (1, 0, .15, "gion", 1.0, .3), (1, 0, "gõ", "tach", .9), (1, 0, ("vụn", -.05), "chup", .8), (1, 0, ("vụn", .2), "rac", .9), (1, 0, "khe", "bop2", .7), (1, 0, "kẹt", "xuoc_dia", .9), (1, 0, ("kẹt", .03), "bong_no", .8),
         (2, 0, .05, "bop", .7), (2, 0, .36, "tach", 1.0), (2, 0, "úp", "vut", .9), (2, 0, ("úp", .28), "nem", .8), (2, 0, "vỗ", "bich", .9, .3), (2, 0, ("vỗ", .4), "bich", .8, .3), (2, 0, "rớt", "rac", .9), (2, 0, ("cuoi", -.05), "len_not", .7),
         (3, 0, (0, -.12), "vut", .9), (3, 0, .34, "bich_nang", .8), (3, 0, .38, "lap_lanh", .9), (3, 0, "hút", "no_may", .5), (3, 0, "tám", "bong_no", .9), (3, 0, ("tám", .1), "ding", .8),
         (4, 0, .02, "vut_ngan", .8), (4, 0, .15, "~huyt_len", .5), (4, 0, ("bàn", -.06), "chup", .8), (4, 0, "chổi", "phet", .8), (4, 0, ("nệm", -.06), "chup", .8), (4, 0, ("cuoi", -.25), "vai2", .8),
         (5, 0, .03, "no_may", .6), (5, 0, .5, "bop2", .6, -.3), (5, 0, "hết", "bong_bong", .7, -.3), (5, 0, "vụn", "bop", .7, -.3), (5, 1, (0, -.15), "vut_hoat_hinh", 1.0), (5, 1, (0, .2), "bat_nay", .9), (5, 1, "vớ", "no_tram", .9), (5, 1, ("cuoi", .1), "vit", .8),
         (6, 0, (0, -.1), "vut", .8), (6, 0, .1, "bop", .8, -.3), (6, 0, "đừng", "bop2", .9, .3), (6, 0, "nước", "ben", .7), (6, 0, "Xài", "vut_ngan", .7), (6, 0, "giũ", "vai", 1.0), (6, 0, "lưới", "vai2", .9), (6, 0, ("cuoi", -.05), "ding", .7),
         (7, 0, .03, "hit_ha", .8), (7, 0, "Ăn", "chum_choe", .7), (7, 0, "tấm", "ly", .8, .3), (7, 1, (0, -.05), "xuoc_dia", 1.0), (7, 1, .05, "no_tram", .8), (7, 1, "bàn", "bop", .7), (7, 1, ("cuoi", .05), "gion", .9),
         (8, 0, (0, -.12), "vut", .9), (8, 0, .15, "bop", .8), (8, 0, "cơm", "cuoi_khuc_khich", .6), (8, 0, ("Máy", -.05), "chum_choe", .7), (8, 0, ("Máy", .06), "bong_no", .8), (8, 0, ("giỏ", -.15), "bop", .8), (8, 0, "giỏ", "tien", 1.0), (8, 0, ("cuoi", .1), "cuoi_be", .7)]
NEN_TIENG = {1: ("nen_de", .3), 8: ("nen_quan", .5)}
NHAC = {0: "bua", 1: "cang", 2: "vui", 5: "bua", 6: "vui", 7: "bua", 8: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
