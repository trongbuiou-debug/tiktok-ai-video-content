"""Tai nghe dây Halfsun: "Ca sĩ bị nhốt trong lu". Tai nghe cũ nghe gì cũng ù như hát trong lu; sân khấu đêm, đèn neon, củ loa có chân tay."""
import os
NGHI = {(0, 1): .1, (0, 'cuoi'): .25, (1, 'cuoi'): .55, (2, 'cuoi'): .3, (3, 'cuoi'): .4, (4, 'cuoi'): .35, (5, 'cuoi'): .35, (6, 'cuoi'): .35, (7, 'cuoi'): .35, (8, 1): .1, (8, 'cuoi'): .75}
exec(open(os.environ.get("DAU_PHIM", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/dau_phim.py"), encoding="utf-8").read())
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
# ---------- bản đợt 43 tới 52: đồ dùng chung ----------
def dau_to(c, who, x, y, k, t=0.0, mat="vui", rot=0.0, noi=None, chop=None, **tt):      # mặt cận, tâm mặt ở (x, y); k=1 cỡ gốc
    p = khop.tu_the(mat=mat, noi=min(1.0, noi_muc(who, GT) * 1.05) if noi is None else noi, chop=(0 if mat == "soc" else _chop(GT, 0 if who == "G" else 1.3)) if chop is None else chop, **tt); cx, cy = khop.MAT_TAM[who]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.translate(-cx, -cy); co_bong(c, lambda q: khop.dau(q, who, p, khop.Bien())); c.restore()
def nen_doc(c, *mau, y0=0, y1=1920): c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, 3500), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [_c4(h).toColor() for h in mau])))
def tia_xoay(c, t, mau, cx=480, cy=960, n=14, v=10, a=1.0):
    p = skia.Path()
    for i in range(n): g = math.radians(t * v + 360 * i / n); w = math.pi / n / 1.0; p.moveTo(cx, cy); p.lineTo(cx + 2400 * math.cos(g), cy + 2400 * math.sin(g)); p.lineTo(cx + 2400 * math.cos(g + w), cy + 2400 * math.sin(g + w)); p.close()
    c.drawPath(p, skia.Paint(AntiAlias=True, Color4f=_c4(mau, a)))
def cham_nen(c, mau, b=130, r=26, dx=0.0, a=1.0):
    P = skia.Paint(AntiAlias=True, Color4f=_c4(mau, a)); [c.drawCircle(x * b + (y % 2) * b / 2 + dx % b - 200, y * b * .8 - 100, r, P) for y in range(22) for x in range(12)]
def soc_nen(c, mau, b=120, dx=0.0, xien=0, a=1.0):
    P = skia.Paint(AntiAlias=True, Color4f=_c4(mau, a))
    for i in range(-8, 16): x = i * 2 * b + dx % (2 * b); q = skia.Path(); q.moveTo(x, -200); q.lineTo(x + b, -200); q.lineTo(x + b - xien, 2200); q.lineTo(x - xien, 2200); q.close(); c.drawPath(q, P)
def mat_vat(kieu="thuong", nx=0.0, ny=0.0, noi=0.0, w=40, vien=MUC, mieng=True):          # mắt miệng SVG cho đồ vật, tâm (0,0)
    o = ""
    for s in (-1, 1):
        X = s * w
        if kieu == "met": o += p_(f"M{X-20} -4 q20 16 40 0", s=vien, v=8)
        elif kieu in ("cuoi", "vui") and kieu == "cuoi": o += p_(f"M{X-20} 6 q20 -26 40 0", s=vien, v=9)
        elif kieu == "gian": o += c_(X, 0, 17, "#FFFFFF", 6) + c_(X + 5 * nx, 3 + 4 * ny, 8, vien, 0) + p_(f"M{X+s*26} -32 L{X-s*18} -14", s=vien, v=9)
        else: r = 25 if kieu == "soc" else 19; o += c_(X, 0, r, "#FFFFFF", 6) + c_(X + 7 * nx, 6 * ny, r * (.36 if kieu == "soc" else .55), vien, 0) + (c_(X + 7 * nx - 4, 6 * ny - 5, 4, "#FFFFFF", 0) if kieu != "soc" else "")
    if not mieng: return o
    if noi > .12: return o + p_(f"M-20 {34} Q0 {28} 20 34 Q18 {38+34*noi:.0f} 0 {40+36*noi:.0f} Q-18 {38+34*noi:.0f} -20 34 Z", "#8E1B2C", 6)
    return o + (c_(0, 46, 13, "#8E1B2C", 6, 17) if kieu == "soc" else p_("M-20 52 Q0 34 20 52", s=vien, v=8) if kieu in ("met", "gian", "buon") else p_("M-24 34 Q0 66 24 34 Z", "#8E1B2C", 7) if kieu in ("cuoi", "vui") else p_("M-16 42 Q0 54 16 42", s=vien, v=7))
def anh_shop(c, t, t0, y=1492, s="Ảnh thật của shop"): dan(c, dong_nho(s, 26), 480, y, em((t - t0) / .2)) if t > t0 else None
def buoc(c, t, L, mau="#1F7A54", y=500, co=88):                         # ba bước: nhãn thay nhau, dưới có ba chấm tiến độ
    for i, (t0, s) in enumerate(L):
        e = L[i + 1][0] if i + 1 < len(L) else 9e9; dan_nhan(c, t, t0, 480, y, f"{i+1}. {s}", mau=mau, co=co, den=e)
        c.drawRoundRect(skia.Rect.MakeXYWH(300 + i * 126, 1482, 108, 18), 9, 9, skia.Paint(AntiAlias=True, Color4f=_c4("#22264B", .35))); k = _01((t - t0) / max(.2, min(e, SC_LEN[SC] + .01) - t0)); k > 0 and c.drawRoundRect(skia.Rect.MakeXYWH(300 + i * 126, 1482, 108 * k, 18), 9, 9, skia.Paint(AntiAlias=True, Color4f=_c4(mau)))
def cat_giay(c, m): return m
def tan_ra(c, t, t0, x, y, n=14, r0=90, r1=420, mau="#FFFFFF", v=14, dai=.35):    # vạch bung ra một lần
    u = (t - t0) / dai
    if 0 <= u < 1:
        for i in range(n): g = 6.283 * i / n + .2; a = r0 + (r1 - r0) * ra(u); b = r0 + (r1 - r0) * ra(max(0, u - .25) / .75) ; c.drawLine(x + a * math.cos(g), y + a * math.sin(g), x + b * math.cos(g), y + b * math.sin(g), skia.Paint(AntiAlias=True, StrokeWidth=v * (1 - u * .6), StrokeCap=skia.Paint.kRound_Cap, Color4f=_c4(mau)))
def gio_goc(c, t, m="giỏ", j=0, x=430, y=1400, **k): keu_mua(c, t, luc(j, m) - .1, x, y, **k)
@lru_cache(None)
def _viet(s, co, mau, f="PatrickHand-Regular"): k = 2; F = ImageFont.truetype(f"/mnt/project-files/characters/nhan-vat-moi/bo-dung/font/{f}.ttf", int(co * k)); a = Image.new("RGBA", (int(F.getlength(s) + 20 * k), int(co * 1.7 * k)), (0, 0, 0, 0)); ImageDraw.Draw(a).text((10 * k, a.height / 2), s, font=F, fill=_hex(mau), anchor="lm"); return Lop(_sk(a), a.width / k, a.height / k)
def viet(c, s, x, y, co=90, mau="#1F4FB8", hien=1.0, rot=0.0, guong=False, mo=1.0, f="PatrickHand-Regular", giua=False):    # chữ viết tay hiện dần từ trái; trả về bề rộng đã hiện
    L = _viet(s, co, mau, f); c.save(); c.translate(x, y); c.rotate(rot); guong and c.scale(-1, 1); c.clipRect(skia.Rect.MakeLTRB(-9 if not giua else -L.w / 2, -L.h, (L.w if not giua else L.w) * _01(hien) - (L.w / 2 if giua else 0), L.h)); dan(c, L, 0, 0, neo=(.5 if giua else 0, .5), mo=mo); c.restore(); return L.w * _01(hien)
def giay_ke(c, x0=0, y0=0, w=1080, h=1920, b=92, nen_="#FFFDF4", ke="#A9CBEA", le="#F09AA5", x_le=140, oly=False):       # trang vở kẻ hàng
    c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), skia.Paint(Color4f=_c4(nen_)))
    if oly: [c.drawLine(x, y0, x, y0 + h, skia.Paint(StrokeWidth=2, Color4f=_c4(ke, .6))) for x in range(int(x0), int(x0 + w), b // 4)]; [c.drawLine(x0, y, x0 + w, y, skia.Paint(StrokeWidth=2, Color4f=_c4(ke, .6))) for y in range(int(y0), int(y0 + h), b // 4)]
    [c.drawLine(x0, y, x0 + w, y, skia.Paint(StrokeWidth=4, Color4f=_c4(ke))) for y in range(int(y0 + b), int(y0 + h), b)]; c.drawLine(x0 + x_le, y0, x0 + x_le, y0 + h, skia.Paint(StrokeWidth=5, Color4f=_c4(le)))
TEM = ("TAI NGHE DÂY HALFSUN", "49a", "#0E5C7A")
CHUYEN.update({1: ("pha", lambda A, B, p: song_am(A, B, p), .15, .4), 2: ("quet", 1), 3: ("pha", lambda A, B, p: cua_cuon(A, B, p, True), .05, .4), 4: ("chui", 480, 1000), 5: ("pha", lambda A, B, p: vo_o(A, B, p), .15, .25), 6: ("doc", 1), 7: ("pha", lambda A, B, p: dai_cheo(A, B, p, ("#FF4FA0", "#3FC9E0", "#22264B")), .1, .4), 8: ("pha", lambda A, B, p: song_am(A, B, p), .15, .4)})
def song_am(A, B, p):                                                 # cột nhạc dựng lên che màn hình rồi hạ xuống
    o = (A if p < .5 else B).copy(); d = ImageDraw.Draw(o); n = 12; k = 1 - abs(2 * p - 1)
    for i in range(n): h = 1920 * min(1, max(0, k * 1.9 - .5 * abs(math.sin(i * 1.7 + 1)))); x = 1080 * i / n; h > 2 and d.rectangle([x, 1920 - h, x + 91, 1920], fill=_hex(("#FF4FA0", "#8A5CF0", "#3FC9E0", "#FFC93C")[i % 4])[:3])
    if k > .95: [d.rectangle([1080 * i / n, 0, 1080 * i / n + 91, 1920], fill=_hex(("#FF4FA0", "#8A5CF0", "#3FC9E0", "#FFC93C")[i % 4])[:3]) for i in range(n)]
    return o
def san_khau(c, m, t, sang=1.0):
    with m.lop(.5):
        nen_doc(c, "#160F38", "#3A1F6E", "#5B2A7E"); [chum(c, x, -40, g + 9 * math.sin(t * 1.3 + i), 26, 1900, mm, .34 * sang) for i, (x, g, mm) in enumerate(((60, -22, "#FF4FA0"), (480, 0, "#FFF0B0"), (900, 22, "#3FC9E0")))]; [c.drawCircle((i * 173) % 1080, 330 + (i * 97) % 700, 4 + i % 4, skia.Paint(Color4f=_c4("#FFFFFF", .3 + .5 * abs(math.sin(t * 3 + i))))) for i in range(34)]
    with m.lop(1): sv(c, c_(480, 1720, 1050, "#6E3A9E", 9, 330) + c_(480, 1690, 980, "#8A4FC0", 0, 290), bong=False)
def not_nhac(c, x, y, k=1.0, mau="#FFC93C", rot=0.0, doi=False): sv(c, c_(-26, 40, 30, mau, 7, 23) + p_("M0 34 V-66 Q30 -50 44 -14", s=MUC, v=22) + p_("M0 34 V-66 Q30 -50 44 -14", s=mau, v=10) + c_(-26, 40, 24, mau, 0, 17), x, y, k, rot, bong=False)
@lru_cache(None)
def _lu(): return lop_svg(p_("M150 60 C60 150 10 270 10 400 C10 620 130 760 210 800 H490 C570 760 690 620 690 400 C690 270 640 150 550 60 Z", "#A9592F") + p_("M60 260 C30 380 30 520 90 640", s="#D98A55", v=26) + p_("M24 330 Q350 420 676 330 M16 420 Q350 510 684 420", s="#7E3D1C", v=9) + p_("M210 560 q40 -46 80 0 t80 0 t80 0 t80 0", s="#E8B27A", v=11) + r_(110, 20, 480, 64, "#C4713F", 32), 700, 812)
@lru_cache(None)
def _nap_lu(): return lop_svg(p_("M20 110 Q60 30 260 24 Q460 30 500 110 Z", "#8A4A28") + r_(8, 100, 504, 38, "#A9592F", 18) + c_(260, 24, 26, "#C4713F"), 520, 146)
def lu(c, x, y, k, t, who="G", mat="gian", ha=0.0, lac_=1.0):        # lu đất, Nợ thò đầu lên; ha: tụt xuống
    g = 2.2 * math.sin(t * 13) * lac_; c.save(); c.translate(x, y); c.rotate(g); c.scale(k, k)
    sv(c, c_(0, -760, 214, "#2A140C", 7, 38), bong=False); c.save(); q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(-500, -1700, 500, -742)); c.clipPath(q); dau_to(c, who, 0, -975 + 330 * ha + 10 * math.sin(t * 9), 1.62, t, mat, 3 * math.sin(t * 7)); c.restore()
    dan(c, _lu(), 0, 0, 1, neo=(.5, 1)); dan(c, _nap_lu(), 10, -1165 + 330 * ha + 10 * math.sin(t * 9) - 16 * abs(math.sin(t * 13)) * lac_, .86, -7 + 4 * math.sin(t * 11)); c.restore()
def mic(c, x, y, k=1.0, rot=0.0): sv(c, r_(-20, 10, 40, 190, "#3A4060", 16) + c_(0, -30, 56, "#C9D0D8") + p_("M-46 -46 L46 -10 M-50 -14 L50 -44 M-20 -78 L14 20 M24 -76 L-24 18", s="#8A95A3", v=5) + r_(-34, 10, 68, 24, "#FFC93C", 8, 6), x, y, k, rot)
def tai_cu(c, x, y, k=1.0, rot=0.0): sv(c, r_(-16, 20, 32, 120, "#F2F2EE", 14) + c_(0, 0, 44, "#F2F2EE") + c_(-14, 0, 22, "#5A6478", 5), x, y, k, rot)
def M0(c, t):
    b = luc(1, 0, 0) - .08; n = luc(0, "nhốt", 0) - .1
    if t < b:
        m = May(c, kf(t, (0, 1.22), (.5, 1.02, em), (n, 1.03), (n + .16, 1.15), (6, 1.2, em)), 480, kf(t, (0, 900), (.5, 980), (9, 980)), 0, rung_(t, (0, .4, 14), (n, .35, 14))); san_khau(c, m, t)
        with m.lop(1):
            bong_san(c, 480, 1640, 300, 40); lu(c, 480, 1640, .86, t, mat="gian"); mic(c, 800, 900, 1.2, 14 + 6 * math.sin(t * 9))
            for i in range(6): u = (t * .8 + i / 6) % 1; s = -1 if i % 2 else 1; not_nhac(c, 480 + s * (240 + 230 * u), 800 + 100 * i % 300 + 620 * u * u, 1.0, "#8A93A8", 200 * u * s)
        dan_nhan(c, t, -.3, 480, 500, "THẢ TUI RA!!!", mau=DO, co=120, den=n); dan_nhan(c, t, n, 480, 500, "CA SĨ BỊ NHỐT TRONG LU", mau=DO, co=82); return
    u = t - b; m = May(c, kf(u, (0, 1.12), (.3, 1), (9, 1.06, em)), 480, 980)
    with m.lop(1):
        full(c, "#5A6478"); soc_nen(c, "#66718A", 110, t * 20, 200); nv(c, "T", 270, 1700, 1000, t, "gay_co", mat="nghi", nx=1.2); sv(c, p_(f"M392 980 C470 1200 520 1300 {640} 1230", s=MUC, v=20) + p_(f"M392 980 C470 1200 520 1300 {640} 1230", s="#F2F2EE", v=9), bong=False); tai_cu(c, 398, 946, .8, 20); lu(c, 720, 1500, .5, t, mat="gian")
        for i in range(4): q = (u * .9 + i / 4) % 1; chu(c, "Ù", 660 - 240 * q, 1000 - 60 * math.sin(q * 6) + 20 * i, 80 * (1 - .4 * q), "#C9D0D8", 1, 20 * math.sin(i + t * 3), 1 - q)
    dan_nhan(c, t, b + .1, 480, 500, "TAI NGHE CŨ: Ù Ù Ù", mau="#2B2F45", co=92)
def S1(c, t):
    d = luc(0, "Tai") - .12; m = May(c, kf(t, (0, 1.14), (.35, 1), (9, 1.05, em)), 480, 960, 0, rung_(t, (.28, .3, 18)))
    with m.lop(1): nen_doc(c, "#FF8CC4", "#FF4FA0"); tia_xoay(c, t, "#FFC2E0", 480, 930, 16, 14, .7); quang(c, 480, 930, 600, "#FFFFFF", .95); y = kf(t, (0, -1300), (.28, 34, rot_v), (.45, 0, em)); hang(c, "49a", 480, 930 + y, 880, 2.5 * math.sin(t * 2.2), k=1 + .025 * abs(math.sin(t * 7))); [c.drawCircle(480, 930, 420 + 260 * ((t * 1.4 + q) % 1), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=12, Color4f=_c4("#FFFFFF", .8 * (1 - (t * 1.4 + q) % 1)))) for q in (0, .5)]; tan_ra(c, t, .28, 480, 930, 18, 440, 780, "#FFFFFF", 22); giay_mau(c, t, .3, 480, 900, 40)
    dan_nhan(c, t, d, 480, 1390, "4 CỦ LOA", "Tai nghe dây Halfsun", mau="#0E5C7A", co=130); anh_shop(c, t, .5, 1516); lap_lanh(c, t, ((180, 640, 1.2), (850, 700, 1.1)))
def rot_v(x): return _01(x) ** 2
def loa(c, x, y, k, t, i=0, mat="cuoi", mau="#0E7C9C", nhun=1.0, tay=0):       # củ loa có chân tay, (x, y) là chân
    g = math.sin(t * 9 + i) * nhun; b = 1 + .05 * g; T_ = {0: "M-108 -170 Q-170 -140 -176 -80 M108 -170 Q170 -140 176 -80", 1: "M-108 -190 Q-190 -250 -150 -330 M108 -190 Q190 -250 150 -330"}[tay]
    sv(c, p_("M-44 -60 V0 h-34 M44 -60 V0 h34", s=MUC, v=20) + p_(T_, s=MUC, v=20) + c_(0, -170, 124 * b, mau, 9, 124 / b) + c_(0, -170, 92, "#C9D0D8", 6) + c_(0, -170, 72 + 7 * g, "#2B2F45", 6) + g_(mat_vat(mat, vien=MUC if mat != "cuoi" and mat != "met" else "#FFFFFF"), "translate(0 -186) scale(.92)"), x, y, k, 4 * g)
def tang(c, x, y, s, mau, k=1.0, rot=0.0): sv(c, r_(-150, -92, 300, 184, mau, 26) + p_("M-124 -62 H124", s="#FFFFFF", v=9), x, y, k, rot); chu(c, s, x, y + 6, 76, "#FFFFFF", k, rot)
def S2(c, t):
    d = luc(0, "đuối") - .15; a = luc(0, "trầm") - .15; b = luc(0, "cao") - .15; m = May(c, kf(t, (0, 1.1), (.3, 1), (d, 1.02), (d + .18, 1.12), (9, 1.16, em)), 480, 1040, 0, lac(t, d, .35, 14)); g = 7 * math.sin(t * 6) if t > b else 2 * math.sin(t * 5)
    with m.lop(1):
        full(c, "#FFE0B0"); soc_nen(c, "#FFD698", 100, 0, 140); bong_san(c, 480, 1450, 240, 30); c.save(); c.translate(480, 1450); c.rotate(g); c.scale(.8 + .05 * (t > d), .8 - .12 * em((t - d) / .2)); loa(c, 0, 0, 1.75, t, 0, "cuoi" if t < a else "soc" if t < d else "met", nhun=.3, tay=1)
        if t > a: tang(c, 0, -690 + kf(t, (a, -700), (a + .25, 0, rot_v)), "TRẦM", "#5B3FA8", 1.05, 0)
        if t > b: tang(c, 10, -880 + kf(t, (b, -700), (b + .25, 0, rot_v)), "CAO", "#E8642C", .95, 4)
        c.restore(); [sv(c, p_("M0 0 C-14 20 -18 32 0 36 C18 32 14 20 0 0 Z", "#8FD3F2", 5), 480 + s * (250 + 60 * ((t * 1.6 + q) % 1)), 1020 + 180 * ((t * 1.6 + q) % 1) ** 2, 1.2, bong=False) for s in (-1, 1) for q in (0, .5)] if t > b else None
    dan_nhan(c, t, .1, 480, 500, "1 CỦ LOA ÔM HẾT", mau="#5A4A3A", co=100, den=d); dan_nhan(c, t, d, 480, 500, "ĐUỐI QUÁ!", mau=DO, co=126); dan(c, dong_nho("Hình minh họa", 26), 480, 1505)
def S3(c, t):
    b = luc(0, "chia") - .12; m = May(c, kf(t, (0, 1.1), (.3, 1), (9, 1.05, em)), 480, 1000)
    with m.lop(1):
        nen_doc(c, "#D9F7FF", "#8FE3F2"); cham_nen(c, "#FFFFFF", 140, 24, t * 30, .6)
        for i, (x, mm, s, m2) in enumerate(((265, "#5B3FA8", "TRẦM", "#5B3FA8"), (695, "#E8642C", "CAO", "#E8642C"))):
            k = nay((t - .12 - .12 * i) / .3); loa(c, x, 1450, (1.42 if i == 0 else 1.12) * k, t, i * 2, "cuoi", mm if False else "#0E7C9C", 1.0, 1 if t > b else 0)
            if t > b: tang(c, x, (870 if i == 0 else 990) - 26 * abs(math.sin(t * 9 + i * 2)), s, mm, .92 * nay((t - b) / .3), 3 * math.sin(t * 9 + i))
            [not_nhac(c, x + (-120 + 240 * ((j * .37 + .2) % 1)), (740 if i == 0 else 860) - 130 * ((t * .9 + j * .33) % 1), .6, m2, 14 * math.sin(t * 4 + j)) for j in range(3)] if t > b + .3 else None
        chu(c, "+", 485, 1240, 150, MUC, nay((t - .4) / .3))
    dan_nhan(c, t, .1, 480, 500, "MỖI BÊN 2 CỦ LOA", mau="#0E5C7A", co=96, den=b); dan_nhan(c, t, b, 480, 500, "CHIA VIỆC CHO NHAU", mau=XANH, co=88); dan(c, dong_nho("Hình minh họa, theo shop ghi 4 củ loa", 26), 480, 1505)
def S4(c, t):
    h = luc(0, "Hở") - .12; k_ = luc(0, "lọt") - .1; m = May(c, kf(t, (0, 1.1), (.3, 1), (9, 1.06, em)), 480, 980); ho = t > h
    with m.lop(1):
        full(c, "#F9B99A"); sv(c, p_("M-600 -200 H620 V640 Q560 700 640 760 V800 H1700 V1180 H640 V1220 Q560 1290 620 1350 V2600 H-600 Z" if False else "M560 -300 H1700 V800 H700 Q560 790 560 640 Z M560 2400 H1700 V1200 H700 Q560 1210 560 1360 Z", "#E8937A") + p_("M700 800 H1700 V1200 H700 Z", "#A84A42", 0), bong=False); sv(c, p_("M1000 830 Q930 1000 1000 1170", s="#FFD9C2", v=30) + p_("M700 800 H1200 M700 1200 H1200", v=9), bong=False)
        r = 236 if not ho else 150; q = 1 if ho else ra(t / .35); X = 640 - 300 * (1 - q) + 12 * math.sin(t * 7); s = r / 200 if not ho else .74 + .0 * t
        sv(c, p_("M-60 -200 Q60 -196 120 -110 Q160 0 120 110 Q60 196 -60 200 Z", "#2B2F45") + p_("M10 -160 Q70 -140 96 -90", s="#6E7690", v=14) + r_(-130, -110, 90, 220, "#C9D0D8", 20), X, 1000, s if ho else 1.04); hang(c, "49a", X - 330, 1040, 480, 0) if False else None
        sv(c, r_(-330, -150, 300, 300, "#0E5C7A", 90) + c_(-180, 0, 96, "#C9D0D8") + c_(-180, 0, 56 + 6 * math.sin(t * 12), "#2B2F45") + p_("M-300 130 Q-420 260 -400 900", s=MUC, v=40) + p_("M-300 130 Q-420 260 -400 900", s="#2B3A4A", v=24), X - 60, 1000, 1)
        if not ho: [not_nhac(c, X + 170 + 260 * ((t * 1.1 + i / 3) % 1), 1000 + 40 * math.sin(t * 5 + i * 2), .75, ("#FFC93C", "#5B3FA8", "#FFC93C")[i]) for i in range(3)] if t > .6 else None; tich_x(c, 830, 700, 1.4 * nay((t - .8) / .3), True) if t > .8 else None
        else: [not_nhac(c, 660 - 560 * u, (790 if i % 2 else 1210) + (-1 if i % 2 else 1) * 190 * u, 1.05, "#5B3FA8", -120 * u) for i in range(6) for u in [(t * 1.2 + i / 6) % 1]]; tich_x(c, 830, 700, 1.4 * nay((t - h - .2) / .3), False)
    dan_nhan(c, t, .1, 480, 500, "NÚT PHẢI VỪA KHÍT", mau="#0E5C7A", co=94, den=h); dan_nhan(c, t, h, 480, 500, "HỞ: TIẾNG TRẦM LỌT RA", mau=DO, co=80); dan(c, dong_nho("Hình minh họa", 26), 480, 1490)
def S5(c, t):
    P = [0.05, luc(0, "sạc") - .25, luc(0, "dò") - .15]; m = May(c, kf(t, (0, 1.06), (.3, 1), (9, 1.04, em)), 480, 960)
    with m.lop(1):
        nen_doc(c, "#2B1F5E", "#6B3FA8"); cham_nen(c, "#7A52C0", 130, 14, t * 20, .5)
        for i, (t0, s, mm) in enumerate(zip(P, ("CÓ MIC GỌI ĐIỆN", "KHỎI SẠC PIN", "KHỎI DÒ BLUETOOTH"), ("#3FC9E0", "#FFC93C", "#FF6FB0"))):
            if t > t0:
                y = 700 + 280 * i; X = kf(t, (t0, 1500 * (-1) ** i), (t0 + .3, 0)); c.save(); c.translate(X, 0); sv(c, r_(76, y - 112, 808, 224, "#FFFFFF", 44) + r_(76, y - 112, 224, 224, mm, 44)); chu(c, s, 586, y, 62 if i < 2 else 52, MUC)
                if i == 0: mic(c, 188, y - 40, .92, 10 * math.sin(t * 7))
                elif i == 1: sv(c, r_(-62, -36, 114, 74, "#FFFFFF", 12, 9) + r_(54, -16, 14, 34, "#FFFFFF", 4, 7) + p_("M-82 58 L82 -58", s=DO, v=18), 188, y)
                else: sv(c, p_("M-32 -34 L34 32 L0 66 V-66 L34 -32 L-32 34", s="#FFFFFF", v=13) + p_("M-78 58 L78 -58", s=DO, v=18), 188, y)
                c.restore()
    dan_nhan(c, t, .1, 480, 500, "CẮM VÔ LÀ NGHE", mau="#0E5C7A", co=100)
def giac(c, x, y, k, loai, t=0.0):                                    # đầu cắm chĩa lên
    d = {"3.5": r_(-15, -150, 30, 110, "#E8C25A", 10) + p_("M-15 -110 H15 M-15 -80 H15", v=6), "L": r_(-34, -140, 68, 100, "#C9D0D8", 14) + "".join(r_(-24 + 14 * i, -124, 7, 48, "#E8A23C", 2, 0) for i in range(4)), "C": r_(-48, -128, 96, 88, "#C9D0D8", 32) + r_(-30, -112, 60, 22, "#8A95A3", 11, 5)}[loai]
    sv(c, d + r_(-52, -46, 104, 190, "#2B3A4A", 28) + r_(-22, 140, 44, 60, "#2B3A4A", 10) + p_("M0 200 V900", s=MUC, v=30) + p_("M0 200 V900", s="#3F5266", v=16) + g_(mat_vat("cuoi", vien="#FFFFFF"), "translate(0 34) scale(.72)"), x, y, k)
def S6(c, t):
    a, b, d = luc(0, "Coi") - .05, luc(0, "chọn") - .12, luc(0, "rồi") - .1; m = May(c, kf(t, (0, 1.05), (.3, 1), (d + .3, 1.0), (d + .5, 1.08), (9, 1.1)), 480, 960, 0, lac(t, d + .4, .25, 12)); L = (("3.5", "3.5 mm"), ("L", "LIGHTNING"), ("C", "TYPE-C"))
    with m.lop(1):
        nen_doc(c, "#D9F7FF", "#8FE3F2") if t < d else nen_doc(c, "#E4F9D9", "#A5E39A"); cham_nen(c, "#FFFFFF", 140, 24, 0, .5)
        if t < b:
            c.save(); c.translate(0, 0); sv(c, r_(60, 640, 840, 420, "#2B2F45", 80) + r_(96, 640, 768, 330, "#8FD3E8", 40, 5)); [sv(c, {0: c_(0, 0, 26, "#0B0C14", 6), 1: r_(-52, -16, 104, 32, "#0B0C14", 12, 6), 2: r_(-46, -18, 92, 36, "#0B0C14", 18, 6)}[i], 220 + 260 * i, 1016, 1 + .16 * math.sin(t * 8 + i), bong=False) for i in range(3)]; q = 480 + 260 * math.sin(t * 3.2); sv(c, p_("M70 74 L150 160", s=MUC, v=44) + p_("M70 74 L150 160", s="#E8642C", v=26) + c_(0, 0, 104, "none", 20), q, 1016, 1); [chu(c, s, 220 + 260 * i, 1220, 54, MUC) for i, (_, s) in enumerate(L)]; c.restore()
        elif t < d: [giac(c, 190 + 290 * i, 1010 + (1 - nay((t - b - .1 * i) / .3)) * 600, 1.15, l, t) or chu(c, s, 190 + 290 * i, 730, 50, MUC, nay((t - b - .1 * i) / .3)) for i, (l, s) in enumerate(L)]
        else: y = kf(t, (d, 260), (d + .4, 0, rot_v)); sv(c, r_(180, 620, 600, 360, "#2B2F45", 80) + r_(216, 656, 528, 254, "#8FD3E8", 40, 5) + g_(mat_vat("cuoi" if t > d + .4 else "thuong"), "translate(480 790) scale(2)")); giac(c, 480, 1120 + y, 1.2, "C", t); sv(c, r_(180, 900, 600, 84, "#2B2F45", 40, 0) + p_("M180 900 V940 Q180 980 240 980 H720 Q780 980 780 940 V900", v=7), bong=False); tan_ra(c, t, d + .4, 480, 990, 12, 120, 330, VANG, 16); [not_nhac(c, 480 + s * (330 + 60 * u), 900 - 330 * u, .9, "#FF4FA0", 20 * math.sin(t * 5)) for s in (-1, 1) for u in [(t * 1.1 + (s > 0) * .5) % 1]] if t > d + .5 else None
    buoc(c, t, [(a, "COI LỖ CẮM"), (b, "CHỌN ĐÚNG DÂY"), (d, "CẮM VÔ, NGHE")], "#0E5C7A", y=500, co=96)
def S7(c, t):
    b = luc(0, "mở") - .15; d = luc(0, "sáu") - .1; m = May(c, kf(t, (0, 1.08), (.3, 1), (9, 1.05, em)), 480, 980)
    with m.lop(1):
        if t < b:
            full(c, "#FFE0B0"); soc_nen(c, "#FFD698", 100, 0, 140); nv(c, "T", 480, 1560, 950, t, "xoe", mat="met"); P = f"M200 620 C760 700 220 860 700 940 S200 1120 720 1180 S260 1340 {700+20*math.sin(t*4):.0f} 1440 S900 1300 860 1100"; sv(c, p_(P, s=MUC, v=30) + p_(P, s="#3F5266", v=16)); hang(c, "49a", 210, 640, 250, -20 + 6 * math.sin(t * 3))
        else:
            nen_doc(c, "#D9F7E6", "#8FE0B4"); q = kf(t, (b, 1.0), (b + .3, 1.0), (d + .25, .6, em)); sv(c, r_(-330, -44, 660, 88, "#FFFFFF", 44) + r_(-316, -30, 632 * q, 60, DO if q > .75 else XANH, 30, 0) + p_(f"M{-330+660*.6:.0f} -80 V80", s=MUC, v=9, them='stroke-dasharray="16 12"') + c_(-330 + 660 * q, 0, 66, "#FFFFFF"), 480, 1310); chu(c, f"{int(round(q*100))}%", 480, 1180, 130, DO if q > .75 else "#1F7A4A"); ok = q < .7
            sv(c, p_("M-60 230 C-190 180 -210 -40 -150 -150 C-90 -270 110 -270 150 -120 C180 0 90 40 70 120 C50 200 20 250 -60 230 Z", "#FFD9BE") + p_("M-104 60 C-140 -60 -90 -180 10 -180 C100 -170 110 -70 40 -30 C0 -6 10 40 30 60", s="#E3A98C", v=14) + g_(mat_vat("cuoi" if ok else "soc"), "translate(-10 -40) scale(1.3)"), 480, 880 + (0 if ok else 8 * math.sin(t * 50)), 1.02)
    dan_nhan(c, t, .1, 480, 500, "CÓ DÂY THÌ VƯỚNG", mau="#5A4A3A", co=98, den=b); dan_nhan(c, t, b, 480, 500, "MỞ CỠ 60% THÔI", mau="#1F7A4A", co=100); dan(c, dong_nho("Mức 60% theo khuyến nghị của WHO", 26), 480, 1480) if t > b else None
def S8(c, t):
    e = SC_LEN[SC]; g = luc(0, "Giờ") - .1; k = luc(1, 0) - .05; z = e - .7
    if t >= e - .1: M0(c, 0.0); return
    if t < g:
        m = May(c, kf(t, (0, 1.08), (.3, 1), (9, 1.03, em)), 480, 960)
        with m.lop(1): nen_doc(c, "#FF8CC4", "#FF4FA0"); tia_xoay(c, t, "#FFC2E0", 480, 930, 16, 14, .7); quang(c, 480, 930, 600, "#FFFFFF", .9); hang(c, "49a", 480, 960, 740, 2.5 * math.sin(t * 2.2))
        dan_nhan(c, t, .1, 480, 500, "Ở GIỎ HÀNG", mau="#0E5C7A", co=104); gio_goc(c, t); return
    m = May(c, kf(t, (g, 1.1), (g + .3, 1), (k, 1.0), (k + .2, 1.06), (9, 1.1, em)), 480, 980, 0, lac(t, z + .25, .35, 14)); san_khau(c, m, t)
    with m.lop(1):
        if t < z:
            nv(c, "G", 480 if t < k else 330, 1560, 940 if t < k else 800, t, "gay_co", mat="cuoi" if t < k + 1.0 else "gian", nx=0 if t < k else 1); mic(c, 400 if t < k else 262, 1010 if t < k else 1100, .8, -16)
            if t < k: [not_nhac(c, 480 + 380 * math.cos(i * 1.05 + t), 880 + 260 * math.sin(i * 1.05 + t), 1.05, ("#FF4FA0", "#FFC93C", "#3FC9E0")[i % 3], 14 * math.sin(t * 5 + i)) for i in range(6)]
            else: nv(c, "T", 720, 1600, 800, t, "tay_hong", mat="nghi", nx=-1)
        else: y = kf(t, (z, -1000), (z + .25, 0, rot_v)); lu(c, 480, 1640 + y, .86, 0 if t > z + .3 else t, mat="gian", lac_=1)
    dan_nhan(c, t, g, 480, 500, "HÁT LIVE!", mau="#FF4FA0", co=124, den=k); dan_nhan(c, t, k, 480, 500, "SAO VẪN DỞ VẬY?", mau="#2B2F45", co=100, den=z); dan_nhan(c, t, z, 480, 500, "VÔ LU LẠI!", mau=DO, co=120)
het([M0, S1, S2, S3, S4, S5, S6, S7, S8])
