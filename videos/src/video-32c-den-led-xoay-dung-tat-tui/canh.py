"""Đèn xoay TB-KEN, bản làm lại: "Tiệc hay họp?". Một ẩn dụ đi suốt: ông Đèn Trần chủ trì buổi tiệc như chủ trì cuộc họp."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(globals().get("__file__", "canh.py"))))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 'cuoi'): .3, (1, 'cuoi'): .55, (2, 'cuoi'): .25, (3, 'cuoi'): .5, (4, 'cuoi'): .25, (5, 'cuoi'): .75, (6, 'cuoi'): .2, (7, 'cuoi'): .3, (8, 1): .1, (8, 'cuoi'): .3, (9, 'cuoi'): .75}
CHUYEN = {2: ("chui", 480, 720), 3: ("quet", 1), 4: ("doc", 1), 6: ("tron", 700, 700, "#FF3B5C"), 7: ("doc", 1), 9: ("tron", 480, 1240, "#FFC93C")}
_B = os.environ.get("BO_ANH_SANG", os.path.join(VD, "anh_sang.py"))
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read()); exec(open(_B, encoding="utf-8").read())
K = {6: 2, 7: 3, 0: 4, 2: 5, 8: 6, 9: 7, 10: 8, 11: 9}; TEM = ('ĐÈN LED XOAY', 'den', '#C2188A')
# ---------- bản 'c': tên món hàng ghim suốt video, phụ đề hạ xuống một chút ----------
@lru_cache(None)
def _tem():
    k = 2; f1, f2 = pfont(46 * k), pfont(27 * k, 2); a_, b_ = TEM[0], "Quảng cáo"; w1 = f1.getlength(a_); w = int(w1 + f2.getlength(b_) + 126 * k); h = 74 * k; a = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(a)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 37 * k, fill=(255, 255, 255, 248), outline=_hex(TEM[2]), width=5 * k); im = Image.open(f"{VD}/anh/{TEM[1]}.png").convert("RGBA"); im = im.crop(im.getbbox()); r = 62 * k; q = Image.new("RGBA", (r, r), (255, 255, 255, 255))
    if TEM[1] == "shop": im = im.resize((r, r), Image.LANCZOS)
    else: im.thumbnail((r - 8 * k, r - 8 * k), Image.LANCZOS)
    q.alpha_composite(im, ((r - im.width) // 2, (r - im.height) // 2)); m = Image.new("L", (r * 2, r * 2), 0); ImageDraw.Draw(m).ellipse((0, 0, r * 2 - 1, r * 2 - 1), fill=255); a.paste(q, (9 * k, 6 * k), m.resize((r, r), Image.LANCZOS))
    d.text((82 * k, 38 * k), a_, font=f1, fill=_hex(TEM[2]), anchor="lm"); d.text((82 * k + w1 + 16 * k, 39 * k), b_, font=f2, fill=(96, 100, 116, 255), anchor="lm"); return Lop(_sk(a), a.width / k, a.height / k)
_pd0, _dn0 = phu_de, dan_nhan
def phu_de(c, gt, y=314): dan(c, _tem(), 480, 226); _pd0(c, gt, y)
def dan_nhan(c, t, t0, x, y, *a, **k):                    # chữ dài quá thì tự thu nhỏ cho lọt vùng trống
    co = k.get('co', 120); k['co'] = min(co, int(co * 720 / max(1, pfont(co).getlength(a[0])))); _dn0(c, t, t0, x, y + ((44 if len(a) > 1 and a[1] else 22) if 440 <= y <= 535 else 0), *a, **k)
def quang_cao(c): pass
def L0(j, m): return luc(j, m, 0)
def rung_(t, *mo): return [sum(q) for q in zip(*[lac(t, a, b, d) for a, b, d in mo])]
full = lambda c, h: c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, 3500), skia.Paint(Color4f=_c4(h)))
def nhan_dan(c, t, t0, x, y, *a, den=9e9, **k): dan_nhan(c, t, t0, x, y, *a, den=den, **k)

# ================= phòng họp / phòng tiệc =================
@lru_cache(None)
def _tuong_hop():
    b = f'<rect width="1600" height="2200" fill="#CFE0DA"/>' + r_(-20, 1180, 1640, 1100, "#9FBDB4", 0, 0) + r_(-20, 1160, 1640, 34, "#F2F7F4", 0, 5) + "".join(p_(f"M{x} 1200 V2200", s="#8CABA2", v=5) for x in range(60, 1600, 190))
    b += r_(150, 560, 190, 250, "#FFFFFF", 6) + r_(172, 582, 146, 206, "#FFF1C2", 2, 5) + p_("M200 640 H290 M200 676 H290 M214 712 H276", s="#C9A24A", v=8) + c_(245, 758, 15, DO, 5)
    b += c_(1370, 690, 96, "#FFFFFF", 9) + p_("M1370 690 V628 M1370 690 L1412 716", v=10) + "".join(c_(1370 + 74 * math.sin(i * .5236), 690 - 74 * math.cos(i * .5236), 5, MUC, 0) for i in range(12))
    return lop_svg(b, 1600, 2200, 0, 0, k=1.0)
@lru_cache(None)
def _bang_ron(s): 
    a = lop_svg(p_("M10 14 Q440 44 870 14 V138 Q440 168 10 138 Z", "#D8232F", 8) + p_("M26 32 Q440 60 854 32 M26 122 Q440 150 854 122", s="#FFD84A", v=5) + c_(30, 20, 9, "#FFD84A", 4) + c_(850, 20, 9, "#FFD84A", 4), 880, 180); return a, _chu_tron(s, 74, "#FFE45C")
def bang_ron(c, s, x, y, k=1.0, rot=0.0): L, q = _bang_ron(s); c.save(); c.translate(x, y); c.rotate(rot); dan(c, L, 0, 0, k); dan(c, q, 0, 6 * k, k); c.restore()
@lru_cache(None)
def _ban_hop():
    b = p_("M-20 34 H1220 V700 H-20 Z", "#F7F4EA") + r_(-20, 6, 1240, 60, "#FFFFFF", 8) + "".join(p_(f"M{x} 70 Q{x+14} 300 {x-6} 690", s="#DDD6C4", v=7) for x in range(50, 1220, 116)) + "".join(g_(c_(0, -12, 9, "#F7A6B4", 0) + c_(11, 4, 9, "#F7A6B4", 0) + c_(-11, 4, 9, "#F7A6B4", 0) + c_(0, 0, 6, "#FFD84A", 0), f"translate({x} {y})") for i, x in enumerate(range(90, 1200, 116)) for y in (150 + 40 * (i % 2), 330 + 40 * (i % 2)))
    return lop_svg(b, 1200, 700, 1, 0)
@lru_cache(None)
def _lau(): return lop_svg(p_("M40 90 H320 L296 190 Q180 226 64 190 Z", "#C3CDD6") + c_(180, 90, 142, "#E85A3C", 8, 40) + c_(130, 82, 22, "#FFD9C7", 5, 11) + c_(214, 96, 26, "#F6F0DE", 5, 12) + p_("M176 74 q18 -14 34 4", s="#3E9C5B", v=9) + p_("M236 78 l30 -10", s="#3E9C5B", v=9) + r_(4, 104, 44, 22, "#8A95A3", 10, 6) + r_(312, 104, 44, 22, "#8A95A3", 10, 6) + p_("M84 214 H276 L292 252 H68 Z", "#5B6470"), 360, 262)
@lru_cache(None)
def _lon(m): return lop_svg(r_(8, 14, 82, 142, m, 14) + c_(49, 18, 38, "#DDE3EA", 6, 11) + p_("M10 70 Q49 92 88 62 V100 Q49 126 10 104 Z", "#FFFFFF", 0), 98, 166)
@lru_cache(None)
def _mic(): return lop_svg(c_(70, 322, 62, "#3B4152", 8, 18) + p_("M70 318 C66 220 100 160 74 90", s=MUC, v=20) + p_("M70 318 C66 220 100 160 74 90", s="#6B7488", v=9) + g_(c_(0, -30, 34, "#4A5166", 7, 44) + p_("M-28 -42 H28 M-30 -24 H30 M-14 -66 V6 M14 -66 V6", s="#8893A8", v=5) + r_(-24, 6, 48, 26, "#2E3344", 8, 6), "translate(70 74) rotate(-10)"), 140, 346)
@lru_cache(None)
def _non(m1, m2): return lop_svg(p_("M100 24 L176 214 Q100 244 24 214 Z", m1) + p_("M82 70 L118 70 L134 110 L66 110 Z M48 156 L152 156 L170 200 Q100 224 30 200 Z", m2, 0) + p_("M100 24 L176 214 Q100 244 24 214 Z") + "".join(p_(f"M100 24 L{100+38*math.cos(a):.0f} {22+34*math.sin(a):.0f}", s=VANG, v=9) for a in (-2.8, -2.1, -1.4, -.6, .1)) + c_(100, 24, 14, VANG, 5), 200, 244)
def non(c, J, m, k, rot, who): x, y = J["dau"]; hh = 235 * k if who == "T" else 218 * k; r = math.radians(rot); dan(c, _non(*m), x + hh * math.sin(r), y - hh * math.cos(r), k, rot, neo=(.5, .92))
def hai_dua(c, t, tiec, matT, matG, yT=1985, dT="", dG="", ck=1.0):
    if tiec:
        J = nv(c, "T", 250, yT, 1080, t, "len_troi", mat=matT, dt="nhun", bong=False); non(c, J, (DO, VANG), 1.0, -12 + 7 * math.sin(t * 12.6), "T")
        K = nv(c, "G", 735, yT + 10, 1050, t + .25, "len_troi", mat=matG, dt="nhun", bong=False); non(c, K, ("#5C6BC0", "#FFFFFF"), .95, 12 - 7 * math.sin(t * 12.6), "G")
    else:
        J = nv(c, "T", 250, yT, 1080, t, dT, mat=matT, bong=False, ny=.2); non(c, J, (DO, VANG), 1.0, -13, "T")
        K = nv(c, "G", 735, yT + 10, 1050, t, dG, mat=matG, bong=False, nx=-1.2 if matG != "nghi" else 0); non(c, K, ("#5C6BC0", "#FFFFFF"), .95, 12, "G")
def ban_tiec(c, t, tiec, hang_=False):
    dan(c, _ban_hop(), 500, 1322, 1, neo=(.5, 0)); y = 1372
    if hang_: den_that(c, t, 488, y - 2, 330, 3 * math.sin(t * 6.3), 1.0, neo=(.5, .93))
    else:
        dan(c, _lau(), 486, y + 14, .92, neo=(.5, .96))
        for i in range(3): u = (t * .6 + i / 3) % 1; c.drawCircle(430 + 56 * i + 14 * math.sin(t * 3 + i), 1180 - 120 * u, 16 + 24 * u, skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, int(120 * (1 - u))), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8)))
    dan(c, _lon("#2F9E6B"), 90, y + 20, .84, neo=(.5, 1)); dan(c, _lon("#E8842C"), 880, y + 24, .84, neo=(.5, 1))
def phong(c, m, t, banner="HỌP TỔ DÂN PHỐ", yb=520, rb=0.0, y_den=730, k_den=.70):
    with m.lop(.6): dan(c, _tuong_hop(), 540, 800, 1.06)
    with m.lop(1): [sv(c, p_(f"M{480+q*k_den} -300 V{y_den-50}", s="#5B6470", v=7), bong=False) for q in (-300, 300)]; bang_ron(c, banner, 480, yb, 1.0, rb)

def S0(c, t, dong=False):            # tiệc mà như họp: cận mặt rồi giật lùi ra
    a = luc(0, "nhìn", K.get(0, 0)) - .05; b = luc(0, "họp", K.get(0, 0)) - .06; z = kf(t, (0, 2.05), (a, 2.0, em), (a + .24, 1.0), (b, 1.0), (9, 1.045, em)); x = kf(t, (0, 268), (a, 262, em), (a + .24, 480)); y = kf(t, (0, 1105), (a, 1105), (a + .24, 960)); L = lac(t, b + .1, .35, 10)
    m = May(c, z, x + 60 * (z < 1.5) * 0 + (540 - 480) * (1 if z < 1.02 else 1 / z), y, 0, L); yb, _ = rot_nay(t, b - .1, -560, .2); m.x = x + 60 / z
    phong(c, m, t, yb=520 + yb, rb=3 * tat(t, b + .1, .8) * math.sin(t * 24))
    with m.lop(1):
        tuyp(c, 480, 730, .70, "nghiem", 1.0, t, 0, day_=0, lx=-.6 + 1.2 * (math.sin(t * 1.6) > 0), ly=1); hai_dua(c, t, 0, "nghi", "soc" if t < b + .3 else "nghi", dG="gay_co"); ban_tiec(c, t, 0)
        dan(c, _mic(), 372, 1396, .84, 0, neo=(.5, .97))
        k = nay((t - a - .1) / .3); de_ten(c, "ĐẠI BIỂU ĐỜI", 200, 1424, 42, k); k = nay((t - a - .2) / .3); de_ten(c, "ĐẠI BIỂU NỢ", 745, 1424, 42, k)
        giay_mau(c, t, -.42, 268, 780, 26, .55)
    if t < a: dan_nhan(c, t + .5, .1, 480, 1425, "TIỆC TẤT NIÊN", "HÌNH NHƯ LÀ", mau=DO, co=92, den=a + .5)
    toi_goc(c, .5)

def S1(c, t):                        # lao lên mặt ông đèn trần
    b = luc(0, "đèn") - .06; e = SC_LEN[K.get(1, 0)]; z = kf(t, (0, 1.0), (.26, 1.36), (e - .28, 1.42, em), (e, 3.4, vo)); m = May(c, z, 540 - 60 / z * 0, kf(t, (0, 960), (.26, 760), (9, 760))); m.x = 480 + 60 / z; phong(c, m, t, k_den=.82)
    with m.lop(1):
        hai_dua(c, t, 0, "nghi", "gian"); ban_tiec(c, t, 0); toi(c, .42 * em(t / .3), "#1B2440"); quang(c, 480, 760, 780, "#FFFFFF", .5 * em(t / .3))
        tuyp(c, 480, 730 + 8 * tat(t, b, .4) * math.sin(t * 60), .82, "nghiem" if t < b + .25 else "hoang", 1.15, t, day_=0, rot=2 * tat(t, b, .5) * math.sin(t * 40), lx=0, ly=1 if t < b else 0)
    if t > .2: k = ra((t - .2) / .25); tay_minh(c, 1010 - 120 * k, 1890 - 420 * k, 1.75, -36, "chi", "G")
    dan_nhan(c, t, b, 440, 1290, "THỦ PHẠM ĐÂY!", mau=DO, co=112); loe_trang(c, vo((t - e + .26) / .24)); toi_goc(c, .35)

# ================= bàn ủi ánh sáng =================
@lru_cache(None)
def _ban_ui(): return lop_svg(p_("M150 200 C170 70 330 40 520 56 C640 66 700 150 706 210", s=MUC, v=74) + p_("M150 200 C170 70 330 40 520 56 C640 66 700 150 706 210", s="#35B5AC", v=58) + p_("M196 128 C250 74 380 66 520 78", s="#8FE3DA", v=12) + p_("M70 420 C80 250 200 200 420 196 H700 C800 200 830 300 850 420 Z", "#EEF3F2") + p_("M96 392 C110 280 214 226 420 220", s="#FFFFFF", v=16) + c_(762, 300, 34, DO) + p_("M762 300 V276", v=8) + r_(30, 414, 860, 54, "#AEB9C4", 20) + r_(46, 424, 828, 14, "#E8EEF2", 7, 0) + r_(60, 462, 800, 34, "#FDFFFF", 17, 5), 920, 510)
def S2(c, t):                        # đèn thành bàn ủi, ủi phẳng cả phòng
    a = luc(0, "chỗ") - .05; p = luc(0, "phẳng") - .1; h = p + .14; l = p + .62; L = lac(t, h, .45, 26); m = May(c, kf(t, (0, 1.12), (.35, 1.0), (p, 1.03, em), (h, 1.1), (l + .1, 1.02), (l + .55, 1.24, em), (9, 1.28, em)), 480 + 60 / 1.1, kf(t, (l, 1000), (l + .5, 1120, em)), 0, L); full(c, "#E9F2EE"); w = em((t - a) / .9)
    with m.lop(.6): full(c, "#DCE9E4"); [sv(c, r_(x, -200, 150, 2600, "#D3E2DC", 0, 0), bong=False) for x in range(-300, 1500, 300)]
    with m.lop(1):
        sv(c, r_(-500, 1360, 2100, 900, "#C6D8D1", 0, 0) + p_("M-500 1360 H1600", v=8), bong=False)
        if t < h: ep = 1.0 if t < p + .06 else 1 - .86 * (t - p - .06) / .08; c.save(); c.translate(0, 1360); c.scale(1 + .25 * (1 - ep), ep); c.translate(0, -1360); nv(c, "T", 260, 1376, 560, t, "gay_co", mat="nghi" if t < p - .5 else "soc", ny=-1.6, bong=t < a + .6); nv(c, "G", 710, 1376, 535, t, "xoe", mat="vui" if t < p - .5 else "soc", ny=-1.6, bong=t < a + .6); dan(c, _lau(), 486, 1380, .74, neo=(.5, .96)); c.restore()
        else:
            u = t - l; q = .06 if u < 0 else nay(u / .42, 1.3); g = 0 if u < 0 else 12 * math.exp(-u * 1.7) * math.sin(u * 13)
            for who, x, cao, mat, dg, ph in (("T", 260, 560, "met", "gay_co", 0), ("G", 710, 535, "buon", "xoe", 1.4)): bong_san(c, x, 1376, 150, 20, .5); dan_giay(c, lop_nguoi(who, cao, mat, dg), x, 1410, t, 12 + 26 * math.exp(-max(0, u) * 1.6), sy=q, rot=g * (1 if who == "T" else -1), pha=ph)
        if .5 * w > .01 and t < h: c.drawRect(skia.Rect.MakeLTRB(-600, -600, 1700, 2600), skia.Paint(Color4f=_c4("#F4FAF7", .42 * w)))
        y = kf(t, (0, 560), (.35, 790), (p, 815, em), (h, 1335, vo), (h + .3, 1335), (l + .4, -120)); s_ = -.09 * tat(t, h, .3)
        if t < h: quang(c, 480, y + 20, 900, "#FFFFFF", .55, ry=760)
        c.save(); c.translate(480, y); c.rotate(kf(t, (0, -7), (.35, 0), (p - .25, 0), (p, -6), (h, 0))); c.scale(1.02, 1 + s_); dan(c, _ban_ui(), 0, 0, 1, neo=(.5, .97)); sv(c, _mat_tuyp("nghiem" if t < h else "khoai", 0, 1, 0, 0), -40, -170, .92, bong=False); c.restore()
        if h - .02 < t < l + .7:
            for i in range(16): u = (t - h) / .9; s = -1 if i % 2 else 1; X = 480 + s * (420 + 330 * ra(u) * (.5 + (i % 5) / 5)); Y = 1300 - (i % 6) * 70 * u - 30 * (i % 3); c.drawCircle(X, Y, 40 + 90 * u, skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, int(210 * max(0, 1 - u))), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
        if t < p - .1:
            for i, x in enumerate((130, 486, 842)): k = nay((t - a - .16 * i) / .28); sv(c, c_(0, 0, 62, "#FFFFFF", 7), x, 1450, k) if k > 0 else None; chu(c, "100", x, 1452, 54, "#2C7A72", k)
    dan_nhan(c, t, a + .1, 480, 1560 - 20, "SÁNG Y CHANG", mau="#5C6BC0", co=60, den=p - .1) if False else None
    dan_nhan(c, t, l + .05, 480, 1455, "PHẲNG LÌ!", mau=DO, co=104); toi_goc(c, .3); loe_trang(c, 1 - t / .3)

# ================= ba thứ làm nên không khí =================
def phong_toi(c, y=1335, mau="#1A1846", san="#100E30"):
    c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2000, 3000), skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(480, 760), 1300, [_c4(mau).toColor(), _c4("#0D0B28").toColor()]))); sv(c, r_(-900, y, 2900, 1200, san, 0, 0) + r_(-900, y - 26, 2900, 26, "#2B2866", 0, 0) + p_(f"M-900 {y} H2000", s="#0A0820", v=7), bong=False)
def S3(c, t):
    a = luc(0, "màu") - .12; b = luc(0, "đốm") - .12; n = luc(0, "nhúc") - .08; z = kf(t, (0, 1.1), (.3, 1.0), (n, 1.03, em), (n + .2, 1.08), (9, 1.12, em)); m = May(c, z, 480 + 60 / z, 960); A, B, N = em((t - a) / .35), _01((t - b) / .55), max(0.0, t - n); xo = 8 + 62 * max(0, N - .05)
    with m.lop(.8):
        phong_toi(c)
        if A > 0: quang(c, 60, 560, 900, "#FF2E93", .62 * A); quang(c, 930, 700, 950, "#2E6BFF", .66 * A); quang(c, 480, 1250, 700, "#8A3CFF", .36 * A, ry=300)
        if B > 0: dom(c, t, 480, 760, 430, xo, 1.0, 1.0, 0, hien=ra(B)); c.save(); c.clipRect(skia.Rect.MakeLTRB(-900, 1335, 2000, 2400)); dom(c, t, 480, 1560, 420, -xo, .8, 1.2, 0, dep=.3); c.restore()
    with m.lop(1):
        for who, x, cao, mat, dg, ph in (("T", 255, 720, "met", "gay_co", 0), ("G", 720, 690, "buon", "xoe", 1.4)):
            if t < n: bong_san(c, x, 1372, 160, 20, .6); dan_giay(c, lop_nguoi(who, cao, mat if t < b else "vui", dg), x, 1412, t, 14, sy=.94 + .03 * math.sin(t * 3 + ph), rot=(5 + 5 * tat(t, a, .5) * math.sin(t * 20)) * (1 if who == "T" else -1), pha=ph); 
            else: k = .55 + .45 * nay(N / .32, 2.4); dom_nguoi(c, t, lambda q, who=who, x=x, cao=cao, k=k: nv(q, who, x, 1385, cao * k, t, "len_troi", mat="cuoi", dt="nhun", vien_bong=False), .5)
        if t < a: toi(c, .35, "#0B0A24")
    for i, (s, t0, mm) in enumerate((("CÓ MÀU", a, "#FF4FA0"), ("CÓ ĐỐM", b, "#FFC531"), ("NHÚC NHÍCH", n, "#35E0FF"))): 
        k = nay((t - t0) / .3, 2.2) if t > t0 else 0; x = (166, 440, 742)[i]
        if k > 0: dan(c, _so_tron(str(i + 1), mm), x, 480, .8 * k); neon(c, s, x, 580, 56, mm, k)
    giay_mau(c, t, n, 480, 1000, 44, 1.0); toi_goc(c, .6)
@lru_cache(None)
def _so_tron(s, mau): L = lop_svg(c_(60, 60, 52, mau), 120, 120); return _chong(L, _chu_tron(s, 70, MUC))
def _chong(a, b):
    k = 2; s = skia.Surface(int(a.w * k), int(a.h * k)); q = s.getCanvas(); q.clear(0); q.scale(k, k); dan(q, a, a.w / 2, a.h / 2); dan(q, b, a.w / 2, a.h / 2 + 3); return Lop(s.makeImageSnapshot().withDefaultMipmaps(), a.w, a.h)

# ================= xác ướp dây đèn =================
@lru_cache(None)
def _lo_tuong(i):
    rd = random.Random(i + 3); v = lambda r0, r1, n: "M" + " L".join(f"{math.cos(k*6.283/n)*rd.uniform(r0,r1):.0f} {math.sin(k*6.283/n)*rd.uniform(r0,r1):.0f}" for k in range(n)) + " Z"
    return lop_svg(g_(p_(v(92, 132, 13), "#FFF8EA", 7) + p_(v(70, 92, 11), "#D9B98A", 0) + c_(0, 0, 50, "#5B3E2B", 7) + c_(8, 9, 32, "#2E1D13", 0) + p_("M96 -60 L132 -84 L150 -70 M-104 40 L-140 66 L-138 88", s="#A77B50", v=7), "translate(180 180)"), 360, 360, .6, 0)
def day_den(c, t, x, y, n=8, rong=330, cao=560):
    for i in range(n):
        Y = y + cao * i / (n - 1); w = rong * (1.0 if i > 1 else .92) * (.93 + .07 * math.sin(i * 2.1)); s = 26 if i % 2 else -18; v = 52 + 10 * math.sin(i); sv(c, p_(f"M{-w} {s} Q0 {v+s+30} {w} {-s}", s="#1E5B40", v=15) + p_(f"M{-w} {s-3} Q0 {v+s+27} {w} {-s-3}", s="#3FA671", v=6), x, Y, bong=False)
        for j in range(5): u = (j + .5) / 5; X = -w + 2 * w * u; yy = (1 - u) ** 2 * s + 2 * u * (1 - u) * (v + s + 30) + u * u * -s; mm = MAU_DEN[(i + j) % 7]; sg = .5 + .5 * math.sin(t * 5 + i * 1.7 + j * 2.3); quang(c, x + X, Y + yy + 20, 66, mm, .7 * sg); sv(c, r_(-9, -4, 18, 15, "#1E5B40", 4, 4) + p_("M-14 10 Q-19 34 0 46 Q19 34 14 10 Z", mm, 5) + c_(-4, 22, 4, "#FFFFFF", 0), x + X, Y + yy, 1.15, 10 * math.sin(i + j), bong=False)
def S4(c, t):
    b = luc(1, 0) - .05; k1 = luc(1, "nát") - .02; g = luc(1, "chủ") - .05; e = SC_LEN[K.get(4, 0)]; L = lac(t, k1, .4, 16); z = kf(t, (0, 2.6), (.42, 1.06), (b, 1.1, em), (b + .16, 1.0), (e, 1.03, em)); m = May(c, z, 480 + 60 / z, kf(t, (0, 1180), (.42, 960)), 0, L)
    with m.lop(.7): full(c, "#F6DDB4"); [sv(c, p_(f"M{x} -300 V2400", s="#EDCB97", v=26), bong=False) for x in range(-200, 1500, 150)]
    with m.lop(1):
        for i, (x, y, s) in enumerate(((150, 560, .95), (800, 500, 1.1), (470, 470, .8), (880, 860, .8), (60, 900, .75))):
            if t > k1 + .09 * i: dan(c, _lo_tuong(i), x, y, s * nay((t - k1 - .09 * i) / .16, 2.2))
        J = nv(c, "T", 470, 2010, 1330, t, "xoe" if t < b else "la_lang", mat="cuoi" if t < b else "soc" if t < g else "buon", dt="nhun" if t < b else "dung", bong=False, tay_sau=(False, False)); day_den(c, t, 466, 1205, 6, 262, 560); 
        if t > k1 and t < k1 + .7:
            for i in range(18): u = (t - k1) / .7; a = i * .9; c.drawCircle(480 + (260 + 260 * u) * math.cos(a), 560 + 200 * math.sin(a) + 900 * u * u, 9 + 5 * (i % 3), skia.Paint(AntiAlias=True, Color=skia.Color(150, 112, 80, int(255 * (1 - u)))))
        if t > g: k = ra((t - g) / .26); keo = em((t - luc(1, "giữ") + .02) / .5); X = 1240 - 560 * k + 170 * keo + 5 * math.sin(t * 40) * (1 - keo); c.save(); c.translate(X, 1330); dan(c, _bi_thu(), -110, 0, 1.0, -8); c.restore(); tay_minh(c, X + 128, 1330, 1.7, -76, "nam", "T")
    dan_nhan(c, t, .25, 480, 1450, "10 DÂY ĐÈN NHA?", mau=XANH, co=84, den=b) if t < b else None; dan_nhan(c, t, g + .1, 400, 560, "MẤT TIỀN CỌC!", mau=DO, co=96); toi_goc(c, .4)
    if t > e - .1: full(c, "#050410")
@lru_cache(None)
def _bi_thu(): L = lop_svg(r_(10, 10, 360, 220, "#F2B632", 14) + p_("M14 18 L190 130 L366 18", s=MUC, v=7) + r_(66, 118, 248, 84, "#FFFFFF", 10, 6), 380, 240); s = _chu_tron("TIỀN CỌC", 50, DO); k = 2; q = skia.Surface(760, 480); d = q.getCanvas(); d.clear(0); d.scale(k, k); dan(d, L, 190, 120); dan(d, s, 190, 162); return Lop(q.makeImageSnapshot().withDefaultMipmaps(), 380, 240)

# ================= cúp điện rồi lộ hàng =================
def mat_toi(c, x, y, k, t, nx, chop):
    for s in (-1, 1): sv(c, c_(s * 74, 0, 50, "#FFFFFF", 0, 58 * (1 - .95 * chop)) + (c_(s * 74 + nx * 20, 4, 21, "#0A0820", 0) if chop < .6 else ""), x, y, k, bong=False)
def S5(c, t):
    b = luc(1, 0) - .02; v = luc(1, "vặn") - .1; d = luc(1, "đèn") - .06; N = t - d; sg = 0 if N < 0 else min(1, N / .12); full(c, "#050410"); e = SC_LEN[K.get(5, 0)]
    m = May(c, kf(t, (0, 1.0), (d, 1.04, em), (d + .1, 1.16), (d + .5, 1.0), (e, 1.05, em)), 540, 960, 0, lac(t, d, .35, 12))
    with m.lop(.6):
        if sg: phong_toi(c, 1500, "#2A1660", "#170E40"); quang(c, 60, 420, 900, "#FF2E93", .4 * sg); quang(c, 960, 900, 950, "#2E6BFF", .4 * sg); dom(c, t, 480, 720, 500, 40 * N, 1.0, 1.0, 0, hien=ra(N / .7))
    with m.lop(1):
        if t < v: mat_toi(c, 300, 830, 1.15, t, math.sin(t * 5), 1.0 if .12 > (t - .55) > 0 or t < .1 else 0); (mat_toi(c, 720, 930, .95, t, -1, 1.0 if t < b + .08 else 0) if t > b - .05 else None)
        else:
            k = ra((t - v) / .3); q = _01((t - v) / max(.05, d - v)); xo = math.cos(q * math.pi * 5) if t < d else 1; y = 900 - 0 * k
            if sg: [chum(c, 480, 740, g + 9 * math.sin(t * 1.3 + g), 130, 1500, MAU_DEN[i], .42 * sg) for i, g in enumerate((-160, -128, -90, -52, -20, 22, 160))]
            den_that(c, t, 480, y - 240 * (1 - em(q)) * (t < d) - 0, 640 * (.9 + .1 * k), 2.2 * math.sin(t * 2) * sg, sg if t >= d else .12, sx=1 - .2 * abs(math.sin(q * math.pi * 5)) if t < d else 1 + .05 * tat(t, d, .3)); 
            if t < d: tay_minh(c, 640 + 14 * math.sin(q * 16), 1290 - 240 * (1 - em(q)), 1.8, -30 + 12 * math.sin(q * 16), "nam", "G"); toi(c, .5, "#050410")
            tia_toc(c, t, tat(t, d, .3), 480, 760, "#FFFFFF", 520)
    if sg: neon(c, "ĐÈN XOAY 360°", 480, 1345, 112, "#FF4FD8", nay((N - .12) / .3)) ; dan(c, dong_nho("Ảnh thật của shop", 32), 480, 1436, em((N - .4) / .2))
    loe_trang(c, .85 * tat(t, d, .22)); toi_goc(c, .5)

# ================= bên trong cái chụp =================
def long_chup(c, t, cx=480, cy=640, xoay=0.0, dam=1.0):
    c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2000, 3000), skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(cx, cy), 1350, [_c4("#7A3CE0").toColor(), _c4("#3A1596").toColor(), _c4("#170A4A").toColor()], [0, .5, 1])))
R_ = (150, 330, 540, 790, 1080, 1420)
def mat_cat(c, t, cx=480, cy=640, xoay=0.0, k=1.0):
    n = 12; q = lambda r, j, so: (cx + r * math.cos(math.radians((j + .5 * so) * 360 / n + xoay)), cy + r * math.sin(math.radians((j + .5 * so) * 360 / n + xoay)))
    for i in range(len(R_) - 1):
        for j in range(n):
            P = [q(R_[i], j, i % 2), q(R_[i] * .5 + R_[i + 1] * .5, j + .5, i % 2), q(R_[i + 1], j + .5 - .5 * 0, i % 2 ), q(R_[i + 1], j - .5, i % 2), q(R_[i] * .5 + R_[i + 1] * .5, j - .5, i % 2)]; p = skia.Path(); p.moveTo(*P[0]); [p.lineTo(*z) for z in P[1:]]; p.close(); a = .10 + .22 * (.5 + .5 * math.sin(t * 1.6 + i * 2.1 + j * 1.7)) ** 2
            c.drawPath(p, skia.Paint(AntiAlias=True, BlendMode=_pl, Color4f=_c4(MAU_DEN[(i * 2 + j) % 7], a * k))); c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5, StrokeJoin=skia.Paint.kRound_Join, Color4f=_c4("#E9D6FF", .5 * k)))
def san_khau(c, t, y=1240): sv(c, p_(f"M-560 0 V120 A560 120 0 0 0 560 120 V0 Z", "#B9791B") + "".join(r_(x - 26, 70 + 74 * math.sqrt(max(0, 1 - (x / 560) ** 2)), 52, 46, "#8A5410", 8, 0) for x in range(-480, 520, 96)) + c_(0, 0, 560, "#FFC83D", 8, 120) + c_(0, -4, 470, "#FFE08A", 0, 92), 480, y, bong=False)
def S6(c, t):
    a = luc(0, "chỉ") - .06; m = May(c, kf(t, (0, 1.35), (.4, 1.0), (a, 1.02, em), (a + .25, 1.12), (9, 1.16, em)), 540, kf(t, (0, 900), (a, 960), (a + .25, 1040)))
    with m.lop(.45):
        long_chup(c, t); c.save(); q = skia.Paint(Alphaf=.62); c.saveLayer(None, q); c.clipRect(skia.Rect.MakeLTRB(-900, -900, 2000, 1230)); nv(c, "T", 500, 2150, 1950, t, "", mat="soc" if t > .35 else "vui", ny=1.4, nx=.4 * math.sin(t * 2), bong=False, vien_bong=False, noi=0); c.restore(); c.restore(); quang(c, 480, 700, 900, "#7A3CFF", .28)
    with m.lop(.75): mat_cat(c, t, xoay=9 * t)
    with m.lop(1):
        san_khau(c, t); [chum(c, 480 + s * 250, 1160, -90 + s * 22 + 8 * math.sin(t * 2 + s), 150, 1100, mm, .3) for s, mm in ((-1, "#FF3B5C"), (0, "#2BE38B"), (1, "#3D7BFF"))]
        for i, (x, mm) in enumerate(((190, "#FF5470"), (480, "#3BE08F"), (770, "#5A93FF"))): hat_led(c, x, 1215 + (30 if i == 1 else 0), 1.08 * nay((t - .1 - .1 * i) / .3, 2.0), mm, t, i)
    dan_nhan(c, t, a, 480, 1430, "MẤY HẠT LED THÔI!", mau=VANG, chu=MUC, co=92); dan(c, dong_nho("Hình minh họa bên trong đèn", 28), 480, 470, em((t - .3) / .2)); toi_goc(c, .55)
def S7(c, t):                       # một tia vô, cả chùm đốm ra; rồi chụp xoay, đốm chạy
    a = luc(0, "nhiều") - .05; b = luc(0, "bẻ") - .1; x_ = SCRIPT[K.get(7, 0)][0][1]; tu = [q for q in tu_gio(x_, SENT[K.get(7, 0)][0][1])]; r2 = [q[1] for q in tu if _s(q[0]) == "xoay"][0]; r3 = [q[1] for q in tu if _s(q[0]) == "chạy"][0] - .1; X0, Y0 = 170, 920
    if t < r3 + .12:
        xo = 34 * max(0, t - r2 + .05); m = May(c, kf(t, (0, 1.08), (.3, 1.0), (r2, 1.04, em), (r3 + .12, 1.5, vo)), 540, 960); goc = (-58, -29, 0, 29, 58)
        with m.lop(.5): long_chup(c, t, 170, 920); c.save(); c.clipRect(skia.Rect.MakeLTRB(-900, -900, 2000, 3000)); toi(c, .45, "#0E0736"); c.restore(); mat_cat(c, t, 170, 920, 4 * t, .38)
        with m.lop(1):
            for i in range(-9, 10): pass
            sang_ = [(X0, "#FF3B5C", 0, 0.0)] + ([(X0, "#3D7BFF", 10, r2), (X0, "#2BE38B", -10, r2)] if t > r2 else [])
            pan = [g + (xo % 29) for g in (-87, -58, -29, 0, 29, 58)]
            quat = _01((t - .15) / .2)
            for _, mm, le, t0 in sang_:
                for i, g in enumerate(pan):
                    if abs(g) > 76: continue
                    tt = b + .1 * (i - 1) if t < r2 else -1; rad = math.radians(g + le * .5); px, py = X0 + 380 * math.cos(math.radians(g)), Y0 + 380 * math.sin(math.radians(g)); mo = _01((76 - abs(g)) / 14)
                    chum(c, X0 + 30, Y0, g, 60, 380, mm, .5 * quat * mo, 12)
                    if t > tt: k = nay((t - tt) / .22, 2.4); g2 = g + le + (g * .12); R = 330 * min(1, max(0, (t - tt) / .15)); chum(c, px, py, g2, 34, 420, mm, .85 * mo, 16); dx, dy = px + 330 * math.cos(math.radians(g2)), py + 330 * math.sin(math.radians(g2)); quang(c, dx, dy, 170, mm, .5 * k * mo); c.save(); c.translate(dx, dy); c.rotate(g2); c.drawImageRect(_dom_mem(mm), skia.Rect.MakeLTRB(-78 * k, -58 * k, 78 * k, 58 * k), LAY_, skia.Paint(BlendMode=_pl, Alphaf=mo)); c.restore()
            for i, g in enumerate(pan):
                if abs(g) > 80: continue
                k = nay((t - a - .05 * i) / .28, 1.6) if t < r2 else 1; mo = _01((80 - abs(g)) / 10); c.save(); c.translate(X0 + 380 * math.cos(math.radians(g)), Y0 + 380 * math.sin(math.radians(g))); c.rotate(g); c.scale(.42 * k, k)
                p = skia.Path(); [(p.moveTo if j == 0 else p.lineTo)(104 * math.sin(j * math.pi / 3), -104 * math.cos(j * math.pi / 3)) for j in range(6)]; p.close(); c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(-90, -90), skia.Point(90, 90)], [_c4("#F3E8FF", .75 * mo).toColor(), _c4("#9A6BFF", .35 * mo).toColor()]))); c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=9, StrokeJoin=skia.Paint.kRound_Join, Color4f=_c4("#FFFFFF", .95 * mo))); c.restore()
            hat_led(c, X0 - 10, Y0 + 80, 1.25, "#FF5470", t, 0, tay=.5)
        dan_nhan(c, t, a, 520, 1420, "NHIỀU MẶT CẮT", mau="#7A4BE0", co=88, den=b); dan_nhan(c, t, b, 520, 1420, "MỖI MẶT, MỘT ĐỐM", mau=VANG, chu=MUC, co=78, den=r2); dan_nhan(c, t, r2, 520, 1420, "CHỤP XOAY", mau=DO, co=100)
        loe_trang(c, .6 * vo((t - r3 + .05) / .17))
    else:
        u = t - r3 - .12; m = May(c, 1.7 - .7 * ra(u / .45) + .03 * u, 540, 960); xo = 58 * u
        with m.lop(.8): phong_toi(c, 1450, "#5E1234", "#2A0A20"); quang(c, 60, 500, 900, "#FF3B3B", .34); quang(c, 940, 800, 950, "#FF8A2E", .26); dom(c, t, 480, 760, 480, xo, 1, 1.0, 0); c.save(); c.clipRect(skia.Rect.MakeLTRB(-900, 1450, 2000, 2500)); dom(c, t, 480, 1640, 420, -xo, .9, 1.2, 0, dep=.3); c.restore()
        with m.lop(1): bong_san(c, 480, 1490, 120, 18, .8); den_that(c, t, 480, 1500, 230, 0, 1, neo=(.5, 1)); [dom_nguoi(c, t, lambda q, w=w, x=x, h=h: nv(q, w, x, 1540, h, t + p, "len_troi", mat="cuoi", dt="nhun", vien_bong=False, bong=False), .5) for w, x, h, p in (("T", 190, 700, 0), ("G", 760, 660, .25))]
        dan_nhan(c, t, r3 + .2, 480, 520, "KHẮP PHÒNG!", mau=VANG, chu=MUC, co=112); loe_trang(c, .6 * (1 - u / .14)); toi_goc(c, .5)

# ================= mẹo đặt đèn =================
@lru_cache(None)
def _o_cong_tac(): return lop_svg(r_(10, 10, 380, 520, "#FFFFFF", 40) + r_(90, 110, 220, 320, "#E3E7EC", 26), 400, 540)
def cong_tac_to(c, x, y, k, bat): dan(c, _o_cong_tac(), x, y, k); sv(c, r_(-92, -150, 184, 300, "#F7F9FB", 20) + (p_("M-92 0 L92 0 L92 130 Q92 150 72 150 H-72 Q-92 150 -92 130 Z", "#C9D0D8", 0) if bat else p_("M-92 0 L92 0 V-130 Q92 -150 72 -150 H-72 Q-92 -150 -92 -130 Z", "#C9D0D8", 0)) + c_(0, 92 if not bat else -92, 13, DO if bat else "#9AA4B0", 5) + r_(-92, -150, 184, 300, "none", 20), x, y, k, bong=False)
def S8(c, t):
    a = luc(0, "tắt") - .02; o = luc(0, "đi") - .12; f = luc(0, "xa") - .22; n = luc(0, "gần") - .22; tat_ = t > o
    if t < f:
        m = May(c, kf(t, (0, 1.12), (.3, 1.0), (o, 1.04, em), (o + .14, 1.1), (f, 1.12, em)), 540, 960, 0, lac(t, o, .25, 8)); s = 0 if tat_ else 1
        with m.lop(.6): full(c, "#F2E3C6" if s else "#2A2558"); [sv(c, p_(f"M{x} -300 V2400", s="#E8D3AC" if s else "#332D69", v=22), bong=False) for x in range(-200, 1500, 150)]
        with m.lop(1): tuyp(c, 480, 610 + (40 * ra((t - o) / .3) if tat_ else 0), .80, "ngu" if t > o + .28 else "hoang", s, t, rot=5 * ra((t - o) / .3) if tat_ else 0, cavat=True); (sv(c, p_("M-150 20 Q-60 -120 110 -110 Q190 -100 220 10 Q150 -50 90 -20 Q-20 10 -150 20 Z", "#5C6BC0") + c_(222, 18, 26, "#FFFFFF", 6), 420, 575, .9 * nay((t - o - .3) / .25), 4) if t > o + .3 else None); cong_tac_to(c, 440, 1110, .84, not tat_)
        q = kf(t, (0, 1), (o - .02, 0, em), (o + .1, .0), (o + .35, .16)); tay_minh(c, 672 + 260 * q, 1340 + 260 * q, 2.0, -34, "chi", "G")
        dan_nhan(c, t, a, 400, 1475, "TẮT ĐÈN TRẦN", "MẸO NÈ", mau=XANH, co=84); toi_goc(c, .4)
        if t > o + .35: [chu(c, "z", 760 + 40 * i + 8 * math.sin(t * 3 + i), 500 - 46 * i - 20 * ((t - o) % 1), 50 + 14 * i, "#FFFFFF", mo=.9) for i in range(3)]
        return
    xa = kf(t, (f, 330), (f + .65, 700, em), (n, 700), (n + .55, 205, em)); q = (xa - 205) / 495; m = May(c, 1.0 + .02 * (t - f), 540, 960); xo = 26 * t
    with m.lop(1):
        phong_toi(c, 1180, "#0C4A50", "#08282E"); [sv(c, p_(f"M{480+(x-480)*.9} 1180 L{480+(x-480)*3.4} 2000", s="#14545A", v=6), bong=False) for x in range(-600, 1600, 180)]; quang(c, 480, 720, 900, "#18A59A", .32)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-900, -900, 2000, 1180)); dom(c, t, 480, 740, xa, xo, 1.0 - .22 * q, 1.0, 0); c.restore()
        W = 190 + 330 * q; Y = 1235 + 250 * q; bong_san(c, 480, Y - 6, W * .4, W * .07, 1.2); dan(c, _de_den(), 480, Y, W / 330, neo=(.5, .9)); den_that(c, t, 480, Y - W * .16, W, 0, 1.0, neo=(.5, 1))
        chum(c, 480, Y - W * .8, -90, 100 + 380 * q, 560 + 240 * q, "#C98BFF", .22)
    if t < n: neon(c, "XA TƯỜNG", 480, 490, 92, "#35E0FF", nay((t - f - .1) / .3)); dan_nhan(c, t, luc(0, "to") - .1, 480, 610, "ĐỐM TO", mau="#7A4BE0", co=84)
    else: neon(c, "SÁT TƯỜNG", 480, 490, 92, "#FFC531", nay((t - n - .05) / .3)); dan_nhan(c, t, luc(0, "nhỏ") - .1, 480, 1370, "NHỎ MÀ RÕ", mau="#7A4BE0", co=84)
    toi_goc(c, .5)
@lru_cache(None)
def _de_den(): return lop_svg(p_("M90 90 H210 L232 128 H68 Z", "#F4F6F8") + r_(110, 20, 80, 76, "#FFFFFF", 12), 300, 140)

# ================= vặn, cắm, bật =================
@lru_cache(None)
def _o_dien(): return lop_svg(r_(10, 10, 330, 430, "#FFFFFF", 34) + r_(46, 60, 258, 330, "#F0F2F5", 24, 5) + r_(124, 130, 26, 66, "#3B4152", 8, 0) + r_(200, 130, 26, 66, "#3B4152", 8, 0) + r_(124, 262, 26, 66, "#3B4152", 8, 0) + r_(200, 262, 26, 66, "#3B4152", 8, 0), 350, 450)
@lru_cache(None)
def _co_ngong():
    s = "M96 420 C240 420 300 460 420 440 C560 414 560 330 560 236"; return lop_svg(r_(4, 386, 40, 16, "#C9A24A", 4, 4) + r_(4, 438, 40, 16, "#C9A24A", 4, 4) + r_(38, 340, 84, 160, "#FFFFFF", 22) + p_(s, s=MUC, v=46) + p_(s, s="#DDE3EA", v=32) + p_(s, s="#97A3B0", v=32, them='stroke-dasharray="7 11"') + p_("M488 96 H632 L616 246 H504 Z", "#FFFFFF") + p_("M504 120 L512 226", s="#D5DBE2", v=9), 660, 520)
def S9(c, t):
    v = luc(0, "vặn") - .15; k = luc(0, "cắm", K.get(9, 0)); tu = tu_gio(SCRIPT[K.get(9, 0)][0][1], SENT[K.get(9, 0)][0][1]); k = [q[1] for q in tu if _s(q[0]) == "cắm"][1] - .18; b = luc(0, "bật") - .05; e = [q[1] for q in tu if _s(q[0]) == "khỏi"]; h = e[0] - .05; h2 = e[1] - .05; N = t - b; sg = 0 if N < 0 else _01(N / .15)
    m = May(c, kf(t, (0, 1.0), (v, 1.16, em), (k, 1.2, em), (k + .3, 1.12), (b, 1.14, em), (b + .1, 1.2), (h, .98, em), (9, 1.0, em)), kf(t, (0, 600), (k, 600), (k + .4, 500, em), (b, 500), (h, 540, em)), kf(t, (0, 960), (v, 900, em), (k, 900), (h, 960, em)), 0, lac(t, k + .26, .25, 10))
    with m.lop(1):
        full(c, "#F7B9A6"); [sv(c, p_(f"M-700 {y} H1800", s="#F0A892", v=6), bong=False) for y in range(0, 2200, 170)]
        if sg: toi(c, .72 * sg, "#1C1046"); quang(c, 100, 500, 900, "#FF2E93", .3 * sg); quang(c, 900, 900, 900, "#2E6BFF", .3 * sg); dom(c, t, 640, 660, 420, 46 * N, 1.0, 1.0, 0, hien=ra(N / .6))
        dan(c, _o_dien(), 122, 1220, .92); s = 1 - ra((t - k) / .26) if t > k else 1; X = -55 + 215 * s; Y = 0
        c.save(); c.translate(X, Y); dan(c, _co_ngong(), 116, 711, 1.0, neo=(0, 0)); q = _01((t - v) / max(.1, k - .12 - v)); xo = math.cos(q * math.pi * 6); y = 893 - 170 * (1 - em(q)); den_that(c, t, 720, y, 385, 3 * math.sin(q * math.pi * 6) * (q < 1), sg if sg else .55, sx=1 - .16 * abs(math.sin(q * math.pi * 6)) if 0 < q < 1 else 1, neo=(.5, 1)); 
        dan(c, _mieng_dui(), 720, 808, 1.0, neo=(.5, 0)); c.restore()
        if t < b: tay_minh(c, kf(t, (k - .14, 772 + X), (k + .02, 420 + X)) - 120 * (1 - s) * (t > k), kf(t, (k - .14, 960), (k + .02, 1300)), 1.7, kf(t, (k - .14, -42), (k + .02, -28)) + 9 * math.sin(q * 19) * (q < 1), "nam", "G") if t > .1 else None
    for i, (s_, t0, t1) in enumerate((("VẶN BÓNG", v, k), ("CẮM Ổ ĐIỆN", k, b), ("BẬT!", b, h))): dan_nhan(c, t, t0, 262, 540, s_, f"BƯỚC {i+1}", mau=(XANH, "#5C6BC0", DO)[i], co=(70, 66, 100)[i], den=t1)
    for t0, x, f, s_ in ((h, 610, _khoan, "KHỎI KHOAN"), (h2, 905, _ghe, "KHỎI LEO")):
        if t > t0: q = nay((t - t0) / .28); sv(c, c_(0, 0, 122, "#FFFFFF"), 270, x, .9 * q); dan(c, f(), 270, x, .8 * q); dan(c, _cam_o(), 270, x, .9 * 1.0 * nay((t - t0 - .15) / .22, 2.4)); dan(c, nhan(s_, mau=DO, co=44), 270, x + 112, q)
    toi_goc(c, .35)
    e_ = SC_LEN[K.get(9, 0)]; bia(c, _01((t - e_ + .16) / .15))
@lru_cache(None)
def _mieng_dui(): return lop_svg(p_("M4 24 Q76 44 148 24 L132 174 H20 Z", "#FFFFFF") + p_("M22 56 L30 154", s="#D5DBE2", v=9), 152, 182, .4)
@lru_cache(None)
def _khoan(): return lop_svg(r_(30, 60, 130, 62, "#35B5AC", 18) + p_("M52 118 H104 L92 186 H54 Z", "#2B2F45") + p_("M158 76 L186 82 V100 L158 106 Z", "#8893A8", 6) + p_("M186 91 H236", s=MUC, v=13) + p_("M186 91 H234", s="#C9D0D8", v=5), 240, 200)
@lru_cache(None)
def _ghe(): return lop_svg(r_(40, 40, 130, 26, "#E8842C", 10) + p_("M58 66 L40 190 M152 66 L170 190 M52 128 H160", s=MUC, v=22) + p_("M58 66 L40 190 M152 66 L170 190 M52 128 H160", s="#E8842C", v=10), 210, 210)
@lru_cache(None)
def _cam_o(): return lop_svg(p_("M46 46 L214 214", s=DO, v=24) + c_(130, 130, 118, "none", 0) + f'<circle cx="130" cy="130" r="116" fill="none" stroke="{DO}" stroke-width="22"/>', 260, 260, 0, 0)
def bia(c, k):                      # hai bìa sách sập lại
    if k <= 0: return
    for s in (-1, 1): X = 540 + s * (545 * (1 - vo(k)) + 0); sv(c, r_(0 if s > 0 else -700, -60, 700, 2100, "#2F6FB5", 0) + r_(20 if s > 0 else -640, 40, 620, 1840, "none", 20, 6, f'opacity=".35"') + r_(0 if s > 0 else -46, -60, 46, 2100, "#1F4F86", 0, 5), X, 0, bong=False)
    if k > .5: chu(c, "TẬP", 270, 860, 130, "#FFFFFF", mo=(k - .5) * 2); chu(c, "TOÁN", 810, 860, 130, "#FFFFFF", mo=(k - .5) * 2)

# ================= giới hạn: học bài thì gọi đèn trần =================
@lru_cache(None)
def _sach(): return lop_svg(p_("M20 60 Q210 0 400 60 Q590 0 780 60 V330 Q590 270 400 330 Q210 270 20 330 Z", "#FFFDF4") + p_("M400 60 V330", v=6) + "".join(p_(f"M{70} {y} Q210 {y-34} 350 {y} M{450} {y} Q590 {y-34} 730 {y}", s="#7D8AA0", v=9) for y in range(108, 300, 42)), 800, 350)
def S10(c, t):
    b = luc(1, 0) - .05; g = luc(1, "học") - .1; l = luc(1, "bật") - .15; N = t - l; s = 0 if N < 0 else _01(N / .2); m = May(c, kf(t, (0, 1.14), (b, 1.18, em), (b + .16, 1.05), (l, 1.06, em), (l + .2, 1.0), (9, 1.03, em)), 540, 1000)
    with m.lop(.7):
        phong_toi(c, 1500, "#123A66"); dom(c, t, 480, 700, 430, 52 * t, 1 - s, 1.0, 0) if s < 1 else None
        if s: c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2000, 3000), skia.Paint(Color4f=_c4("#CFE6E0", s)))
    with m.lop(1):
        ve = lambda q: nv(q, "T", 480, 2010, 1240, t, "gay_co" if t < l else "", mat="nghi" if t < b else "met" if t < l else "vui", nx=1.5 * math.sin(t * 9) if t < b else 0, ny=1.2 if t < l else -1.2, bong=False, vien_bong=False); (dom_nguoi(c, t, ve, .55) if s < .5 else ve(c))
        def bk(q): ban_go(q, 1400); dan(q, _sach(), 480, 1385, 1.05)
        dom_nguoi(c, t * 1.6, bk, .8) if s < .5 else bk(c)
        if N > 0: y, _ = rot_nay(t, l, -620, .26); tuyp(c, 480, 590 + y, .84, "khoai", s, t, noi=.5 + .5 * math.sin(t * 22) if N < .9 else 0, ly=1, rot=4 * tat(t, l + .2, .6) * math.sin(t * 16))
    if t < b: [chu(c, "?", x, y, 130, mm, nay((t - .3 - .12 * i) / .3), 14 * math.sin(t * 5 + i)) for i, (x, y, mm) in enumerate(((130, 640, "#FF7AC8"), (860, 600, "#FFC531"), (800, 860, "#35E0FF")))]
    dan_nhan(c, t, b + .25, 480, 570, "ĐỂ VUI THÔI", mau="#7A4BE0", co=104, den=l - .05); dan_nhan(c, t, l + .3, 480, 1455, "HỌC BÀI: GỌI TUI", "ĐÈN TRẦN", mau=XANH, co=84)
    dan(c, dong_nho("Ai nhạy với ánh sáng nhấp nháy thì đừng dùng", 28), 480, 1180 if False else 448, em((t - b) / .2) * (1 - em((t - l + .1) / .1)) if t > b else 0) if t > b else None
    toi_goc(c, .4); bia(c, 1 - _01(t / .26))

# ================= kết, khép vòng =================
def S11(c, t):
    g = luc(0, "giỏ") - .1; n = luc(0, "Còn") - .1; h = [q[1] for q in tu_gio(SCRIPT[K.get(11, 0)][0][1], SENT[K.get(11, 0)][0][1]) if _s(q[0]) == "họp"][0] - .06; e = SC_LEN[K.get(11, 0)]; cu = e - .2
    if t >= h:
        if t < cu: S0(c, 1.0 + luc(0, "họp", K.get(0, 0)) + (t - h) * .5); loe_trang(c, .6 * (1 - (t - h) / .18)); dan_nhan(c, t, h, 480, 1425, "GIỐNG HỌP?", mau="#5C6BC0", co=112); return
        M0(c, 0.0); loe_trang(c, .8 * (1 - (t - cu) / .2)); return
    m = May(c, kf(t, (0, 1.12), (.35, 1.0), (g, 1.0), (h, 1.05, em)), 540, 960)
    with m.lop(.6): dan(c, _tuong_hop(), 540, 800, 1.06); toi(c, .80, "#170C44"); quang(c, 60, 500, 950, "#FF2E93", .45); quang(c, 960, 800, 950, "#2E6BFF", .45); dom(c, t, 480, 900, 470, 50 * t, 1.0, 1.0, 0)
    with m.lop(1):
        tuyp(c, 480, 715 + 14 * abs(math.sin(t * 6.3)), .70, "kinh", 0, t, rot=7 * math.sin(t * 6.3), chop=0); bang_ron(c, "TIỆC TẤT NIÊN", 480, 520, 1.0, 2 * math.sin(t * 6.3)); dom_nguoi(c, t, lambda q: hai_dua(q, t, 1, "cuoi", "cuoi"), .45); ban_tiec(c, t, 1, True)
    giay_mau(c, t, .1, 480, 1150, 60, 1.2); giay_mau(c, t, 1.5, 480, 1100, 46, 1.0)
    if t < n and t > g: k = nay((t - g) / .3); dan(c, nut_gio(), 420, 1410, k * (1 + .03 * math.sin(t * 12))); sv(c, p_("M-22 -60 H22 V20 H56 L0 84 L-56 20 H-22 Z", VANG), 120, 1300 + 16 * abs(math.sin(t * 8)), k, 24)
    dan_nhan(c, t, n + .1, 480, 1420, "GIỐNG TIỆC HAY", "CÒN NHÀ BẠN?", mau=VANG, chu=MUC, co=88); toi_goc(c, .5)

# ---------- cảnh mới của bản 'c' ----------
def tia_nen(c, t, m1, m2, x=480, y=700):
    full(c, m1)
    for i in range(12): a = i * 30 + t * 14; q = skia.Path(); q.addPoly([skia.Point(x, y)] + [skia.Point(x + 2300 * math.cos(math.radians(a + d)), y + 2300 * math.sin(math.radians(a + d))) for d in (0, 15)], True); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4(m2)))
def tiec_(c, t, k_=1.0):                # phòng trọ lúc đèn xoay quậy
    quang(c, 60, 500, 950, "#FF2E93", .5 * k_); quang(c, 960, 800, 950, "#2E6BFF", .5 * k_); dom(c, t, 480, 900, 470, 60 * t, 1.0, 1.0, 0, hien=k_)
def M0(c, t):                           # đèn trần khóc lóc, ngón tay khổng lồ bấm cái tách, phòng biến thành sàn nhảy
    o = luc(0, "đi", 0) + .02; b = luc(0, "biến", 0) - .1
    if t < o + .12:
        m = May(c, kf(t, (0, 1.25), (.25, 1.05), (o, 1.1, em)), 540, 960, 0, [7 * math.sin(t * 57), 5 * math.cos(t * 49)]); bat = t < o
        with m.lop(1):
            tia_nen(c, t, "#FFC93C" if bat else "#1A1846", "#FF9F1C" if bat else "#221F58"); quang(c, 480, 760, 700, "#FFFFFF", .6 * bat)
            tuyp(c, 480, 800, .98, "hoang", 1 if bat else 0, t, rot=5 * math.sin(t * 26), day_=900, lx=.4, ly=1.2, noi=.7 + .3 * math.sin(t * 30))
            for s in (-1, 1):
                for i in range(2): u = (t * 1.7 + i * .5 + .3 * (s > 0)) % 1; sv(c, p_("M0 -30 Q28 10 0 30 Q-28 10 0 -30 Z", "#58C6F2", 7), 480 + s * (150 + 190 * u), 830 + 260 * u * u - 60 * u, 1.1, -s * 30)
            cong_tac_to(c, 440, 1330, .86, bat); q = 1 - em(t / max(.1, o)); tay_minh(c, 660 + 130 * q, 1560 + 130 * q, 2.1, -34, "chi", "G")
        dan_nhan(c, t, -.3, 480, 480, "ĐỪNG TẮT TUI!", mau=DO, co=112); toi_goc(c, .35); return
    if t < b:
        full(c, "#050410"); u = t - o - .12; dan_nhan(c, t, o + .12, 480, 480, "3... 2... 1...", mau="#5C6BC0", co=112)
        for i, (x, y, k, n_) in enumerate(((300, 1000, 1.25, 1), (700, 1080, 1.05, -1))): mat_toi(c, x, y, k, t, n_, 1.0 if .08 > u else 0)
        toi_goc(c, .4); return
    u = t - b; m = May(c, kf(t, (b, 1.6), (b + .22, 1.0, ra), (9, 1.07, em)), 540, 960, 0, lac(t, b, .4, 18))
    with m.lop(.6): dan(c, _tuong_hop(), 540, 800, 1.06); toi(c, .80, "#170C44"); tiec_(c, t, min(1, .3 + u * 3))
    with m.lop(1): dom_nguoi(c, t, lambda q: hai_dua(q, t, 1, "cuoi", "cuoi"), .45); ban_tiec(c, t, 1, True); chum(c, 488, 1240, -90 + 30 * math.sin(t * 3), 150, 1500, "#FF3BD8", .3)
    giay_mau(c, t, b, 480, 1000, 60, 1.2); loe_trang(c, .8 * tat(t, b, .2)); dan_nhan(c, t, b + .05, 480, 480, "THÀNH SÀN NHẢY!", mau="#FF2E93", co=104); toi_goc(c, .45)
def M1(c, t):                           # món hàng thật choán khung, chùm sáng quét khắp nơi
    v = luc(0, "vặn") - .1; m = May(c, kf(t, (0, 1.5), (.24, 1.0), (v, 1.05, em), (v + .15, 1.13), (9, 1.18, em)), 540, 960, 0, rung_(t, (.1, .4, 16), (v, .3, 10)))
    with m.lop(.6): phong_toi(c, 1500, "#2A1660", "#170E40"); quang(c, 60, 420, 900, "#FF2E93", .45); quang(c, 960, 900, 950, "#2E6BFF", .45); dom(c, t, 480, 760, 500, 60 * t, 1.0, 1.0, 0, hien=ra(t / .5))
    with m.lop(1):
        [chum(c, 480, 740, g + 16 * math.sin(t * 1.9 + g), 130, 1500, MAU_DEN[i], .45) for i, g in enumerate((-160, -128, -90, -52, -20, 22, 160))]
        den_that(c, t, 480, 900, 700 * (1 + .35 * (1 - ra(t / .2))), 3 * math.sin(t * 6.3), 1.0, sx=1 - .12 * abs(math.sin((t - v) * 9)) * tat(t, v, .9)); tia_toc(c, t, tat(t, .02, .35), 480, 760, "#FFFFFF", 520)
    neon(c, "ĐÈN LED XOAY 360°", 480, 1385, 92, "#FF4FD8", nay((t - .15) / .3)); dan(c, dong_nho("Ảnh thật của shop", 30), 480, 1470, em((t - .4) / .2)); dan_nhan(c, t, v, 480, 480, "VẶN VÔ LÀ QUẨY!", mau=VANG, chu=MUC, co=100); giay_mau(c, t, .1, 480, 1000, 50, 1.1); giay_mau(c, t, v, 480, 900, 40, 1.0)
    loe_trang(c, .85 * (1 - t / .2)); toi_goc(c, .45)
CANH = [M0, M1, S6, S7, S0, S2, S8, S9, S10, S11]
TIENG, NHAC, NEN_TIENG = [], {0: "vui"}, {}
if os.path.exists(f"{VD}/tieng.py"): exec(open(f"{VD}/tieng.py", encoding="utf-8").read())
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC, globals().get("LANG", ())); print(TOTAL)
    else: chay()
