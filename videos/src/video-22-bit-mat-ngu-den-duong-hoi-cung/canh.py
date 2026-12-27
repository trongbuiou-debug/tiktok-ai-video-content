"""Bịt mắt ngủ 3D: Đời khai hết với cái đèn đường."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .3, (0, "cuoi"): .2, (4, 1): .1, (4, "cuoi"): .55, (7, 1): .2, (7, "cuoi"): .6, (8, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("chui", 420, 800), 3: ("quet", 1), 6: ("quet", -1), 8: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
def quang(c, pts, mo=120, mau=(255, 224, 120)):                    # luồng đèn rọi
    P = skia.Path(); P.addPoly([skia.Point(*p) for p in pts], True); c.drawPath(P, skia.Paint(AntiAlias=True, Color=skia.Color(*mau, int(mo)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))
def toi_(c, mau=(20, 22, 60), mo=150): c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, 3400), skia.Paint(Color=skia.Color(*mau, int(mo))))
@lru_cache(None)
def den_duong(): return lop_svg(p_("M60 900 V120 Q60 40 150 40 H230", v=30) + p_("M60 900 V120 Q60 40 150 40 H230", s="#7D869C", v=16) + p_("M214 22 H330 L350 74 H194 Z", "#5A607C") + p_("M206 74 H338 Q330 112 272 112 Q214 112 206 74 Z", "#FFE27A"), 380, 910)
@lru_cache(None)
def khung_cua(troi="#26305F"): return lop_svg(r_(10, 10, 480, 560, "#A96F40", 14) + r_(40, 40, 420, 500, troi, 6, 5), 500, 580)
def cua_so(c, x, y, k, keo=0.0, den=True, troi="#26305F", t=0.0):       # cửa sổ có đèn đường ngoài kia, keo 0..1 là rèm khép
    c.save(); c.translate(x, y); c.scale(k, k); dan(c, khung_cua(troi), 0, 0); c.save(); c.clipRect(skia.Rect.MakeLTRB(-208, -248, 208, 248))
    if den: dan(c, den_duong(), -20, 160, .62); c.drawCircle(18, -80, 90, skia.Paint(AntiAlias=True, Color=skia.Color(255, 230, 130, 150), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)))
    else: c.drawCircle(60, 80, 70, skia.Paint(AntiAlias=True, Color=skia.Color(255, 120, 60, 255))); sv(c, p_("M-220 250 V120 H-140 V60 H-60 V140 H20 V90 H110 V150 H220 V250 Z", "#6B3B63", 5), 0, 0)
    c.restore(); sv(c, p_("M0 -250 V250 M-210 0 H210", s=MUC, v=16) + p_("M0 -250 V250 M-210 0 H210", s="#C98B57", v=7), 0, 0)
    for sg in (-1, 1):
        w = 90 + 175 * keo; b = p_(f"M0 -300 H{w:.0f} C{w-14:.0f} -100 {w+10:.0f} 120 {w:.0f} 320 Q{w*.75:.0f} 340 {w*.5:.0f} 320 Q{w*.25:.0f} 340 0 320 Z", DO) + "".join(p_(f"M{w*f:.0f} -290 C{w*f-8:.0f} -80 {w*f+8:.0f} 120 {w*f:.0f} 310", s="#C93A46", v=6) for f in (.28, .55, .8)); c.save(); c.translate(-265 * -sg if sg > 0 else -265, 0); c.scale(-sg, 1); sv(c, b); c.restore()
    sv(c, p_("M-320 -300 H320", v=26) + p_("M-320 -300 H320", s="#D99A1E", v=12), 0, 0); c.restore()
def deo(c, J, cao, rot=0.0, len_=0.0, mo=1.0): X, Y = J["dau"]; s = cao / 1330; hang(c, "deo", X + 6 * s, Y - 14 * s - len_ * s, 440 * s, rot, mo=mo)
def nao(c, x, y, k, t, mat="soc"):
    m = c_(-46, 6, 26, "#FFFFFF", 6) + c_(46, 6, 26, "#FFFFFF", 6) + c_(-42, 8, 10, MUC, 0) + c_(50, 8, 10, MUC, 0) + c_(0, 62, 15, MUC, 0) if mat == "soc" else p_("M-70 10 Q-46 28 -24 10 M24 10 Q46 28 70 10 M-18 58 Q0 70 18 58", v=9)
    b = p_("M-20 -130 C-70 -160 -130 -130 -130 -86 C-184 -76 -196 -10 -158 20 C-170 80 -110 120 -64 100 C-30 130 30 130 64 100 C110 120 170 80 158 20 C196 -10 184 -76 130 -86 C130 -130 70 -160 20 -130 Q0 -118 -20 -130 Z", "#FFB3C1") + p_("M0 -122 V-60 M-130 -86 q34 0 44 34 M130 -86 q-34 0 -44 34 M-70 -132 q-10 34 20 50 M70 -132 q10 34 -20 50", s="#E67E95", v=9) + m + p_(f"M-70 104 v{46+6*math.sin(t*12):.0f} M70 104 v{46-6*math.sin(t*12):.0f}", v=13) + p_(f"M-150 40 q-60 {20+30*math.sin(t*9):.0f} -70 {-30+40*math.sin(t*9):.0f} M150 40 q60 {20-30*math.sin(t*9):.0f} 70 {-30-40*math.sin(t*9):.0f}", v=13); sv(c, b, x, y - 10 * abs(math.sin(t * 6)), k, 3 * math.sin(t * 5))
@lru_cache(None)
def dong_ho_6(): return lop_svg(c_(150, 160, 130, "#FFFDF4", 12) + "".join(p_(f"M{150+104*math.cos(a):.0f} {160+104*math.sin(a):.0f} L{150+90*math.cos(a):.0f} {160+90*math.sin(a):.0f}", v=9) for a in [i * math.pi / 6 for i in range(12)]) + p_("M150 160 V80", v=11) + p_("M150 160 V222", s=DO, v=15) + c_(150, 160, 11, MUC, 0) + c_(58, 44, 40, VANG) + c_(242, 44, 40, VANG) + p_("M70 270 L46 302 M230 270 L254 302", v=15), 300, 310)

def S0(c, t):      # hỏi cung, hóa ra là đèn đường
    s1 = luc(1, 0) - .22
    if t < s1:
        b = luc(0, "bánh"); m = May(c, kf(t, (0, 1.0), (b, 1.1, em), (b + .16, 1.32), (9, 1.38, em)), 500, kf(t, (0, 960), (b, 960), (b + .16, 900)), 0, lac(t, b, .35, 14))
        with m.lop(.45): nen_mau(c, t, "#2B3169", "#0E1130", 0, 500, 700)
        with m.lop(1):
            z = 12 * math.sin(t * 2.4); quang(c, [(420 + z, 120), (560 + z, 120), (1120, 1700), (-140, 1700)], 90); quang(c, [(450 + z, 120), (530 + z, 120), (880, 1700), (100, 1700)], 90)
            nv(c, "T", 490, 1960, 1420, t, "la_lang", mat="soc", dau=3 * math.sin(t * 9), dt="dung", bong=False)
            for i in range(4): u = (t * .9 + i * .25) % 1; sv(c, p_("M0 -16 C10 -2 12 4 12 9 A12 12 0 0 1 -12 9 C-12 4 -10 -2 0 -16 Z", "#7FD3F0", 5), (270, 700, 320, 660)[i], 950 + 260 * u, 1.7 * min(1, 5 * u))
            sv(c, r_(-300, 0, 1700, 900, "#4A3550", 0) + r_(-300, 0, 1700, 34, "#6B4F70", 0, 0), 0, 1560, bong=False); hang(c, "bit_truoc", 230, 1540, 260, -6); sv(c, c_(0, 0, 110, "#FFFFFF", 7, 34) + p_("M-26 -8 l30 -14 l26 10 M20 6 l16 4", s="#D9A05C", v=9), 720, 1580)
        dan(c, chu_to("TUI KHAI!", VANG, 170), 480, 540, nay((t + .14) / .3, 2.2), -4 + 3 * tat(t, .1, .5) * math.sin(t * 40)) if t < b else dan_nhan(c, t, b, 480, 520, "ĂN MIẾNG BÁNH CUỐI", mau=DO, co=80)
    else:
        u = t - s1; d = luc(1, "Đèn"); m = May(c, kf(t, (s1, 1.5), (s1 + .3, 1.0), (d, 1.02, em), (d + .18, 1.12), (9, 1.16, em)), kf(t, (s1, 420), (s1 + .3, 540)), kf(t, (s1, 1100), (s1 + .3, 960), (d, 960), (d + .18, 900))); nen(c, m, "phong", 1500, 9, z=1.4)
        with m.lop(.6): toi_(c, mo=120)
        with m.lop(1):
            cua_so(c, 270, 800, 1.02, 0, True, t=t); nv(c, "T", 440, 1840, 1080, t, "la_lang", mat="soc" if t < d + .2 else "nghi", nx=-1.2, ny=-.6, bong=False); quang(c, [(270, 710), (320, 700), (800, 1500), (230, 1560)], 62)
            nv(c, "G", 800, 1900, 1050, t, "tay_hong" if t < d else "chi_trai", ("tay_hong", d), mat="nghi", nx=-1.3, quay=-.3, bong=False); giuong(c, 1530, "#8E9BD8"); sv(c, r_(-300, 0, 1700, 600, "#6E7BC0", 0) + "".join(p_(f"M{x} 10 V560", s="#5F6BB0", v=8) for x in range(-200, 1300, 150)), 0, 1650, bong=False)
        dan_nhan(c, t, d, 500, 540, "ĐÈN ĐƯỜNG MÀ!", mau=VANG, chu=MUC, co=94)
    toi_goc(c, 1.0)

def S1(c, t):      # trong đầu: não tưởng còn sớm
    a = luc(0, "não"); k = luc(0, "khó"); m = May(c, kf(t, (0, 1.25), (.3, 1.0), (k, 1.05, em), (k + .15, 1.16), (9, 1.2, em)), 480, 1000)
    with m.lop(.45): nen_mau(c, t, "#FFF1C9", "#FFC25E", 1, 480, 700)
    with m.lop(1):
        for i in range(3): quang(c, [(60 + 300 * i, 380), (150 + 300 * i, 380), (330 + 150 * i + 60, 1100), (330 + 150 * i - 60, 1100)], 90 + 50 * math.sin(t * 8 + i), (255, 235, 140))
        nao(c, 480, 1080, 1.55, t, "soc"); 
        if t > a: q = nay((t - a - .1) / .28, 1.8); dan(c, bong_thoai("Còn sớm mà!", co=60), 640, 760, q)
        if t > k: u = _01((t - k) / .3); sv(c, p_("M-60 -50 H60 L-60 50 H60", s=MUC, v=30) + p_("M-60 -50 H60 L-60 50 H60", s="#7FB4E3", v=16), 190, 760, nay(u, 1.8), 6 * math.sin(t * 5)); dan(c, dau_tich(False), 260, 830, .9 * nay((t - k - .2) / .2, 2.6))
    dan_nhan(c, t, .1, 480, 540, "ĐÈN RỌI VÔ MẶT", mau="#F08A3C", co=92, den=a); dan_nhan(c, t, a, 480, 540, "NÃO TƯỞNG CÒN SỚM", mau="#E0607A", co=82, den=k); dan_nhan(c, t, k, 480, 540, "KHÓ NGỦ SÂU", mau="#5C6BC0", co=104); dan(c, dong_nho("Hình minh họa", 28), 480, 1420); toi_goc(c, .4)

def S2(c, t):      # kéo rèm, úp điện thoại
    a = luc(0, "úp") - .06
    if t < a:
        q = kf(t, (.15, 0), (.8, 1.0, em)); m = May(c, kf(t, (0, 1.1), (9, 1.0, em)), 480, 960); nen(c, m, "phong", 1500, 10, z=1.4)
        with m.lop(.6): toi_(c, mo=60 + 60 * q)
        with m.lop(1): cua_so(c, 480, 960, 1.35, q, True, t=t); quang(c, [(440, 880), (540, 880), (900, 1900), (100, 1900)], 110 * (1 - q)); tay_minh(c, 480 + 330 * (1 - q) + 40, 1180, 2.1, -20, "nam", "G"); tay_minh(c, 480 - 330 * (1 - q) - 40, 1180, 2.1, 20, "nam", "G")
        dan_nhan(c, t, .08, 480, 540, "KÉO RÈM LẠI", "MẸO KHỎI MUA", mau=XANH, co=96)
    else:
        u = t - a; f = _01((u - .3) / .28); sy = math.cos(math.pi * f); m = May(c, kf(u, (0, 1.15), (.2, 1.0), (9, 1.05, em)), 480, 1000)
        with m.lop(.8): c.drawRect(skia.Rect.MakeLTRB(-600, -600, 1700, 2600), skia.Paint(Color=skia.Color(150, 110, 90))); [c.drawLine(-600, y, 1700, y, skia.Paint(Color=skia.Color(122, 86, 70), StrokeWidth=7)) for y in range(-500, 2600, 230)]; toi_(c, mo=110)
        with m.lop(1):
            if f < .5: c.drawCircle(480, 980, 420, skia.Paint(AntiAlias=True, Color=skia.Color(170, 220, 255, 120), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)))
            dan(c, dien_thoai("#BFE3EA", p_("M60 130 H188 M60 170 H160 M60 210 H176", s="#7FB4E3", v=12)) if f < .5 else lop_svg(r_(8, 8, 230, 440, "#5C6BC0", 34) + r_(28, 28, 80, 90, "#39458C", 20, 5) + c_(68, 58, 15, "#8FA3E8", 4) + c_(68, 92, 11, "#8FA3E8", 4), 246, 456), 480, 980, 1.35, 6, sx=max(.06, abs(sy))); tay_minh(c, 760 - 60 * math.sin(math.pi * f), 1160, 2.1, -26, "xoe", "G")
            if f >= 1: dan(c, dau_tich(), 640, 760, 1.3 * nay((u - .6) / .25, 2.6))
        dan_nhan(c, u, .06, 480, 540, "ÚP ĐIỆN THOẠI", mau=XANH, co=96)
    toi_goc(c, .7)

def S3(c, t):
    h = luc(0, "hai") - .05; d = luc(0, "hông")
    if t < h: canh_buc(c, t, lambda c, y, q: hang(c, "bit_truoc", 490, 960 + y, 700, 3 * math.sin(t * 2), sx=1 - q * .3, sy=1 + q), 9e9, "#E9E4FF", "#A99BEF", buc("#6A5ACD", "#41359A", 300)); dan_nhan(c, t, .35, 480, 540, "BẠN CHE SÁNG", mau=DO, co=104)
    else:
        u = t - h; m = May(c, kf(t, (h, 1.25), (h + .22, 1.0), (d, 1.03, em), (d + .16, 1.14), (9, 1.18, em)), 480, 960)
        with m.lop(.45): nen_mau(c, t, "#E9E4FF", "#A99BEF", .8, 480, 960)
        with m.lop(1):
            hang(c, "bit_sau", 480, 960, 840, 1.5 * math.sin(t * 2)); [vong_song(c, t, h + .3 + .2 * i, x, 940, 105, VANG, 20, .8) for i, x in enumerate((332, 640))]
            if t > d: q = nay((t - d - .05) / .28, 1.6); [sv(c, p_("M-70 0 Q0 60 70 0 M-50 26 l-14 24 M0 34 v28 M50 26 l14 24", s="#FFFFFF", v=13), x, 930, q) for x in (330, 642)]
        dan_nhan(c, t, h + .02, 480, 540, "HAI CÁI HỐC 3D", mau="#6A5ACD", co=98, den=d); dan_nhan(c, t, d, 480, 540, "HÔNG ĐÈ MÍ MẮT", mau=XANH, co=96)
    toi_goc(c, .4)

@lru_cache(None)
def tu_ao(): return lop_svg(r_(10, 10, 480, 1100, "#B97A48", 18) + r_(36, 40, 205, 1000, "#C98B57", 10, 6) + r_(259, 40, 205, 1000, "#C98B57", 10, 6) + c_(222, 560, 13, VANG, 5) + c_(278, 560, 13, VANG, 5) + p_("M60 70 V1000 M284 70 V1000", s="#E0AA76", v=9), 500, 1130)
def S4(c, t):      # siêu nhân bóng đêm, đụng cái tủ
    s1 = luc(1, 0) - .05; e = luc(1, "tủ") + .3; m = May(c, kf(t, (0, 1.22), (.25, 1.1), (s1, 1.14, em), (s1 + .2, .96), (e, .98, em), (e + .1, 1.1), (9, 1.14, em)), kf(t, (0, 420), (s1, 420), (s1 + .2, 540)), 960, 0, lac(t, e, .45, 26)); nen(c, m, "phong", 1500, 9)
    with m.lop(.6): toi_(c, mo=90)
    with m.lop(1):
        if t < s1: ngua_len(c, .12, 1900)
        dan(c, tu_ao(), 860, 1230, 1.06); X = kf(t, (0, 400), (s1, 400), (e, 610, lambda q: q)) - 90 * nay((t - e) / .3, 1.4) * (t > e); Y = 1900; lg = 26 * math.sin(t * 9)
        sv(c, p_(f"M-130 -640 C-260 -420 {-330+lg:.0f} -200 {-300+lg*1.4:.0f} -40 Q-160 {-90+lg:.0f} -20 -40 Q120 {-90-lg:.0f} {250+lg*.6:.0f} -60 C260 -240 200 -460 130 -640 Z", DO) + p_(f"M-130 -560 C-220 -380 {-270+lg:.0f} -240 {-262+lg:.0f} -100", s="#FF9AA0", v=10), X, Y - 60, 1.0)
        J = nv(c, "T", X, Y, 1330, t, "len_phai" if t < s1 else "xoe", ("len_phai", s1), mat="cuoi" if t < e else "met", dt="dung" if t < s1 else "di", dau=-4 if t < e else 10, bong=False); deo(c, J, 1330, -3 if t < e else 10)
        if t > s1 - .02: h = nay((t - s1) / .28, 1.2); nv(c, "G", 160 - 420 * (1 - h), 1990, 980, t, "la_lang", mat="soc", nx=1.4, quay=.4, bong=False)
        if t > e: [dan(c, sao4(), J["dau"][0] + 230 * math.cos(t * 5 + i * 1.57), J["dau"][1] - 250 + 50 * math.sin(t * 5 + i * 1.57), 1.1) for i in range(4)]
    no_sao(c, t, e, 640, 700, "CỐP!", r=170, mau=VANG); dan_nhan(c, t, luc(0, "Siêu"), 480, 540, "SIÊU NHÂN BÓNG ĐÊM", mau="#6A5ACD", co=78, den=s1); toi_goc(c, .8)

def S5(c, t):      # nhìn thẳng như soi gương
    a, b = luc(0, "chỉnh"), luc(0, "đừng"); m = May(c, kf(t, (0, 1.1), (.22, 1.0), (b, 1.04, em), (b + .16, 1.2), (9, 1.24, em)), kf(t, (0, 540), (b, 540), (b + .16, 480)), kf(t, (0, 960), (b, 960), (b + .16, 920))); nen(c, m, "phong", 1500, 9, toi=60)
    with m.lop(1):
        J = nv(c, "G", 480, 2030, 1480, t, "la_lang", mat="cuoi" if t < b else "buon", dau=2 * math.sin(t * 3), bong=False); q = ra((t - .1) / .3); X, Y = J["dau"]
        hang(c, "deo", X, Y - 42 - 500 * (1 - q), (490 if t < b else 468 - 12 * abs(math.sin(t * 20))), 0, mo=min(1, q * 3))
        if a < t < b: z = 10 * math.sin(t * 9); mui_ten(c, X - 450 + z, Y - 40, X - 300 + z, Y - 40, NGOC, 22); mui_ten(c, X + 450 - z, Y - 40, X + 300 - z, Y - 40, NGOC, 22)
        if t > b: rang_rac(c, X + 190, Y - 60, 1 + .3 * math.sin(t * 16)); c.save(); c.scale(-1, 1); rang_rac(c, -(X - 190), Y - 60, 1 + .3 * math.sin(t * 16)); c.restore()
    dan_nhan(c, t, .08, 480, 540, "ĐEO LÊN", mau=XANH, co=112, den=a); dan_nhan(c, t, a, 480, 540, "CHỈNH DÂY VỪA KHÍT", mau=XANH, co=80, den=b); dan_nhan(c, t, b, 480, 540, "ĐỪNG SIẾT CHẶT", mau=DO, co=92); toi_goc(c, .5)

def S6(c, t):
    b = luc(0, "bịt") - .05; m = May(c, kf(t, (0, 1.1), (.22, 1.0), (b, 1.03, em), (b + .16, 1.1), (9, 1.14, em)), 520, 960)
    with m.lop(.45): nen_mau(c, t, "#E3F5E8", "#8FD3A6", .5, 480, 900)
    with m.lop(1):
        nv(c, "G", 330, 2000, 1240, t, "chi_phai" if t < b else "xoe_phai", ("chi_phai", b), mat="nghi" if t < b else "vui", nx=.4, bong=False)
        dan(c, bien_kham(), 690, 830, 1.0 * nay((t - .15) / .28, 1.8), 3 * math.sin(t * 3)) or dan(c, chu_to("KHÁM", "#2FAE66", 88), 758, 826, nay((t - .15) / .28, 1.8), 3 * math.sin(t * 3)) if t < b else hang(c, "bit_truoc", 700, 1000, 460, 4 * math.sin(t * 3), nay((t - b) / .28, 1.6))
    dan_nhan(c, t, .1, 480, 540, "MẤT NGỦ HOÀI: ĐI KHÁM", mau=XANH, co=72, den=b); dan_nhan(c, t, b, 480, 540, "NÓ CHỈ CHE SÁNG THÔI", mau="#6A5ACD", co=74); toi_goc(c, .4)

def S7(c, t):      # ngủ một mạch tới chiều
    s1 = luc(1, 0) - .05; g = luc(1, "chiều"); m = May(c, kf(t, (0, 1.12), (.22, 1.0), (s1, 1.04, em), (g, 1.06, em), (g + .16, 1.24), (9, 1.3, em)), kf(t, (0, 540), (g, 540), (g + .16, 500)), 960, 0, lac(t, g, .35, 12)); nen(c, m, "phong", 1500, 10, z=1.4)
    with m.lop(.6): c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, 3400), skia.Paint(Color=skia.Color(255, 140, 60, 70)))
    with m.lop(1):
        cua_so(c, 260, 820, 1.0, 0, False, "#FFB36B", t); J = nv(c, "T", 480 if t < s1 else kf(t, (s1, 480), (s1 + .2, 400)), 1880, 1230, t, "len_troi" if t < s1 - .3 else "la_lang", ("len_troi", s1 - .3), mat="cuoi" if t < s1 else "soc", dau=4 * math.sin(t * 3), bong=False); deo(c, J, 1230, 4, 190)
        dan(c, dong_ho_6(), 830 if t < s1 else kf(t, (s1, 830), (s1 + .2, 640)), 1010 if t < s1 else kf(t, (s1, 1010), (s1 + .2, 730)), .8, 5 * math.sin(t * 30) * (t < .5))
        if t > s1 - .02: h = nay((t - s1) / .28, 1.2); nv(c, "G", 800 + 460 * (1 - h), 1960, 1080, t, "chi_trai", mat="nghi", nx=-1, quay=-.3, bong=False)
        giuong(c, 1560, "#8E9BD8"); sv(c, r_(-300, 0, 1700, 600, "#6E7BC0", 0) + "".join(p_(f"M{x} 10 V560", s="#5F6BB0", v=8) for x in range(-200, 1300, 150)), 0, 1680, bong=False)
    dan_nhan(c, t, luc(0, "Mới"), 480, 540, "6 GIỜ SÁNG HẢ?", mau=NGOC, co=96, den=s1); dan_nhan(c, t, g - .05, 480, 520, "6 GIỜ CHIỀU!", mau=DO, co=120); toi_goc(c, .6)

def S8(c, t):
    canh_ket(c, t, lambda c, k: hang(c, "bit_truoc", 480, 1130, 520 + 30 * k, 2 * math.sin(t * 2)), luc(0, "Bịt"), luc(0, "giỏ"), ("BỊ ĐÈN ĐƯỜNG HỎI CUNG", "GỬI ĐỨA NGỦ MÀ"), "BỊT MẮT NGỦ 3D", nen_="hem", co1=62, co2=92, toi=80)
CANH = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
TIENG = [(0, 0, 0, "no_tram", 1.0), (0, 0, 0, "tach", .9), (0, 0, .1, "giat_minh", .8), (0, 0, "khai", "bich_nang", .7), (0, 0, "bánh", "bong_no", .8), (0, 0, ("bánh", .1), "gion", .8), (0, 1, (0, -.22), "vut", .9), (0, 1, (0, .1), "de", .8), (0, 1, "Đèn", "ding", .9, -.4), (0, 1, ("cuoi", 0), "vit", .7),
         (1, 0, (0, -.1), "vut_hoat_hinh", .8), (1, 0, .3, "lap_lanh", .6), (1, 0, "não", "bong_bong", .8), (1, 0, ("não", .15), "bop", .8, .3), (1, 0, "khó", "xuoc_dia", .7), (1, 0, ("khó", .2), "bop2", .8, -.3), (1, 0, ("cuoi", -.1), "tho_dai", .7),
         (2, 0, .1, "vai", 1.0), (2, 0, .5, "vai2", .9), (2, 0, ("úp", -.06), "chup", .7), (2, 0, ("úp", .4), "bich", 1.0), (2, 0, ("úp", .55), "ding", .8), (2, 0, ("cuoi", -.05), "len_not", .6),
         (3, 0, (0, -.12), "vut", .9), (3, 0, .34, "nem", .9), (3, 0, .38, "lap_lanh", .9), (3, 0, "hai", "vut_ngan", .8), (3, 0, ("hai", .3), "bop", .8, -.3), (3, 0, ("hai", .5), "bop2", .8, .3), (3, 0, "đè", "ding", .8), (3, 0, ("cuoi", -.05), "len_not", .7),
         (4, 0, 0, "chum_choe", .8), (4, 0, .1, "vai", .9), (4, 0, "Siêu", "bong_no", .8), (4, 0, "đêm", "vut_cao", .8), (4, 1, (0, -.05), "xuoc_dia", .9), (4, 1, ("tủ", .3), "bich_nang", 1.3), (4, 1, ("tủ", .31), "no_tram", 1.1), (4, 1, ("tủ", .55), "lap_lanh", .8),
         (5, 0, .12, "vai2", .9), (5, 0, .38, "phet", .7), (5, 0, "chỉnh", "bat_nay", .8), (5, 0, "khít", "ding", .8), (5, 0, "đừng", "chit", .9), (5, 0, "chặt", "bat_nay", .9), (5, 0, ("cuoi", -.05), "ben", .6),
         (6, 0, (0, -.1), "vut", .8), (6, 0, .16, "bop", .9, .3), (6, 0, "khám", "chuong_ban", .8), (6, 0, "bịt", "chup", .7, .3), (6, 0, "che", "bop2", .8), (6, 0, ("cuoi", -.05), "len_not", .6),
         (7, 0, .03, "hit_ha", .9), (7, 0, .1, "dong_ho", .8, .3), (7, 0, "Mới", "bop", .8), (7, 1, (0, -.05), "vut_ngan", .8, .4), (7, 1, "chiều", "no_tram", 1.0), (7, 1, ("chiều", .03), "bong_no", .9), (7, 1, ("cuoi", .1), "ken_buon", .9),
         (8, 0, (0, -.12), "vut", .9), (8, 0, .15, "bop", .8), (8, 0, "hỏi", "cuoi_khuc_khich", .6), (8, 0, ("Bịt", -.05), "chum_choe", .7), (8, 0, ("Bịt", .06), "bong_no", .8), (8, 0, ("giỏ", -.15), "bop", .8), (8, 0, "giỏ", "tien", 1.0), (8, 0, ("cuoi", .1), "cuoi_be", .7)]
NEN_TIENG = {0: ("nen_de", .3), 2: ("nen_de", .3), 4: ("nen_de", .3), 8: ("nen_de", .4)}
NHAC = {0: "cang", 1: "bua", 2: "vui", 4: "bua", 5: "vui", 7: "bua", 8: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
