"""Bút gel Deli: "Bài văn in lên mặt". Ngủ gục trên vở, mực ướt in ngược nguyên bài văn lên má. Thế giới giấy kẻ hàng, bảng xanh, mực xanh."""
import os
NGHI = {(0, 'cuoi'): .25, (1, 'cuoi'): .55, (2, 'cuoi'): .35, (3, 'cuoi'): .3, (4, 'cuoi'): .35, (5, 'cuoi'): .3, (6, 'cuoi'): .3, (7, 'cuoi'): .35, (8, 1): .1, (8, 'cuoi'): .45}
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
TEM = ("BÚT GEL DELI", "44", "#C8202F")
CHUYEN.update({1: ("pha", lambda A, B, p: lat_trang(A, B, p), .1, .35), 2: ("chui", 300, 1150), 3: ("pha", lambda A, B, p: muc_quet(A, B, p), .2, .35), 4: ("chui", 480, 1100), 5: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#2F5FD0"), .2, .4), 6: ("quet", -1), 7: ("pha", lambda A, B, p: xe_doi(A, B, p), .05, .4), 8: ("pha", lambda A, B, p: lat_trang(A, B, p), .1, .35)})
MU, MN, BX = "#1F4FB8", "#9FE0CF", "#2F6B58"
def muc_quet(A, B, p):                                                # vệt mực tay quẹt ngang màn hình
    im = A.copy(); m = Image.new("L", (270, 480), 0); d = ImageDraw.Draw(m); m2 = Image.new("L", (270, 480), 0); d2 = ImageDraw.Draw(m2); e = em(p)
    for i in range(12): x = -200 + 760 * _01(e * 1.25 - .02 * (i * 5 % 7)); y = i * 42 - 6; d.rounded_rectangle([-60, y, max(-59, x), y + 46], 20, fill=255); x2 = -260 + 760 * _01(e * 1.25 - .28 - .02 * (i * 3 % 5)); d2.rounded_rectangle([-60, y, max(-59, x2), y + 46], 20, fill=255)
    im.paste(Image.new("RGB", im.size, _hex(MU)[:3]), (0, 0), m.resize(im.size, Image.BILINEAR)); im.paste(B, (0, 0), m2.resize(im.size, Image.BILINEAR)); return im if p < .97 else B
VAN = ("Mẹ em rất hiền.", "Sáng mẹ đi chợ,", "tối mẹ la em", "vì em ngủ gục.")
def but(c, x, y, k=1.0, rot=0.0, cao=620, nhun=0.0): L = anh_that("44"); r = cao / L.h; dan(c, L, x, y, r * k, rot, neo=(.055, .992))      # đầu bút ở (x, y)
def mat_van(c, x, y, k, t, mat="soc", diem=1.0, **kw):               # mặt Đời in chữ ngược
    dau_to(c, "T", x, y, k, t, mat, **kw); K_ = k / 3.0
    for i, (s, dx, dy, co, r) in enumerate(((VAN[0], 8, -122, 84, -4), ("Sáng mẹ", -196, 92, 66, 8), ("đi chợ,", -170, 152, 66, 8), (VAN[3], 14, 214, 62, 3))): viet(c, s, x + dx * K_, y + dy * K_, co * K_, MU, 1, r + kw.get("rot", 0), True, .82, giua=True)
    if diem > 0: sv(c, f'<ellipse cx="0" cy="0" rx="62" ry="54" fill="none" stroke="{DO}" stroke-width="10"/>', x + 196 * K_, y + 118 * K_, K_ * diem * 1.15, -10, bong=False); viet(c, "9đ", x + 196 * K_, y + 118 * K_, 84 * K_, DO, 1, -10, False, giua=True) if diem > .9 else None
def M0(c, t):
    n = luc(0, "nguyên", 0) - .1; m = May(c, kf(t, (0, 1.22), (.5, 1.08, em), (n, 1.08), (n + .18, 1.24), (6, 1.3, em)), 480, kf(t, (0, 1000), (n, 1000), (n + .18, 1040)), 0, rung_(t, (.0, .4, 12), (n, .35, 14)))
    with m.lop(.9): giay_ke(c, -300, 0, 1700, 2300); [viet(c, s, 180, 560 + 184 * i, 120, MU, 1, 0, False, .35) for i, s in enumerate(VAN * 2)]
    with m.lop(1):
        sv(c, p_("M130 1440 Q480 1230 830 1440 L900 2400 H60 Z", "#3FA9A5")); mat_van(c, 480, 1010, 3.05, t, "soc", rot=2.5 * math.sin(t * 7) * tat(t, 0, 1.2), nx=.6 * math.sin(t * 5))
    if t < 60: dan_nhan(c, t, -.3, 480, 500, "TRỜI ƠI!", mau=DO, co=120, den=n); dan_nhan(c, t, n, 480, 500, "IN NGUYÊN BÀI VĂN!", mau=DO, co=92)
def S1(c, t):
    d = luc(0, "Deli") - .12; m = May(c, kf(t, (0, 1.12), (.35, 1), (9, 1.05, em)), 480, 960, 0, rung_(t, (.25, .3, 16)))
    with m.lop(1):
        nen_doc(c, "#E9FBF5", MN); tia_xoay(c, t, "#FFFFFF", 480, 940, 16, 12, .6); quang(c, 480, 940, 560, "#FFFFFF", .9); y = kf(t, (0, 900), (.26, -30), (.45, 0, em)); hang(c, "44h", 650, 930 + y, 420, 5 + math.sin(t * 2)); but(c, 150, 1290 + y * .6, nay((t + .1) / .4), 2 * math.sin(t * 2.4), 860); tan_ra(c, t, .22, 480, 940, 16, 420, 760, "#FFFFFF", 22); giay_mau(c, t, .25, 480, 900, 40)
    dan_nhan(c, t, d, 480, 1390, "BÚT GEL DELI", "Khô nhanh, ngòi 0.5", mau="#C8202F", co=108); anh_shop(c, t, .5, 1510); lap_lanh(c, t, ((170, 640, 1.1), (860, 620, 1), (420, 700, .8)))
def S2(c, t):
    v0, v1 = luc(0, "Viết") - .3, luc(0, "đếm") - .15; q = luc(0, "quẹt") - .1; k_ = luc(0, "Hông") - .1; h = _01((t - v0) / max(.3, v1 - v0)); m = May(c, kf(t, (0, 1.05), (q, 1.05), (q + .25, 1.12), (9, 1.16, em)), 480, 960)
    with m.lop(1):
        giay_ke(c, -300, 0, 1700, 2300, b=150); w = viet(c, "Chép phạt lần 1", 80, 985, 134, MU, h); x = 80 + w
        if t < v0: hang(c, "44h", 480, 960, 470, -3 + 2 * math.sin(t * 2)); sv(c, f'<ellipse cx="0" cy="0" rx="150" ry="96" fill="none" stroke="{DO}" stroke-width="16"/>', 610, 1090, nay((t - .3) / .3), -6, bong=False) if t > .3 else None
        elif t < v1 + .25: b = 14 * math.sin(t * 34) * (h < 1); but(c, x + 8, 1010 + b, 1, 4 * math.sin(t * 9), 620); tay_minh(c, x + 120, 830 + b, 1.35, 148, "nam", "T") if False else None
        else: but(c, 640, 1500 + 260 * em((t - v1 - .25) / .3), 1, 30, 620)
        if t > q: X = 1100 - 980 * em((t - q) / .45); X = X if t < q + .5 else 120 + 900 * em((t - q - .5) / .5); tay_minh(c, X + 60, 1010, 1.7, -14, "chi", "T"); [c.drawLine(X + 110, 940 + 60 * i, X + 300, 940 + 60 * i, skia.Paint(AntiAlias=True, StrokeWidth=9, Color4f=_c4("#22264B", .3))) for i in range(3)] if t < q + .45 else None
    if v1 <= t < q: dan(c, chu_to("1", DO, 420, 24), 480, 760, nay((t - v1) / .3, 2.4) * 1.0)
    dan_nhan(c, t, .15, 480, 500, "HỘP GHI KHÔ 1 GIÂY", mau="#C8202F", co=92, den=v1); dan_nhan(c, t, k_, 480, 500, "HÔNG LEM!", mau=XANH, co=124); tich_x(c, 800, 780, 1.5 * nay((t - k_) / .3), True) if t > k_ else None
def nhoe(c, s, x, y, co, keo, mo=.5): [viet(c, s, x + keo * i / 14, y + 3 * math.sin(i), co, MU, 1, 0, False, mo * (1 - i / 16)) for i in range(15)]
def S3(c, t):
    b = luc(0, "Thuận") - .1; m = May(c, kf(t, (0, 1.08), (.3, 1), (b, 1.03, em), (b + .22, 1.1), (9, 1.14, em)), 480, 960, 0, lac(t, b, .3, 10))
    if t < b:
        q = _01((t - .5) / (b - 1.0))
        with m.lop(1):
            giay_ke(c, -300, 0, 1700, 2300, b=150)
            for i, s in enumerate(("Con xin lỗi cô", "Con hứa từ nay", "Con viết cho sạch")): u = _01(q * 3 - i); viet(c, s, 90, 685 + 300 * i, 140, MU, 1, 0, False, 1 - .45 * (u > 0)); nhoe(c, s, 90, 685 + 300 * i, 140, 230 * u) if u > 0 else None
            i = min(2, int(q * 3)); u = _01(q * 3 - i); X, Y = 140 + 760 * u, 720 + 300 * i; tay_minh(c, X, Y, 1.9, 24, "xoe", "T"); c.drawOval(skia.Rect.MakeXYWH(X - 80, Y - 74, 74, 120), skia.Paint(AntiAlias=True, Color4f=_c4(MU, .75 * q), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8)))
        dan_nhan(c, t, .2, 480, 500, "TAY ĐI, CHỮ LEM", mau=DO, co=100, den=b); return
    with m.lop(1):
        full(c, BX); [c.drawRect(skia.Rect.MakeXYWH(-200, y, 1500, 4), skia.Paint(Color4f=_c4("#FFFFFF", .08))) for y in range(100, 1900, 130)]; viet(c, "Thứ hai, ngày 28", 160, 640, 90, "#FFFFFF", 1, 0, False, .8); nv(c, "T", 480, 1760, 1050, t, "len_phai", mat="buon", nx=0)
        dau = nv  # bàn tay lem mực đưa thẳng ra ống kính
        tay_minh(c, 250, 1150, 3.0, -8, "xoe", "T"); [c.drawOval(skia.Rect.MakeXYWH(150 + dx, 1000 + dy, w_, h_), skia.Paint(AntiAlias=True, Color4f=_c4(MU, .78), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))) for dx, dy, w_, h_ in ((20, 0, 120, 110), (90, 40, 110, 120), (0, 80, 90, 80))]
    dan_nhan(c, t, b, 480, 500, "TAY TRÁI KHỔ DỮ!", mau=DO, co=98)
def hat_mau(c, x, y, k, t, i=0, mat="cuoi"): sv(c, c_(0, 0, 58, ("#2F5FD0", "#3E78E8", "#1F4FB8")[i % 3]) + p_("M-30 -28 Q-16 -44 6 -44", s="#BFD6FF", v=9) + g_(mat_vat(mat), "translate(0 -6) scale(.72)"), x, y + 6 * math.sin(t * 5 + i), k, 5 * math.sin(t * 4 + i), bong=False)
def S4(c, t):
    a, b, d = luc(0, "thấm") - .4, luc(0, "tay") - .5, luc(0, "chạy") - .15; m = May(c, kf(t, (0, 1.14), (.4, 1), (9, 1.04, em)), 480, 960, 0, lac(t, d, .4, 12)); q = em((t - d + .1) / .7)
    with m.lop(1):
        nen_doc(c, "#EAF4FF", "#CFE4FA"); c.drawRect(skia.Rect.MakeLTRB(-600, 1180, 1700, 2600), skia.Paint(Color4f=_c4("#F4E8CC"))); rd = random.Random(4)
        for i in range(70): x, y = rd.uniform(-100, 1180), rd.uniform(1200, 1900); sv(c, p_(f"M-70 0 Q0 {rd.uniform(-40,40):.0f} 70 {rd.uniform(-20,20):.0f}", s="#D9C391" if i % 2 else "#FFF9E8", v=15), x, y, 1, rd.uniform(-60, 60), bong=False)
        th = _01((t - a) / 2.2) * .35; sv(c, p_(f"M130 1184 Q90 {1010+60*th:.0f} 300 {990+60*th+6*math.sin(t*4):.0f} T660 {985+60*th:.0f} Q880 {1000+60*th:.0f} 830 1184 Q480 {1230+130*th:.0f} 130 1184 Z", "#8CC4F5", 8) + p_(f"M190 {1070+40*th:.0f} Q240 {1022+50*th:.0f} 330 {1020+50*th:.0f}", s="#FFFFFF", v=12), bong=False)
        for i in range(5): X = 220 + 130 * i + (560 * q * (.75 + .09 * i) if q > 0 else 0); hat_mau(c, X, 1000 + 40 * th - (60 * math.sin(q * 3.14)), 1.0, t, i, "cuoi" if t < b else "soc")
        [sv(c, p_("M0 0 C-22 30 -26 44 0 48 C26 44 22 30 0 0 Z", "#8CC4F5", 5), 260 + 120 * i, 1210 + 90 * ((t * .8 + i * .27) % 1), .8, bong=False) for i in range(5) if t > a]
        if t > b: X = kf(t, (b, -760), (d, -330, em), (d + .8, 620)); sv(c, p_("M-700 -430 H60 Q300 -420 330 -200 Q340 20 190 60 H-700 Z", "#FFD9BE", 11) + p_("M330 -200 Q340 20 190 60 H-120 Q200 20 210 -160 Z", MU, 0) + p_("M20 -300 Q110 -290 130 -230", s="#E3A98C", v=9), X, 990)
        if t > d: [viet(c, "~", 200 + 130 * i, 1130, 120, MU, 1, 0, False, .6 * q) for i in range(5)]
    dan_nhan(c, t, .2, 480, 500, "NƯỚC CHỞ HẠT MÀU", mau="#2F6FC4", co=92, den=a); dan_nhan(c, t, a, 480, 500, "CHƯA KỊP THẤM...", mau=VANG, chu=MUC, co=96, den=d); dan_nhan(c, t, d, 480, 500, "BỊ KÉO THEO TAY!", mau=DO, co=100); dan(c, dong_nho("Hình minh họa", 26), 480, 1470)
def S5(c, t):
    a, b, d = .0, luc(0, "chỗ") - .15, luc(0, "thân") - .15; z = kf(t, (0, 2.0), (b - .02, 2.06), (b + .3, 1.85, em), (d - .02, 1.88), (d + .35, 1.12, em), (9, 1.16, em)); X = kf(t, (0, 330), (b, 330), (b + .3, 390, em), (d, 390), (d + .35, 480, em)); Y = kf(t, (0, 1420), (b, 1410), (b + .3, 1130, em), (d, 1130), (d + .35, 960, em)); m = May(c, z, X, Y)
    with m.lop(1): nen_doc(c, "#E9FBF5", MN); soc_nen(c, "#D3F3E9", 60, 0, 260, .7); quang(c, 480, 960, 500, "#FFFFFF", .8); but(c, 300, 1500, 1, 0, 960)
    dan_nhan(c, t, .1, 560, 620, "NGÒI 0.5 mm", mau="#C8202F", co=92, den=b); dan_nhan(c, t, b, 560, 620, "ĐỆM ÊM TAY", mau="#C8202F", co=92, den=d); dan_nhan(c, t, d, 480, 500, "THẤY CÒN NHIÊU MỰC", mau="#C8202F", co=84); anh_shop(c, t, .3, 1480)
    if t > d + .3: sv(c, p_("M0 0 C-60 -10 -110 10 -150 50", s=DO, v=15) + p_("M-150 10 L-156 56 L-108 60", s=DO, v=15), 700, 850, nay((t - d - .3) / .25))
def S6(c, t):
    a, b, d = luc(0, "Bấm") - .05, luc(0, "viết") - .12, luc(0, "rồi") - .1; m = May(c, kf(t, (0, 1.05), (.3, 1), (9, 1.03, em)), 480, 960); i = 0 if t < b else 1 if t < d else 2
    with m.lop(1):
        if i == 1: giay_ke(c, -300, 0, 1700, 2300, b=150); h = _01((t - b) / .8); w = viet(c, "Dạ rồi!", 230, 1130, 200, MU, h); but(c, 236 + w, 1170 + 12 * math.sin(t * 34) * (h < 1), 1, 5 * math.sin(t * 9), 560); dan(c, chu_to("1", DO, 260, 20), 740, 1330, nay((t - b - .9) / .25)) if t > b + .9 else None
        else:
            full(c, ("#D9F2E9", "", "#FFE4DC")[i]); cham_nen(c, ("#C3EADC", "", "#FFD2C5")[i], 130, 24); t0 = a if i == 0 else luc(0, "nhớ") - .1; k = tat(t, t0 + .3, .3); L = 26 * k; but(c, 390, 1400, 1, 0, 760); tay_minh(c, 690 + 60 * (1 - _01((t - t0) / .25)), 640 + 26 * k, 1.5, -104, "chi", "G"); tan_ra(c, t, t0 + .3, 600, 700, 9, 60, 190, DO, 13, .3)
            if i == 2: sv(c, p_("M-190 -150 H190 V120 Q0 260 -190 120 Z", "#FFFFFF") + p_("M-190 -90 H190", s=MUC, v=7), 760, 1290, nay((t - d) / .3)); tich_x(c, 800, 1300, 1.1 * nay((t - d - .5) / .25), True) if t > d + .5 else None
    buoc(c, t, [(a, "BẤM NGÒI RA"), (b, "VIẾT, ĐẾM 1"), (d, "BẤM NGÒI VÔ")], "#1F7A6A", co=96)
def S7(c, t):
    b = luc(0, "Còn") - .15; x_ = luc(0, "xấu") - .1; m = May(c, kf(t, (0, 1.08), (.3, 1), (b, 1.02, em), (b + .2, 1.0), (9, 1.05, em)), 480, 960)
    with m.lop(1):
        if t < b:
            nen_doc(c, "#8F7BD0", "#D6C8FF"); p = skia.Path(); [(p.moveTo(x, -100), p.lineTo(x + 130, -100), p.lineTo(x - 500, 2000), p.lineTo(x - 630, 2000), p.close()) for x in (500, 760, 1300)]; c.drawPath(p, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .35))); viet(c, "Bìa bóng", 480, 960, 230, MU, 1, 0, False, giua=True); [sv(c, p_("M0 0 C-16 22 -20 34 0 38 C20 34 16 22 0 0 Z", "#2F5FD0", 5), x, 1040 + 12 * math.sin(t * 3 + x), 1.1, bong=False) for x in (240, 400, 520, 690)]; dan(c, chu_to("...", KEM_, 170, 16), 480, 1240, 1 + .05 * math.sin(t * 8))
        else:
            giay_ke(c, -300, 0, 1700, 2300, b=150); [viet(c, s, x, y, co, MU, _01((t - b - .15 * i) / .4), r) for i, (s, x, y, co, r) in enumerate((("chư  Xấu", 130, 760, 190, 7), ("nHư gÀ", 210, 960, 170, -9), ("bớI Rác", 120, 1160, 200, 5)))]; k = nay((t - x_) / .3); 
            if t > x_: but(c, 720, 1450, k, 10 * math.sin(t * 5), 560); sv(c, p_("M0 0 V-200", s=MUC, v=14) + p_(f"M4 -200 Q60 {-230+12*math.sin(t*7):.0f} 110 -200 T210 -200 V-110 Q160 {-90+12*math.sin(t*7):.0f} 110 -110 T4 -110 Z", "#FFFFFF"), 650, 1200, k * .9)
    dan_nhan(c, t, .15, 480, 500, "GIẤY BÓNG: ĐỢI CHÚT", mau="#6B54B8", co=88, den=b); dan_nhan(c, t, x_, 480, 500, "BÚT CHỊU THUA", mau=DO, co=104)
def S8(c, t):
    k = luc(1, 0) - .05; e = SC_LEN[SC]
    if t >= e - .1: M0(c, 0.0); return
    if t < k:
        m = May(c, kf(t, (0, 1.08), (.3, 1), (9, 1.03, em)), 480, 960)
        with m.lop(1): nen_doc(c, "#E9FBF5", MN); tia_xoay(c, t, "#FFFFFF", 480, 940, 16, 12, .6); hang(c, "44h", 620, 890, 400, 5 + math.sin(t * 2)); but(c, 170, 1240, 1, 2 * math.sin(t * 2.4), 760)
        dan_nhan(c, t, .1, 480, 500, "Ở GIỎ HÀNG", mau=DO, co=104); gio_goc(c, t); return
    u = t - k; z = kf(u, (0, .55), (.6, .6, em), (e - k - .3, .62), (e - k, 1.22, em)); m = May(c, z, 480, kf(u, (0, 1010), (9, 1000)))
    with m.lop(.9): full(c, BX) if z < .8 else giay_ke(c, -300, 0, 1700, 2300); viet(c, "Trả bài", 60, 420, 150, "#FFFFFF", 1) if z < .8 else None
    with m.lop(1):
        sv(c, p_("M130 1440 Q480 1230 830 1440 L900 2900 H60 Z", "#3FA9A5")); mat_van(c, 480, 1010, 3.05, u, "soc", nay((u - .5) / .3))
        if .15 < u < 1.0: X = kf(u, (.15, 1500), (.45, 760), (.65, 760), (.95, 1700, em)); tay_minh(c, X, 860, 3.0, -70, "nam", "G"); sv(c, r_(-20, -220, 40, 240, DO, 14) + p_("M-20 -220 L0 -270 L20 -220 Z", "#FFFFFF"), X - 60, 860, 1.5, -40)
    if z < .8: dan_nhan(c, u, .5, 480, 500, "CÔ CHẤM LÊN MẶT!", mau=DO, co=96)
het([M0, S1, S2, S3, S4, S5, S6, S7, S8])
