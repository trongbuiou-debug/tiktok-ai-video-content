"""Kính bảo vệ camera iPhone: "Lết bằng mắt". Mặt Đời bị kéo lê úp trên mặt kính màn hình, y như cụm camera bị úp xuống bàn mỗi ngày."""
import os
NGHI = {(0, 1): .15, (0, 'cuoi'): .3, (1, 'cuoi'): .5, (2, 'cuoi'): .35, (3, 'cuoi'): .3, (4, 'cuoi'): .3, (5, 'cuoi'): .35, (6, 'cuoi'): .4, (7, 'cuoi'): .3, (8, 1): .1, (8, 'cuoi'): .55}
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
TEM = ("KÍNH CAMERA iPHONE", "45v", "#2B2F45")
CHUYEN.update({1: ("tron", 480, 1000, "#FFC93C"), 2: ("pha", lambda A, B, p: vo_o(A, B, p), .15, .25), 3: ("chui", 480, 1280), 4: ("pha", lambda A, B, p: dai_cheo(A, B, p, ("#35B5AC", "#FFFFFF", "#22264B")), .1, .4), 5: ("doc", 1), 6: ("quet", 1), 7: ("pha", lambda A, B, p: toi_sang(A, B, p), .15, .3), 8: ("pha", lambda A, B, p: loe(A, B, p), .1, .25)})
GO = ("#E2A766", "#C98544", "#A9682F")
def toi_sang(A, B, p): im = A if p < .5 else B; return Image.blend(im, Image.new("RGB", im.size, (8, 8, 30)), max(0, 1 - abs(2 * p - 1)))
def go(c, y0=-200, dx=0.0, k=1.0):                                    # mặt bàn gỗ nhìn từ trên
    full(c, GO[0]); [c.drawRect(skia.Rect.MakeXYWH(-1500, y, 4000, 9), skia.Paint(Color4f=_c4(GO[1]))) for y in range(-100, 2100, 240)]; rd = random.Random(2)
    for i in range(34): x, y = (rd.uniform(-1500, 2500) + dx) % 2400 - 600, rd.uniform(0, 1920); sv(c, p_(f"M0 0 Q80 {rd.uniform(-22,22):.0f} {rd.uniform(130,300):.0f} 0", s=GO[1], v=5), x, y, bong=False)
def hat_cat(c, x, y, k, t, i=0, mat="gian"): sv(c, p_("M-48 20 L-34 -36 L10 -52 L50 -18 L40 36 L-10 50 Z", ("#F2D16B", "#FFE9A0", "#E8B94A")[i % 3], 7) + p_("M-34 -36 L4 -8 L50 -18 M4 -8 L-10 50", s="#C99A2E", v=5) + g_(mat_vat(mat, mieng=mat != "gian"), "translate(4 0) scale(.6)"), x, y, k, 12 * math.sin(t * 6 + i * 2), bong=False)
def tay_tren(c, x, y, k=1.0, who="G"): tay_minh(c, x, y, k, 176, "nam", who)
def mat_ep(c, t, X, dao=0.0, vong=0.0, xuoc=1.0):                    # mặt Đời úp bẹp vô mặt kính
    for i in range(26):                                               # vệt xước trên kính theo đường lết
        y = 760 + (i * 137) % 520; L = 260 + (i * 61) % 420; a = X - 420 - (i * 83) % 260
        c.drawLine(a, y, a - L * xuoc, y + 14 * math.sin(i), skia.Paint(AntiAlias=True, StrokeWidth=4 + i % 4, StrokeCap=skia.Paint.kRound_Cap, Color4f=_c4("#FFFFFF", .85)))
    c.save(); c.translate(X, 1010); c.scale(1.13, .93); quang(c, 0, 0, 430, "#22264B", .25); dau_to(c, "T", 0, 0, 2.9, t, "soc", 4 * math.sin(t * 9), nx=1.2 * math.sin(t * 7), quay=0); 
    for s, q in ((-1, 0), (1, 1)): c.drawOval(skia.Rect.MakeXYWH(s * 235 - 85, 30, 170, 120), skia.Paint(AntiAlias=True, Color4f=_c4("#FF9C8A", .5), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))
    c.restore()
    if vong > 0: [hang(c, "45v", X + dx, 985 + dy, 330, 0, k=vong) for dx, dy in ((-152, 0), (168, -36))]
def M0(c, t):
    b = luc(1, 0, 0) - .1
    if t < b:
        X = 520 + 150 * math.sin((t + .15) * 4.2); m = May(c, kf(t, (0, 1.16), (.5, 1.03, em), (9, 1.08)), 480, 980, 0, (6 * math.sin(t * 47), 6 * math.cos(t * 53))); go(c, dx=-260 * t)
        with m.lop(1):
            mat_ep(c, t, X); tay_tren(c, X + 40, 640, 2.7); [hat_cat(c, (140 + i * 190 - 330 * t) % 1200 - 60, 790 + (i * 151) % 480, .62, t, i) for i in range(7)]; tan_ra(c, t % .5, 0, X - 150, 960, 8, 150, 260, VANG, 12, .3); tan_ra(c, (t + .2) % .5, 0, X + 170, 940, 8, 150, 260, VANG, 12, .3)
        with m.lop(1.2): sv(c, p_("M-600 520 L1600 420 M-600 1500 L1600 1390", s="#FFFFFF", v=20, them='stroke-opacity=".25"'), bong=False)
        dan_nhan(c, t, -.3, 480, 480, "LẾT BẰNG MẮT?!", mau=DO, co=112); toi_goc(c, .5); return
    u = t - b; h = luc(1, "bàn", 0) - .15; m = May(c, kf(t, (b, 1.16), (b + .3, 1, em), (h, 1), (h + .15, 1.12), (9, 1.16)), 480, 1080, 0, lac(t, h, .4, 18))
    with m.lop(1):
        nen_doc(c, "#BFE3EA", "#EAF6F2"); c.drawRect(skia.Rect.MakeLTRB(-600, 1330, 1700, 2600), skia.Paint(Color4f=_c4(GO[0]))); c.drawRect(skia.Rect.MakeLTRB(-600, 1330, 1700, 1346), skia.Paint(Color4f=_c4(MUC)))
        y = kf(t, (b, 640), (h - .25, 940, em), (h, 1168, rot_v)); K_ = 26 * math.sin(t * 9) if t > h + .1 else 0; c.save(); c.translate(500 + K_, y); sv(c, r_(-420, -64, 840, 84, "#2B2F45", 40) + r_(-396, -50, 792, 14, "#5A607C", 7, 0) + r_(-330, 14, 440, 46, "#3A4060", 20) + "".join(r_(-300 + i * 136, 50, 112, 56, "#C9D0D8", 14) + c_(-244 + i * 136, 116, 48, "#FFFFFF", 8, 50 if t < h else 38) + c_(-244 + i * 136 + (0 if t < h else 10 * math.sin(t * 20)), 124, 18, MUC, 0) for i in range(3))); c.restore()
        [hat_cat(c, 160 + i * 130, 1316, .5, t, i) for i in range(6)]; tay_tren(c, 520 + K_, y - 60, 2.0)
        if t > h: [tan_ra(c, (t - h) % .4, 0, 256 + i * 136 + K_, 1300, 7, 40, 150, VANG, 11, .3) for i in range(3)]
    dan_nhan(c, t, b + .1, 480, 480, "NGÀY NÀO CŨNG VẦY!", mau="#2B2F45", co=88)
def rot_v(x): return _01(x) ** 2
def S1(c, t):
    d = luc(0, "Kính") - .12; m = May(c, kf(t, (0, 1.12), (.35, 1), (9, 1.05, em)), 480, 960, 0, rung_(t, (.28, .3, 16)))
    with m.lop(1): nen_doc(c, "#FFE28A", "#FFB63C"); tia_xoay(c, t, "#FFF3C4", 480, 930, 16, 12, .8); quang(c, 480, 930, 580, "#FFFFFF", .85); y = kf(t, (0, -1300), (.28, 34, rot_v), (.45, 0, em)); hang(c, "45m", 480, 900 + y, 810, -2 + 1.6 * math.sin(t * 2)); tan_ra(c, t, .28, 480, 930, 18, 440, 780, "#FFFFFF", 22); giay_mau(c, t, .3, 480, 900, 40)
    dan_nhan(c, t, d, 480, 1400, "KÍNH CAMERA", "Cho iPhone", mau=DO, co=112); anh_shop(c, t, .5, 1516); lap_lanh(c, t, ((180, 620, 1.1), (840, 700, 1), (760, 1200, .9)))
LE = ((330, 800), (330, 1110), (640, 955))
def lung_may(c, t, vong=(0, 0, 0), mat="soc", k=1.0, cx=480, cy=960, mau="#EDEBE4"):       # lưng điện thoại nhìn thẳng, ba mắt camera
    c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-480, -960); sv(c, r_(90, 560, 1100, 1700, mau, 130) + r_(140, 610, 700, 700, "#F7F5EF", 120) + c_(640, 710, 46, "#FFF6D8", 7) + c_(640, 1210, 34, "#2B2F45", 7))
    for i, (x, y) in enumerate(LE):
        sv(c, c_(0, 0, 140, "#C9CDD2", 9) + c_(0, 0, 112, "#1B1D2E", 6) + c_(-26, -30, 26, "#4A5078", 0) + g_(mat_vat(mat if vong[i] < .5 else "cuoi", nx=.5 * math.sin(t * 3 + i), vien=MUC if vong[i] < .5 else "#FFFFFF"), "scale(1.15)"), x, y, bong=False)
        if vong[i] > 0: hang(c, "45v", x, y, 300, 0, k=vong[i])
    c.restore()
def S2(c, t):
    T_ = [luc(0, "mắt") - .1, luc(0, "ba", ) + .55, luc(0, "vòng") + .22]; T_ = [luc(0, 0) + .25, luc(0, 0) + .6, luc(0, 0) + .95]; h = luc(0, "bàn") - .12; m = May(c, kf(t, (0, 1.05), (h - .1, 1.0, em), (h, 1), (h + .15, 1.1), (9, 1.14, em)), 480, 960, 0, rung_(t, *[(q + .16, .2, 10) for q in T_], (h, .3, 14)))
    if t < h - .35:
        with m.lop(1): full(c, "#35B5AC"); cham_nen(c, "#4BC6BD", 140, 26); lung_may(c, t, [(2.6 - 1.6 * ra((t - q) / .16) if t > q else 0) for q in T_], "thuong"); [tan_ra(c, t, q + .15, x, y, 12, 170, 280, "#FFFFFF", 14) for q, (x, y) in zip(T_, LE)]; [no_sao(c, t, q + .15, x + 120, y - 120, "TÁCH!", VANG, 84, den=q + .8) for q, (x, y) in zip(T_, LE)]
        dan_nhan(c, t, .1, 480, 480, "3 MẮT, 3 VÒNG", mau="#2B2F45", co=108); return
    with m.lop(1):
        nen_doc(c, "#BFE3EA", "#EAF6F2"); c.drawRect(skia.Rect.MakeLTRB(-600, 1330, 1700, 2600), skia.Paint(Color4f=_c4(GO[0]))); c.drawRect(skia.Rect.MakeLTRB(-600, 1330, 1700, 1346), skia.Paint(Color4f=_c4(MUC))); y = kf(t, (h - .35, 860), (h, 1150, rot_v)); c.save(); c.translate(480, y)
        sv(c, r_(-420, -84, 840, 100, "#2B2F45", 46) + r_(-396, -68, 792, 16, "#5A607C", 8, 0) + r_(-330, 10, 500, 46, "#3A4060", 20) + "".join(r_(-300 + i * 156, 48, 136, 70, "#C9D0D8", 14) + g_(mat_vat("cuoi", mieng=False), f"translate({-232+i*156} 82) scale(.8)") + r_(-312 + i * 156, 116, 160, 66, MUC, 18) + r_(-300 + i * 156, 124, 136, 14, "#8A95A3", 7, 0) for i in range(3))); c.restore(); tay_tren(c, 500, y - 80, 2.0) if t < h + .4 else None; [hat_cat(c, 130 + i * 140, 1322, .45, t, i, "soc") for i in range(6)]
        if t > h + .3: sv(c, p_("M0 0 V90 M-34 56 L0 96 L34 56", s=DO, v=18), 480, 1060 - 14 * abs(math.sin(t * 7)), 1)
    dan_nhan(c, t, h, 480, 480, "VÒNG CHỊU TRẦY TRƯỚC", mau=XANH, co=82)
def S3(c, t):
    b = luc(0, "Hạt") - .1; d = luc(0, "chà") - .12; m = May(c, kf(t, (0, 1.12), (.35, 1), (b, 1.02, em), (b + .25, 1.0), (d, 1.02), (d + .2, 1.12), (9, 1.18, em)), 480, 1040, 0, [6 * math.sin(t * 61), 5 * math.cos(t * 57)] if t > d else (0, 0))
    with m.lop(1):
        nen_doc(c, "#22264B", "#3A4378"); [c.drawCircle((i * 197) % 1100, 400 + (i * 131) % 760, 5, skia.Paint(Color4f=_c4("#FFFFFF", .5))) for i in range(24)]
        if t < b:
            sv(c, p_("M-600 560 H1700 V900 Q1700 960 1640 960 H760 L730 1130 Q722 1170 680 1170 H280 Q238 1170 230 1130 L200 960 H-600 Z", "#8A95A3") + p_("M-600 900 H1700", s="#C9D0D8", v=14) + g_(mat_vat("soc", ny=1), "translate(480 1070) scale(1.6)")); c.drawRect(skia.Rect.MakeLTRB(-600, 1330, 1700, 2600), skia.Paint(Color4f=_c4(GO[0]))); sv(c, p_("M790 990 V1290 M756 1030 L790 986 L824 1030", s=VANG, v=16)); [hat_cat(c, 60 + 150 * i, 1310, .55, t, i) for i in range(7)]
        else:
            q = (t - d) * 5 if t > d else 0; X = 40 * math.sin(q * 1.3); sv(c, p_("M-600 420 H1700 V1010 H-600 Z", "#A9B2BD") + p_("M-600 1010 H1700", v=12) + p_("M-600 960 H1700", s="#D7DDE4", v=16) + "".join(p_(f"M{x} {1000-12*(i%3)} l{int(170*_01((t-d)/1.2))} {-10-8*(i%2)}", s="#5A6478", v=10) for i, x in enumerate(range(-40, 1000, 150)) if t > d) + g_(mat_vat("soc" if t > d else "thuong", ny=.8), "translate(480 760) scale(2)")); y = 1150 if t < d else 1072
            c.drawRect(skia.Rect.MakeLTRB(-600, 1420, 1700, 2600), skia.Paint(Color4f=_c4(GO[0]))); hat_cat(c, 250 + X, y + 40, 2.2, t, 0); hat_cat(c, 600 + X, y + 60, 2.6, t, 1); dan(c, nhan("VÀNH KIM LOẠI", "", "#5A6478", "#FFFFFF", 56, -2), 330, 620); dan(c, nhan("HẠT CÁT: CỨNG HƠN", "", "#C99A2E", "#FFFFFF", 56, 2), 560, 1360) if t < d else None; [tan_ra(c, (t - d) % .35, 0, x + X, 1010, 8, 40, 200, VANG, 13, .3) for x in (250, 600)] if t > d else None
    dan_nhan(c, t, .15, 480, 480, "CAMERA LỒI NHẤT", mau=DO, co=104, den=b); dan_nhan(c, t, d, 480, 480, "KÉT KÉT KÉT!", mau=DO, co=116); dan(c, dong_nho("Hình minh họa", 26), 480, 1480)
def S4(c, t):
    a, b = luc(0, "chói") - .75, luc(0, "mờ") - .75; m = May(c, kf(t, (0, 1.08), (.35, 1), (9, 1.05, em)), 480, 960); q = em((t - .5) / .4)
    with m.lop(1):
        nen_doc(c, "#DDF5F2", "#9FDDD6")
        for i, (y0, mm, s, tt) in enumerate(((760, "#8FD3F2", "AR", a), (1040, "#C9B8F5", "AF", b))):
            y = 900 + (y0 - 900) * q; on = t > tt; sv(c, f'<ellipse cx="0" cy="0" rx="330" ry="104" fill="{mm}" stroke="{MUC}" stroke-width="{12 if on else 7}" fill-opacity=".85"/>' + p_("M-230 -30 Q-120 -78 20 -80", s="#FFFFFF", v=16), 480, y, 1.06 if on else 1, bong=False); chu(c, s, 480, y, 110, MUC)
        sv(c, c_(0, 0, 340, "#1B1D2E", 9, 110) + c_(0, -8, 270, "#3A4060", 6, 82), 480, 1300); hang(c, "45v", 480, 1292, 0.1, 0)
        if a < t < b: [sv(c, p_(f"M{x0} 480 L{x0+120} 740 L{x0+250} 520", s=VANG, v=16, them='stroke-dasharray="40 20"') + p_(f"M{x0+226} 560 L{x0+254} 512 L{x0+206} 526", s=VANG, v=14), bong=False) for x0 in (240, 430)]; sv(c, "".join(p_(f"M{60*math.cos(g):.0f} {60*math.sin(g):.0f} L{92*math.cos(g):.0f} {92*math.sin(g):.0f}", s=VANG, v=13) for g in [6.283 * i / 8 for i in range(8)]) + c_(0, 0, 46, VANG), 190, 600, .9, t * 40)
        if t > b: [c.drawCircle(480 + 260 * math.cos(i * 2.3) * (1 + 1.4 * _01((t - b) / .7)), 1000 - 90 * _01((t - b) / .7) + 50 * math.sin(i * 3), 60, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .8 * (1 - _01((t - b - .2) / .6))), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))) for i in range(9)]
    dan_nhan(c, t, .1, 480, 480, "KÍNH 2 TẦNG", "Theo shop ghi", mau="#2B2F45", co=100, den=a); dan_nhan(c, t, a, 480, 480, "AR: BỚT CHÓI", mau="#2F8FC4", co=108, den=b); dan_nhan(c, t, b, 480, 480, "AF: BỚT MỜ", mau="#7A5FD0", co=108); dan(c, dong_nho("Hình minh họa các tầng kính", 26), 480, 1480)
def S5(c, t):
    a, b, d = luc(0, "Lau") - .05, luc(0, "canh") - .12, luc(0, "ấn") - .12; m = May(c, kf(t, (0, 1.05), (.3, 1), (9, 1.03, em)), 480, 960)
    with m.lop(1):
        full(c, ("#FFE9B0", "#D9F2F0", "#FFD9D2")[0 if t < b else 1 if t < d else 2]); soc_nen(c, "#FFFFFF", 110, t * 24, 240, .35); w = [0, 0, 0]
        if t > b: w[0] = 1 if t > d else 1.25
        if t > d: w = [1, 1 if t > d + .35 else 0, 1 if t > d + .7 else 0]
        lung_may(c, t, w, "met" if t < a + .6 else "thuong")
        if t < b: X = 480 + 210 * math.sin(t * 9); [c.drawCircle(200 + (i * 173) % 560, 720 + (i * 97) % 520, 9, skia.Paint(Color4f=_c4("#8A7A55", 1 - _01((t - a - .2) / .7)))) for i in range(22)]; sv(c, p_("M-150 -80 Q0 -120 150 -70 L170 80 Q0 120 -160 90 Z", "#F7A8B8") + p_("M-100 -30 Q0 -60 110 -20", s="#FFFFFF", v=9), X, 960 + 60 * math.sin(t * 5), 1, 8 * math.sin(t * 9)); tay_minh(c, X + 40, 1040 + 60 * math.sin(t * 5), 1.7, -30, "xoe", "G")
        elif t < d: q = nay((t - b) / .3); sv(c, f'<circle cx="0" cy="0" r="190" fill="none" stroke="{DO}" stroke-width="12" stroke-dasharray="36 24"/>' + p_("M-230 0 H-150 M230 0 H150 M0 -230 V-150 M0 230 V150", s=DO, v=12), *LE[0], q, 0, bong=False); tay_minh(c, 500, 960, 1.6, -40, "chi", "G")
        else: i = min(2, int((t - d) / .35)); x, y = LE[i]; u = (t - d) - .35 * i; tay_minh(c, x + 40, y + 60 + 40 * abs(math.cos(u * 9)) * (u < .35), 1.6, -30, "chi", "G"); [tan_ra(c, t, d + .35 * j, *LE[j], 12, 165, 270, "#FFFFFF", 14) for j in range(3)]
    buoc(c, t, [(a, "LAU SẠCH BỤI"), (b, "CANH ĐÚNG MẮT"), (d, "ẤN NHẸ")], "#2B2F45", y=480, co=92)
def S6(c, t):
    b = luc(0, "À") - .12; n = luc(0, "nạy") - .1; m = May(c, kf(t, (0, 1.75), (b - .05, 1.85), (b + .25, 1.0, em), (9, 1.05, em)), kf(t, (0, 560), (b, 560), (b + .25, 480, em)), kf(t, (0, 700), (b, 700), (b + .25, 960, em)), 0, lac(t, n + .2, .3, 12))
    with m.lop(1):
        nen_doc(c, "#FFD6A0", "#F59A5B"); cham_nen(c, "#FFE4BE", 150, 26, 0, .6)
        if t < b: hang(c, "45t", 480, 1010, 580, 0); sv(c, f'<ellipse cx="0" cy="0" rx="112" ry="66" fill="none" stroke="{DO}" stroke-width="13"/>', 620, 640, nay((t - .3) / .3), -8, bong=False) if t > .3 else None
        else:
            q = em((t - n) / .25); sv(c, r_(120, 1130, 720, 300, "#EDEBE4", 60) + c_(480, 1130, 220, "#C9CDD2", 9, 66) + c_(480, 1120, 176, "#1B1D2E", 6, 48)); y = 1086 - 300 * nay((t - n - .18) / .3) * (t > n + .18); c.save(); c.translate(480, y); c.scale(1, .42 + .3 * _01((t - n - .2) / .3)); hang(c, "45v", 0, 0, 470, 0); c.restore(); c.save(); c.translate(1000 - 170 * _01((t - b) / .25), 1150); c.rotate(-20 - 16 * q); hang(c, "45t", 0, 0, 400, 180 + 90, neo=(.68, .06)); c.restore()
    dan_nhan(c, t, .25, 480, 480, "CÁI KHOÉT ĐỂ CHI?", mau="#2B2F45", co=92, den=b); dan_nhan(c, t, b, 480, 480, "ĐỒ THÁO VÒNG!", mau=XANH, co=108); anh_shop(c, t, .3, 1490)
def S7(c, t):
    a, b, d = luc(0, "lau") - .12, luc(0, "gỡ") - .15, luc(0, "Và") - .1; m = May(c, kf(t, (0, 1.1), (.3, 1), (9, 1.04, em)), 480, 960)
    with m.lop(1):
        if t < d:
            nen_doc(c, "#0E1030", "#2B2F66"); [c.drawRect(skia.Rect.MakeXYWH(x, y, 26, 34), skia.Paint(Color4f=_c4("#FFD98A", .8))) for x in range(60, 1000, 70) for y in range(980, 1250, 74) if (x * 7 + y) % 5 < 3]; mo_ = 1 - .55 * _01((t - a) / .5) - .45 * _01((t - b) / .4); sv(c, r_(470, 760, 22, 600, "#4A5078", 6) + c_(480, 760, 60, "#FFF3C4"), bong=False)
            quang(c, 480, 760, 240 + 380 * mo_, "#FFE9A0", .9); [quang(c, 480 + 150 * i, 760 + 120 * i, 60 + 20 * i, "#9FE0FF", .7 * mo_) for i in (1, 2, 3)]; c.drawRect(skia.Rect.MakeLTRB(-200, 752, 1300, 768), skia.Paint(Color4f=_c4("#FFFFFF", .55 * mo_), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9))); sv(c, r_(150, 560, 660, 880, "none", 40).replace(f'stroke="{MUC}"', 'stroke="#FFFFFF"') + p_("M150 1300 H810", s="#FFFFFF", v=5) + c_(480, 1370, 42, "#FFFFFF", 0), bong=False)
            if a < t < b: tay_minh(c, 480 + 170 * math.sin(t * 10), 900, 1.7, -24, "xoe", "G")
        else:
            nen_doc(c, "#E9F3FF", "#BFD9F5")
            for i, (s, ok) in enumerate((("15", False), ("16 PRO", True))): k = nay((t - d - .12 * i) / .3); sv(c, r_(-170, -330, 340, 640, "#2B2F45" if not ok else "#EDEBE4", 60) + r_(-140, -300, 210, 210, "#F7F5EF", 40) + "".join(c_(x, y, 44, "#1B1D2E", 7) for x, y in (((-80, -240), (0, -150)) if not ok else ((-80, -240), (-80, -140), (14, -190)))), 270 + 420 * i, 1000, k); chu(c, s, 270 + 420 * i, 1130, 76, "#FFFFFF" if not ok else MUC, k); tich_x(c, 370 + 420 * i, 760, 1.4 * k, ok); [hang(c, "45v", 270 + 420 + x, 1000 + y, 104, 0, k=k) for x, y in ((-80, -240), (-80, -140), (14, -190))] if ok else None
    dan_nhan(c, t, .1, 480, 480, "CHỤP ĐÊM BỊ LÓA?", mau="#6B54B8", co=94, den=a); dan_nhan(c, t, a, 480, 480, "LAU KÍNH", mau="#2F8FC4", co=120, den=b); dan_nhan(c, t, b, 480, 480, "GỠ RA", mau=DO, co=130, den=d); dan_nhan(c, t, d, 480, 480, "ĐÚNG ĐỜI MÁY!", mau="#2B2F45", co=108)
def S8(c, t):
    k = luc(1, 0) - .05; e = SC_LEN[SC]; z = luc(1, "Kéo") - .1
    if t >= e - .12: M0(c, 0.0); return
    if t < k:
        m = May(c, kf(t, (0, 1.08), (.3, 1), (9, 1.03, em)), 480, 960)
        with m.lop(1): nen_doc(c, "#FFE28A", "#FFB63C"); tia_xoay(c, t, "#FFF3C4", 480, 930, 16, 12, .8); hang(c, "45m", 480, 930, 700, -2 + 1.6 * math.sin(t * 2))
        dan_nhan(c, t, .1, 480, 480, "Ở GIỎ HÀNG", mau=DO, co=104); gio_goc(c, t); return
    u = t - k; m = May(c, kf(t, (k, 1.1), (k + .3, 1), (z, 1.0), (e, 1.16, em)), 480, 980); X = 480 + (110 * math.sin((t - z) * 6) if t > z else 0); go(c, dx=-260 * max(0, t - z))
    with m.lop(1):
        dau_to(c, "T", X, 1010, 2.9, t, "cuoi" if t < z else "soc", 5 * math.sin(t * 5), nx=0); [hang(c, "45v", X + dx, 985 + dy, 330, 0, k=nay((u - .1 - .12 * i) / .25)) for i, (dx, dy) in enumerate(((-152, 0), (168, -36))) if u > .1 + .12 * i]
    dan_nhan(c, u, .1, 480, 480, "ĐEO 2 VÒNG RỒI!", mau=XANH, co=100, den=z - k); dan_nhan(c, t, z, 480, 480, "KÉO TUI ĐI!", mau=DO, co=112); toi_goc(c, .5)
het([M0, S1, S2, S3, S4, S5, S6, S7, S8])
