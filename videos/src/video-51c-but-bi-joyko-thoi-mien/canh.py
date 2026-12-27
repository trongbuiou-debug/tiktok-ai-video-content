"""Bút bi Joyko thân xoắn: "Thôi miên trả bút". Vòng xoắn khổng lồ quay ngay khung 0, op-art đen trắng nổ ra cầu vồng khi lộ hàng."""
import os
NGHI = {(0, 1): .05, (0, 'cuoi'): .25, (1, 'cuoi'): .55, (2, 'cuoi'): .35, (3, 'cuoi'): .4, (4, 'cuoi'): .4, (5, 'cuoi'): .35, (6, 'cuoi'): .35, (7, 1): .15, (7, 2): .1, (7, 'cuoi'): .75}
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
TEM = ("BÚT BI JOYKO, HỘP 20 CÂY", "51h", "#C2185B")
MAU5 = ("#FF8A2A", "#35B54A", "#FFD02E", "#2F7DE0", "#F04FB4"); BUT5 = ("51o", "51g", "51y", "51d", "51p")
CHUYEN.update({1: ("pha", lambda A, B, p: xoan_xe(A, B, p), .15, .45), 2: ("chui", 480, 900), 3: ("pha", lambda A, B, p: xoay_vong(A, B, p), .15, .35), 4: ("pha", lambda A, B, p: dai_cheo(A, B, p, MAU5[:3]), .1, .4), 5: ("quet", 1), 6: ("doc", 1), 7: ("pha", lambda A, B, p: xoan_xe(A, B, p), .15, .45)})
def xoan_xe(A, B, p):                                                 # cánh quạt xoắn mở dần từ tâm
    q = min(1, p * 1.12); s = 4; W, H = 1080 // s, 1920 // s; m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); R = 300; n = 8
    if q >= 1: return B
    for i in range(n):
        a0 = i * 2 * math.pi / n; w = 2 * math.pi / n * q; L_ = [(R * j / 12 * math.cos(a0 + 2.6 * j / 12 + 2 * q), R * j / 12 * math.sin(a0 + 2.6 * j / 12 + 2 * q)) for j in range(13)]; K = [(R * j / 12 * math.cos(a0 + w + 2.6 * j / 12 + 2 * q), R * j / 12 * math.sin(a0 + w + 2.6 * j / 12 + 2 * q)) for j in range(12, -1, -1)]; d.polygon([(x + W * .444, y + H / 2) for x, y in L_ + K], fill=255)
    return Image.composite(B, A, m.resize(A.size, Image.BILINEAR))
@lru_cache(None)
def _xoan(a, b, n=4, xoay_=1.0):                                      # tấm xoắn n cánh, a nền, b cánh
    S = ""
    for i in range(n):
        a0 = i * 2 * math.pi / n; w = math.pi / n; f = lambda j, da: (700 + 700 * j / 160 * math.cos(a0 + da + 7.5 * (j / 160) ** .8), 700 + 700 * j / 160 * math.sin(a0 + da + 7.5 * (j / 160) ** .8)); S += p_("M" + " L".join("%.1f %.1f" % f(j, 0) for j in range(161)) + " L" + " L".join("%.1f %.1f" % f(j, w) for j in range(160, -1, -1)) + " Z", b, 0)
    return lop_svg(c_(700, 700, 698, a, 0) + S, 1400, 1400)
def xoan(c, x, y, k, rot, a="#FFFFFF", b="#14141C", n=4, mo=1.0): dan(c, _xoan(a, b, n), x, y, k, rot, mo=mo)
def nen_xoan(c, t, a="#FFFFFF", b="#14141C", v=150, cy=960): full(c, a); xoan(c, 480, cy, 1.75 + .05 * math.sin(t * 5), t * v, a, b)
def lac_lu(c, t, x=480, y=560, L_=560, k=1.0):                        # con lắc xoắn
    a = 26 * math.sin(t * 3.4); X, Y = x + L_ * math.sin(math.radians(a)), y + L_ * math.cos(math.radians(a)); sv(c, p_(f"M{x} {y-600} L{x} {y} L{X:.1f} {Y:.1f}", s=MUC, v=14) + p_(f"M{x} {y-600} L{x} {y} L{X:.1f} {Y:.1f}", s="#FFC93C", v=6), bong=False); sv(c, c_(0, 0, 122 * k, "#FFC93C"), X, Y); xoan(c, X, Y, .148 * k, -t * 400, "#FFFFFF", "#F04FB4", 3)
def mat_me(c, x, y, R, dx, t): [(sv(c, c_(0, 0, 66, "#FFFFFF", 9), x + s * dx, y, R / 66, bong=False), xoan(c, x + s * dx, y, R / 750, t * 420 * s, "#FFFFFF", "#7A3FE0", 3)) for s in (-1, 1)]
def M0(c, t):
    b = luc(1, 0, 0) - .06; n = luc(0, "trả", 0) - .1
    if t < b:
        m = May(c, kf(t, (0, 1.0), (b, 1.1)), 480, 1000)
        with m.lop(1): nen_xoan(c, t); nv(c, "G", 480, 1900, 1240, t, "xoe", mat="nghi"); lac_lu(c, t + .2, 480, 600, 830, 1.15)
        dan_nhan(c, t, -.3, 480, 500, "NHÌN VÔ ĐÂY...", mau="#7A3FE0", co=116, den=n); dan_nhan(c, t, n, 480, 500, "TRẢ BÚT CHO NGƯỜI TA!", mau=DO, co=88); return
    u = t - b; m = May(c, kf(u, (0, 1.15), (.25, 1), (9, 1.05, em)), 480, 1000)
    with m.lop(1): nen_xoan(c, t, "#FFF0FA", "#C9A6F5", -150); dau_to(c, "T", 480, 1130, 2.6, t, "nghi", 5 * math.sin(t * 5)); mat_me(c, 470, 1150, 136, 196, t)
    dan_nhan(c, t, b + .05, 480, 500, "DẠ. TUI TRẢ LIỀN.", mau="#7A3FE0", co=104)
def S1(c, t):
    d = luc(0, "Hộp") - .12; m = May(c, kf(t, (0, 1.14), (.35, 1), (9, 1.05, em)), 480, 960, 0, rung_(t, (.28, .3, 18)))
    with m.lop(1): full(c, "#FFFFFF"); c.save(); c.translate(480, 940); c.rotate(t * 26); [sv(c, p_("M0 0 L-215 -1500 L215 -1500 Z", MAU5[i % 5], 0), 0, 0, 1, i * 36, bong=False) for i in range(10)]; c.restore(); quang(c, 480, 940, 560, "#FFFFFF", .95); y = kf(t, (0, -1400), (.28, 34, rot_v), (.45, 0, em)); hang(c, "51b", 640, 960 + y, 430, 4 + 2 * math.sin(t * 2)); hang(c, "51h", 270, 950 + y, 228, -7 + 2 * math.sin(t * 2.4)); tan_ra(c, t, .28, 480, 950, 18, 440, 780, "#FFFFFF", 22); giay_mau(c, t, .3, 480, 900, 40)
    dan_nhan(c, t, d, 480, 1395, "HỘP 20 CÂY", "Bút bi Joyko 025", mau="#C2185B", co=126); anh_shop(c, t, .5, 1520); lap_lanh(c, t, ((130, 640, 1.2), (850, 700, 1.1)))
def rot_v(x): return _01(x) ** 2
def S2(c, t):
    a = luc(0, "đủ") - .12; b = luc(0, "ngó") - .12; i = int(max(0, t) * 5) % 5; m = May(c, kf(t, (0, 1.1), (.3, 1), (9, 1.04, em)), 480, 1000)
    with m.lop(1):
        if t < a: nen_doc(c, "#FFD9F0", "#F9A6DA"); xoan(c, 480, 1000, 1.3, t * 60, "#FFE6F6", "#FFC2E8", 5); c.save(); pa = skia.Path(); pa.addCircle(480, 1010, 390); c.save(); c.clipPath(pa, True); full(c, "#FFFFFF"); hang(c, "51p", 480, 1010 + kf(t, (0, 900), (a, -500)), 640, 8); c.restore(); c.restore(); sv(c, c_(0, 0, 392, "none", 24) + c_(0, 0, 392, "none", 0) + p_("M282 282 L430 430", s=MUC, v=70) + p_("M290 290 L424 424", s="#7A3FE0", v=46), 480, 1010)
        elif t < b: full(c, MAU5[i]); xoan(c, 480, 1000, 1.7, t * 90, MAU5[i], "#FFFFFF", 5, .35); [hang(c, n, 150 + 165 * j, 1010 + 60 * math.sin(t * 8 + j) + (1 - nay((t - a - .06 * j) / .25)) * 900, 124, 5 * math.sin(t * 6 + j)) for j, n in enumerate(BUT5)]
        else: nen_doc(c, "#D9F7FF", "#8FD3F2"); bong_san(c, 480, 1640, 230, 30); nv(c, "G", 400, 1640, 960, t, "chi_phai", mat="soc"); hang(c, "51g", 790, 1000, 122, 8 + 8 * math.sin(t * 9)); chu(c, "!", 610, 760, 200, DO, nay((t - b - .1) / .25), 10)
    dan_nhan(c, t, .1, 480, 500, "XOẮN TRÊN THÂN BÚT", mau="#C2185B", co=92, den=a); dan_nhan(c, t, a, 480, 500, "ĐỦ MÀU", mau="#2B2F45", co=130, den=b); dan_nhan(c, t, b, 480, 500, "BÚT TUI KÌA!", mau=XANH, co=120)
def S3(c, t):
    e = luc(0, "Cho") - .1; z = luc(0, "biến") - .12; m = May(c, kf(t, (0, 1.1), (.3, 1), (z, 1), (z + .15, 1.1), (9, 1.14, em)), 480, 1040, 0, lac(t, z, .25, 12)); T0 = [.35 + (e - .1 - .35) * j / 4 for j in range(4)] + [z - .32]
    with m.lop(1):
        full(c, "#BFC6D6"); soc_nen(c, "#B1B9CC", 100, 0, 140); bong_san(c, 480, 1720, 200, 26); nv(c, "T", 480, 1740, 690, t, "xoe" if t > z else "tay_hong", mat="soc" if t > z else "buon")
        for j, n in enumerate(BUT5):
            x = 150 + 165 * j; q = _01((t - T0[j]) / .22); r = _01((t - T0[j] - .28) / .3); s = -1 if j < 2 or j == 4 and False else 1
            if r < 1:
                X = x + s * 1100 * r * r; hang(c, n, X, 835, 58, 6 * math.sin(t * 4 + j)); q > 0 and tay_minh(c, X + s * (700 * (1 - em(q)) + 26), 890, .5, -78 if s > 0 else 78, "nam", "GT"[j % 2])
            else: sv(c, p_("M-26 -150 H26 V130 L0 180 L-26 130 Z", "none", 7, "#6E7890", 'stroke-dasharray="18 14"'), x, 845, 1, bong=False)
        tan_ra(c, t, z + .1, 810, 800, 10, 90, 240, "#FFFFFF", 14)
    dan_nhan(c, t, .1, 480, 500, "BÚT MÌNH, NGƯỜI XÀI", mau="#5A4A3A", co=88, den=e); dan_nhan(c, t, e, 480, 500, "CHO MƯỢN NÈ...", mau="#2B2F45", co=106, den=z); dan_nhan(c, t, z, 480, 500, "BIẾN MẤT!", mau=DO, co=130)
def S4(c, t):
    l = luc(0, "lăn") - .1; m = May(c, kf(t, (0, 1.3), (.35, 1.02, em), (9, 1.08, em)), 480, 1000); X = 480 + (0 if t < l else -250 + 500 * _01((t - l) / 1.7)) * ra(1 if t < l else 1); X = kf(t, (l - .2, 480), (l, 230, em), (l + 1.9, 720)); g = (X - 480) * .42
    with m.lop(1):
        nen_doc(c, "#FFFDF4", "#FFF2D0"); sv(c, r_(-300, 1330, 1700, 700, "#FFFFFF", 0) + p_("M-300 1330 H1400", s="#C9D0D8", v=9), bong=False); t > l and sv(c, p_(f"M230 1326 H{X:.0f}", s="#2F7DE0", v=36), bong=False)
        sv(c, p_("M-190 -900 V-300 L-96 -30 H96 L190 -300 V-900 Z", "#E8C25A") + p_("M-110 -900 V-290 L-60 -60 H60 L110 -290 V-900 Z", "#2F7DE0") + "".join(c_(-60 + 40 * j, -330 - 90 * ((t * .9 + j * .27) % 1) * -1 - 200, 16, "#7FB4F5", 0) for j in range(4)) + p_("M-150 -860 V-320", s="#FFF0B0", v=16), X, 1230); c.save(); c.translate(X, 1230); c.rotate(g); sv(c, c_(0, 0, 98, "#C9D3DC") + p_("M0 0 m-98 0 a98 98 0 0 1 98 -98", "none", 16, "#2F7DE0") + c_(-34, -46, 16, "#FFFFFF", 0), 0, 0, bong=False); c.restore(); sv(c, g_(mat_vat("cuoi" if t > l else "vui"), "scale(1.05)"), X, 1236, bong=False)
        t > l and [chu(c, s, 760, 900 + 100 * j, 60, "#2F7DE0", nay((t - l - .2 * j) / .25), 8) for j, s in enumerate(("lăn", "lăn", "lăn"))]
    dan_nhan(c, t, .1, 480, 500, "VIÊN BI NHỎ XÍU", mau="#1F56A8", co=106, den=l); dan_nhan(c, t, l, 480, 500, "LĂN TỚI, MỰC RA TỚI", mau="#1F56A8", co=88); dan(c, dong_nho("Hình minh họa đầu bút phóng to", 26), 480, 1505)
def S5(c, t):
    a, b, d = luc(0, "Quẹt") - .1, luc(0, "đậy") - .12, luc(0, "cắm") - .12; m = May(c, kf(t, (0, 1.05), (.3, 1), (9, 1.03)), 480, 960)
    with m.lop(1):
        nen_doc(c, *(("#FFF2C9", "#FFD98A") if t < b else ("#D9F7FF", "#8FD3F2") if t < d else ("#E4F9D9", "#A5E39A"))); cham_nen(c, "#FFFFFF", 140, 24, t * 20, .5)
        if t < b:
            q = _01((t - a) / 1.15); n = int(q * 130) + 1; f = lambda i: (250 + 3.4 * i + 90 * math.cos(i * .3), 1120 + 120 * math.sin(i * .3)); sv(c, r_(110, 640, 740, 720, "#FFFFFF", 16) + "".join(p_(f"M110 {740+100*i} H850", s="#DDE6F0", v=4) for i in range(6)), bong=True); t > a and sv(c, p_("M" + " L".join("%.1f %.1f" % f(i) for i in range(n + 1)), s="#2F7DE0", v=9), bong=False); X, Y = f(n if t > a else 0); L_ = anh_that("51b"); hang(c, "51b", X + 100, Y - 310, 180, 160 + 5 * math.sin(t * 20), neo=(.5, .5)) if False else but_ve(c, X, Y, .95, 24)
        elif t < d: q = em((t - b - .1) / .35); but_ve(c, 480, 1330, 1.35, 0, "#35B54A", 1 - q); t > b + .5 and (chu(c, "CỤP!", 740, 1180, 100, DO, nay((t - b - .5) / .2), 10), tan_ra(c, t, b + .5, 480, 1260, 10, 120, 260, VANG, 14))
        else:
            sv(c, p_("M-250 0 H250 L210 420 Q206 450 170 450 H-170 Q-206 450 -210 420 Z", "#7A3FE0") + g_(mat_vat("cuoi", vien="#FFFFFF"), "translate(0 220) scale(1.9)") if False else "", bong=False)
            for j in (0, 2, 4, 1, 3): y = kf(t, (d + .1 * j, -900), (d + .1 * j + .22, 0, rot_v)); hang(c, BUT5[j], 250 + 115 * j, 940 + y, 104, 180 + (j - 2) * 5)
            sv(c, p_("M-290 0 H290 L250 380 Q246 410 210 410 H-210 Q-246 410 -250 380 Z", "#7A3FE0") + g_(mat_vat("cuoi", vien="#FFFFFF"), "translate(0 190) scale(1.9)"), 480, 1040); sv(c, p_("M0 -90 V60 M-44 20 L0 70 L44 20", s=DO, v=24), 850, 900 + 30 * math.sin(t * 9), 1)
    buoc(c, t, [(a, "QUẸT VÀI VÒNG"), (b, "ĐẬY NẮP"), (d, "CẮM CHÚC ĐẦU")], "#C2185B", y=500, co=96)
def but_ve(c, x, y, k, rot=0.0, mau="#2F7DE0", nap=None):             # bút vẽ, mũi tại (x, y); nap: khoảng cách nắp 0..1
    sv(c, p_("M-10 -26 L0 0 L10 -26 Z", "#E8C25A", 6) + p_("M-34 -96 L-12 -24 H12 L34 -96 Z", "#E3EAF0") + r_(-36, -640, 72, 546, "#FFFFFF", 14) + "".join(p_(f"M-30 {-120-76*i} L30 {-168-76*i}", s=mau, v=20) for i in range(6)) + (p_(f"M-46 {-190+260*nap:.0f} H46 V{20+260*nap:.0f} Q46 {50+260*nap:.0f} 0 {50+260*nap:.0f} Q-46 {50+260*nap:.0f} -46 {20+260*nap:.0f} Z M46 {-170+260*nap:.0f} H70 V{-10+260*nap:.0f}", mau) if nap is not None else ""), x, y, k, rot)
def S6(c, t):
    b = luc(0, "Và") - .1; h = luc(0, "hỏi") - .15; m = May(c, kf(t, (0, 1.1), (.3, 1), (9, 1.05, em)), 480, 1000)
    with m.lop(1):
        if t < b:
            nen_doc(c, "#2B2F6E", "#5B4FA8"); cham_nen(c, "#6E62C0", 130, 14, t * 20, .5)
            for i, (s, mm, y) in enumerate((("GEL", "#35B54A", 830), ("BI", "#FF8A2A", 1160))):
                q = _01((t - .25) / 1.5); n = 60; D_ = "M" + " L".join(f"{120+640*j/n*max(q,.02):.1f} {y+120+(0 if i==0 else 9*math.sin(j*2.4)):.1f}" for j in range(n + 1)); sv(c, r_(70, y - 150, 820, 300, "#FFFFFF", 40) + p_(D_, s=mm, v=22 if i == 0 else 15), bong=True); but_ve(c, 120 + 640 * q, y + 118, .3, 24 + (0 if i == 0 else 3 * math.sin(t * 40)), mm); chu(c, s + (": êm ru" if i == 0 else ": hơi sột soạt"), 480, y - 86, 74, mm)
        else:
            nen_doc(c, "#FFF2C9", "#FFD98A"); hang(c, "51o", 230, 960, 108, 6 + 3 * math.sin(t * 3)); sv(c, p_("M0 -300 V-60 M-46 -108 L0 -54 L46 -108", s=MUC, v=20) if False else p_("M-60 0 H60 M20 -44 L66 0 L20 44", s=MUC, v=22), 470, 1000); sv(c, p_("M0 -130 C-50 -56 -104 -10 -104 52 C-104 114 -56 150 0 150 C56 150 104 114 104 52 C104 -10 50 -56 0 -130 Z", ("#2F7DE0", "#23262E", DO)[int(t * 5) % 3]), 710, 990, 1.35 + .05 * math.sin(t * 9)); chu(c, "?", 710, 1040, 190, "#FFFFFF"); t > h and [chu(c, s, 220 + 260 * i, 1390, 62, mm, nay((t - h - .08 * i) / .25)) for i, (s, mm) in enumerate((("xanh?", "#2F7DE0"), ("đen?", MUC), ("đỏ?", DO)))]
    dan_nhan(c, t, .1, 480, 500, "HÔNG ÊM BẰNG GEL", mau=DO, co=100, den=b); dan_nhan(c, t, b, 480, 500, "HỎI MÀU MỰC NHA", mau="#C2185B", co=102)
def S7(c, t):
    e = SC_LEN[SC]; g = luc(1, 0) - .08; k = luc(2, 0) - .06; bam = luc(2, "Bấm") - .05
    if t >= e - .1: M0(c, 0.0); return
    if t < g:
        m = May(c, kf(t, (0, 1.08), (.3, 1), (9, 1.03, em)), 480, 960)
        with m.lop(1): full(c, "#FFFFFF"); c.save(); c.translate(480, 940); c.rotate(t * 26); [sv(c, p_("M0 0 L-215 -1500 L215 -1500 Z", MAU5[i % 5], 0), 0, 0, 1, i * 36, bong=False) for i in range(10)]; c.restore(); quang(c, 480, 940, 560, "#FFFFFF", .95); hang(c, "51b", 640, 940, 370, 4 + 2 * math.sin(t * 2)); hang(c, "51h", 290, 940, 196, -7 + 2 * math.sin(t * 2.4))
        dan_nhan(c, t, .1, 480, 500, "Ở GIỎ HÀNG", mau="#C2185B", co=104); gio_goc(c, t); return
    if t < k:
        m = May(c, kf(t, (g, 1.0), (k, 1.1)), 480, 1000)
        with m.lop(1): nen_xoan(c, t, "#FFFFFF", "#F04FB4"); nv(c, "G", 480, 1900, 1240, t, "xoe", mat="nghi"); lac_lu(c, t, 480, 600, 830, 1.15)
        dan_nhan(c, t, g, 480, 500, "BẤM VÔ GIỎ HÀNG...", mau="#7A3FE0", co=96); return
    m = May(c, kf(t, (k, 1.15), (k + .25, 1), (9, 1.05, em)), 480, 1000)
    with m.lop(1): nen_xoan(c, t, "#FFF0FA", "#C9A6F5", -150); dau_to(c, "T", 480, 1000, 2.1, t, "nghi", 5 * math.sin(t * 5)); mat_me(c, 472, 1016, 110, 158, t)
    gio_goc(c, t); tay_minh(c, 520, 1430 + 60 * abs(math.cos((t - bam) * 9)), .6, -30, "chi", "T"); dan_nhan(c, t, k, 480, 500, "DẠ. BẤM LIỀN.", mau="#7A3FE0", co=112)
het([M0, S1, S2, S3, S4, S5, S6, S7])
