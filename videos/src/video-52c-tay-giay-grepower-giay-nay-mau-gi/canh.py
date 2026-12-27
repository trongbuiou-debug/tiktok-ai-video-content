"""Chai tẩy giày GrePower: "Đố bạn đôi giày này màu gì?". Trường quay game show xanh dương, vàng; giày, vớ, phân tử có mặt mũi."""
import os
NGHI = {(0, 1): .35, (0, 2): .1, (0, 'cuoi'): .3, (1, 'cuoi'): .55, (2, 'cuoi'): .35, (3, 'cuoi'): .4, (4, 'cuoi'): .4, (5, 'cuoi'): .35, (6, 'cuoi'): .35, (7, 1): .3, (7, 'cuoi'): .75}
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
TEM = ("CHAI TẨY GIÀY GREPOWER", "52d", "#0B4FA8")
CHUYEN.update({1: ("pha", lambda A, B, p: lau_kinh(A, B, p), .15, .45), 2: ("quet", 1), 3: ("pha", lambda A, B, p: xoay_vong(A, B, p), .15, .35), 4: ("tron", 480, 1000, "#FFC93C"), 5: ("doc", -1), 6: ("pha", lambda A, B, p: dai_cheo(A, B, p, ("#FFC93C", "#0B4FA8", "#19B5C9")), .1, .4), 7: ("pha", lambda A, B, p: lau_kinh(A, B, p), .15, .45)})
def lau_kinh(A, B, p):                                                # vệt cọ quét zíc zắc lộ cảnh sau
    s = 4; W, H = 1080 // s, 1920 // s; m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); n = 6; q = min(1, p * 1.08) * n
    if q >= n: return B
    for i in range(n):
        u = max(0, min(1, q - i)); y = H * (i + .5) / n
        if u > 0: w = H / n + 12; x = W * u + 20; d.rectangle([0, y - w / 2, x, y + w / 2] if i % 2 == 0 else [W - x, y - w / 2, W, y + w / 2], fill=255); [d.ellipse([(x if i % 2 == 0 else W - x) - 16, y + dy - 9, (x if i % 2 == 0 else W - x) + 16, y + dy + 9], fill=255) for dy in range(-36, 37, 12)] if u < 1 else None
    return Image.composite(B, A, m.resize(A.size, Image.BILINEAR))
_THAN = "M-330 90 C-346 10 -332 -90 -300 -190 C-250 -214 -170 -214 -112 -196 C-70 -110 20 -70 130 -50 C250 -30 340 0 348 90 Z"
@lru_cache(None)
def _giay(ban, matt, ma):                                             # giày thể thao; ban 0..1 là độ dơ
    m = lambda a, b: "#%02X%02X%02X" % tuple(round(int(a[i:i+2], 16) * (1 - ban) + int(b[i:i+2], 16) * ban) for i in (1, 3, 5)); T_ = m("#FFFFFF", ma)
    do = "" if ban < .5 else "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#6E4A2C" opacity=".55"/>' for x, y, rx, ry in ((-230, 40, 60, 28), (-60, 30, 80, 24), (150, 20, 60, 26), (260, 60, 46, 18), (-250, -120, 36, 44), (-20, -60, 44, 18))) + "".join(c_(x, y, r, "#5A3A22", 0) for x, y, r in ((60, 64, 9), (-140, 66, 8), (210, -14, 8), (-180, -20, 10), (100, -26, 7), (-290, -20, 8)))
    return lop_svg(g_(p_(_THAN, T_, 11) + do + p_("M-330 90 C-346 10 -332 -90 -300 -190 L-240 -206 C-226 -100 -250 0 -240 90 Z", m("#19B5C9", "#8A6A3E"), 8) + p_("M-140 -150 L-60 -190 M-106 -112 L-22 -160 M-58 -78 L24 -122 M0 -56 L74 -94", s=m("#19B5C9", "#8A6A3E"), v=17) + p_("M70 40 Q150 -20 330 30", s=m("#C9D3DC", "#7E5C38"), v=9) + r_(-352, 84, 712, 74, m("#F2F6FA", "#7E5C38"), 34, 11) + p_("M-320 122 H330", s=m("#19B5C9", "#5A3A22"), v=8) + g_(mat_vat(matt, vien=MUC if matt != "cuoi" and matt != "met" or ban < .5 else "#FFFFFF"), "translate(-20 26) scale(1.25)"), "translate(380 230)"), 760, 420)
def giay_(c, x, y, k, ban=1.0, mat="buon", rot=0.0, lat=1, mo=1.0, ma="#A67C52"): c.save(); c.translate(x, y); c.scale(lat, 1); dan(c, _giay(ban, mat, ma), 0, 0, k, rot, mo=mo); c.restore()
def lau(c, x, y, k, p, mat="soc", rot=0.0):                           # giày dơ, vệt lau lộ màu trắng theo p
    giay_(c, x, y, k, 1.0, mat, rot)
    if p > 0: c.save(); c.translate(x, y); c.rotate(rot); q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(-400 * k, -240 * k, (-400 + 800 * min(1, p)) * k, 240 * k)); c.clipPath(q, True); dan(c, _giay(0.0, mat, "#A67C52"), 0, 0, k); c.restore()
def san(c, m, t, sang=1):                                             # sân game show
    with m.lop(.5):
        nen_doc(c, "#06245E", "#0B4FA8", "#1C7ED6"); c.save(); c.translate(480, 1040); c.rotate(t * 12); [sv(c, p_("M0 0 L-120 -1600 L120 -1600 Z", "#FFFFFF", 0, them='fill-opacity=".10"'), 0, 0, 1, i * 30, bong=False) for i in range(12)]; c.restore()
        for i in range(26): a = i * 2 * math.pi / 26; o = (i + int(t * 8)) % 3 == 0; c.drawCircle(480 + 640 * math.cos(a), 1010 + 640 * math.sin(a), 24, skia.Paint(AntiAlias=True, Color4f=_c4("#FFF3B0" if o else "#D99A1E")))
    with m.lop(1): sv(c, c_(480, 2230, 1000, "#FFC93C", 10) + c_(480, 2290, 1000, "#0B3A86", 8), bong=False)
def cho(c, x, y, k, ten, mau="#FFFFFF"): sv(c, r_(-190, -62, 380, 124, mau, 30), x, y, k); chu(c, ten, x, y, 62 * 1, MUC if mau == "#FFFFFF" else "#FFFFFF", k)
def bot(c, t, x, y, R, n=9, k=1.0): [c.drawCircle(x + R * math.cos(i * 2.4 + t * 5) * (.4 + .6 * ((i * 37) % 10) / 10), y + R * .6 * math.sin(i * 2.4 + t * 5), (16 + 7 * (i % 4)) * k, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .95))) or c.drawCircle(x + R * math.cos(i * 2.4 + t * 5) * (.4 + .6 * ((i * 37) % 10) / 10), y + R * .6 * math.sin(i * 2.4 + t * 5), (16 + 7 * (i % 4)) * k, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4, Color4f=_c4("#8FC9E8"))) for i in range(n)] if n else None
def khan(c, x, y, k, rot, who="G"): tay_minh(c, x, y + 30 * k, .8 * k, rot, "nam", who); sv(c, p_("M-130 -76 Q-60 -110 0 -84 Q70 -106 130 -70 L116 76 Q40 106 0 80 Q-70 108 -124 72 Z", "#FFC93C") + p_("M-90 -40 Q0 -64 92 -36 M-90 6 Q0 -16 90 10", s="#E0A21E", v=8), x, y, k, 6 * math.sin(x * .05))
def M0(c, t):
    b = luc(1, 0, 0) - .06; d = luc(2, 0, 0) - .06
    if t < b:
        m = May(c, kf(t, (0, 1.22), (.45, 1.0, em), (b, 1.07)), 480, 1000, 0, rung_(t, (0, .35, 12))); san(c, m, t)
        with m.lop(1): quang(c, 480, 1010, 480, "#FFFFFF", .8); giay_(c, 480, 960 + 14 * math.sin(t * 5), 1.12, 1, "met", 3 * math.sin(t * 3)); chu(c, "?", 160, 760, 190, VANG, 1 + .1 * math.sin(t * 9), -14); chu(c, "?", 810, 760, 190, VANG, 1 + .1 * math.sin(t * 9 + 2), 14); [cho(c, 265 + 430 * (i % 2), 1310 + 160 * (i // 2), nay((t + .25 - .05 * i) / .25), s, mm) for i, (s, mm) in enumerate((("NÂU", "#8A5A34"), ("KEM", "#D9A85A"), ("XÁM", "#6E7690"), ("???", "#E5484D")))]
        dan_nhan(c, t, -.3, 480, 500, "GIÀY NÀY MÀU GÌ?", mau=DO, co=112); return
    if t < d:
        k = luc(1, "Màu") - .1; m = May(c, kf(t, (b, 1.12), (b + .25, 1), (9, 1.05, em)), 480, 1000); san(c, m, t)
        with m.lop(1): bong_san(c, 330, 1700, 220, 30); nv(c, "T", 330, 1700, 960, t, "len_phai", mat="cuoi", nx=.6); giay_(c, 690, 1290, .62, 1, "met", 5 * math.sin(t * 4)); sv(c, r_(-190, 0, 380, 330, "#E5484D", 30), 690, 1420) if False else None; t > k and (sv(c, p_("M-60 -90 H60 L46 90 H-46 Z", "#C08A52") + r_(-70, -112, 140, 30, "#FFFFFF", 12) + p_("M10 -112 L34 -190", s="#E5484D", v=14), 690, 880, 1.3 * nay((t - k) / .3), 6 * math.sin(t * 5)))
        dan_nhan(c, t, b + .05, 480, 500, "DỄ ẸC!", mau=XANH, co=130, den=k); dan_nhan(c, t, k, 480, 500, "CÀ PHÊ SỮA!", mau="#8A5A34", co=124); return
    q = _01((t - luc(2, "Màu") + .1) / .55); m = May(c, kf(t, (d, 1.14), (d + .2, 1), (9, 1.06, em)), 480, 1000, 0, lac(t, d, .3, 16)); san(c, m, t)
    with m.lop(1): quang(c, 480, 1040, 480, "#FFFFFF", .8); lau(c, 480, 1040, 1.22, q, "soc" if q < 1 else "cuoi"); 0 < q < 1 and khan(c, 480 - 400 * 1.22 + 800 * 1.22 * q, 1060 + 60 * math.sin(t * 30), 1.15, 0); q >= 1 and (lap_lanh(c, t, ((200, 900, 1.2), (780, 960, 1.4), (460, 1180, 1.0))), tan_ra(c, t, luc(2, "Màu") + .45, 480, 1040, 14, 420, 640, "#FFFFFF", 18))
    dan_nhan(c, t, d, 480, 500, "SAI RỒI!", mau=DO, co=136, den=luc(2, "Màu") - .1); dan_nhan(c, t, luc(2, "Màu") - .1, 480, 500, "MÀU TRẮNG MÀ!", mau="#0B4FA8", co=116)
def rot_v(x): return _01(x) ** 2
def S1(c, t):
    d = luc(0, "GrePower") - .15; m = May(c, kf(t, (0, 1.14), (.35, 1), (9, 1.05, em)), 480, 960, 0, rung_(t, (.28, .3, 18)))
    with m.lop(1): nen_doc(c, "#FFE27A", "#FFC21E"); tia_xoay(c, t, "#FFF3B0", 480, 930, 16, 14, .9); quang(c, 480, 930, 540, "#FFFFFF", .95); y = kf(t, (0, -1300), (.28, 34, rot_v), (.45, 0, em)); giay_(c, 205, 1180, .44, 0, "cuoi", -10 + 4 * math.sin(t * 5)); giay_(c, 755, 1180, .44, 0, "cuoi", 10 - 4 * math.sin(t * 5), -1); hang(c, "52d", 480, 910 + y, 216, -4 + 2.5 * math.sin(t * 2.2)); tan_ra(c, t, .28, 480, 950, 18, 440, 780, "#FFFFFF", 22); giay_mau(c, t, .3, 480, 900, 40); k = luc(0, "cọ") - .15; t > k and (sv(c, p_("M0 0 C-60 -70 -120 -60 -190 -20 M-46 -52 L0 0 L-62 14", s=DO, v=18), 640, 690, .9 * nay((t - k) / .3), 180), dan_nhan(c, t, k, 790, 640, "CỌ SẴN", mau=DO, co=52))
    dan_nhan(c, t, d, 480, 1400, "GREPOWER", "Chai tẩy giày, cọ gắn sẵn", mau="#0B4FA8", co=128); anh_shop(c, t, .5, 1530); lap_lanh(c, t, ((250, 760, 1.2), (720, 860, 1.1)))
def chai(c, x, y, k, rot): hang(c, "52d", x, y, 215 * k, rot)
def S2(c, t):
    b, d = luc(0, "chà") - .12, luc(0, "rồi") - .1; e = luc(0, "Khỏi") - .1; m = May(c, kf(t, (0, 1.05), (.3, 1), (9, 1.03)), 480, 1000); X = 480 + 230 * math.cos(t * 7); Y = 1160 + 60 * math.sin(t * 7)
    with m.lop(1):
        nen_doc(c, *(("#D9F7FF", "#8FD3F2") if t < b else ("#FFF2C9", "#FFD98A") if t < d else ("#E4F9D9", "#A5E39A"))); cham_nen(c, "#FFFFFF", 140, 24, t * 20, .5); bong_san(c, 480, 1440, 340, 34)
        if t < b: s = .035 * math.sin(t * 12); giay_(c, 480, 1260, 1.12, 1, "soc"); c.save(); c.translate(480, 880); c.scale(1 - s, 1 + s); chai(c, 0, 0, .78, 180); c.restore(); [c.drawCircle(480 + 30 * math.sin(i * 3), 1190 - 20 + 90 * ((t * 1.6 + i / 4) % 1), 15, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF"))) for i in range(4)]; bot(c, t, 480, 1230, 130, int(max(0, t - .4) * 8))
        elif t < d: giay_(c, 480, 1260, 1.12, 1, "cuoi"); bot(c, t * .3, 480, 1230, 330, 26, 1.5); bot(c, t, X, Y + 60, 120, 9, 1.2); chai(c, X + 60, Y - 330, .72, 168 + 8 * math.sin(t * 7))
        else: q = _01((t - d - .1) / .7); lau(c, 480, 1260, 1.12, q, "cuoi"); q < 1 and khan(c, 80 + 800 * q, 1260 + 50 * math.sin(t * 28), 1.1, 0); q >= 1 and lap_lanh(c, t, ((220, 1120, 1.3), (760, 1180, 1.4), (480, 1380, 1.0))); t > e and (sv(c, p_("M0 -150 C-56 -66 -118 -14 -118 56 C-118 126 -62 168 0 168 C62 168 118 126 118 56 C118 -14 56 -66 0 -150 Z", "#5BB8F0"), 480, 800, .95 * nay((t - e) / .25)), sv(c, c_(0, 0, 165, "none", 22, "#E5484D") + p_("M-116 -116 L116 116", s="#E5484D", v=24), 480, 810, nay((t - e) / .25)))
    buoc(c, t, [(.05, "ÚP CHAI, BÓP NHẸ"), (b, "CHÀ VÒNG TRÒN"), (d, "LẤY KHĂN LAU")], "#0B4FA8", y=500, co=92)
def S3(c, t):
    z = luc(0, "há") - .15; r = luc(0, "nó") - .1; m = May(c, kf(t, (0, 1.1), (.3, 1), (z, 1), (z + .15, 1.12), (9, 1.16, em)), 480, 1040, 0, lac(t, z, .35, 16)); g = 10 * math.sin(t * 60) if t < r else 0
    with m.lop(1):
        full(c, "#C9D3E6"); soc_nen(c, "#BCC8DE", 100, 0, 140)
        if t < r:
            bong_san(c, 480, 1560, 350, 34); sv(c, r_(-350, -480, 700, 940, "#FFFFFF", 54) + r_(-306, -440, 612, 116, "#D7E3EA", 26, 5) + c_(-230, -382, 34, "#5BB8F0", 6) + c_(-130, -382, 34, "#FFC93C", 6) + c_(0, 70, 290, "#9AA7B4") + c_(0, 70, 234, "#8FD3F2"), 480 + g, 1100, 1, g * .12); c.save(); pa = skia.Path(); pa.addCircle(480 + g, 1170, 230); c.clipPath(pa, True); giay_(c, 480 + g, 1170, .56, 1, "soc", t * 330); bot(c, t, 480, 1280, 230, 16, 1.5); c.restore(); [sv(c, p_("M0 0 q40 -20 0 -44 q-40 -22 0 -46", s=MUC, v=10), 480 + s * 410, 860 + 160 * j, 1, bong=False) for s in (-1, 1) for j in range(3)]
        else:
            o = 0 if t < z else ra((t - z) / .16) * (1 + .18 * math.sin(t * 12)); bong_san(c, 480, 1370, 360, 36); c.save(); c.translate(480, 1120); c.scale(1.16, 1.16)
            sv(c, p_(f"M-330 100 H100 L360 {100+110*o:.0f} L356 {150+120*o:.0f} L90 160 H-330 Q-352 130 -330 100 Z", "#D9DEE6"), bong=True); o > .1 and sv(c, p_(f"M-20 92 L350 60 L350 {108+110*o:.0f} L100 112 Z", "#7A1F2B") + p_(f"M120 100 Q240 {110+60*o:.0f} 340 {100+80*o:.0f} L330 {106+100*o:.0f} L110 112 Z", "#FF7A8A", 6), bong=False)
            c.save(); c.translate(-60, 60); c.rotate(-13 * o); c.translate(60, -60); sv(c, p_(_THAN, "#F4F1E8", 11) + p_("M-330 90 C-346 10 -332 -90 -300 -190 L-240 -206 C-226 -100 -250 0 -240 90 Z", "#19B5C9", 8) + p_("M-140 -150 L-60 -190 M-106 -112 L-22 -160 M-58 -78 L24 -122 M0 -56 L74 -94", s="#19B5C9", v=17) + g_(mat_vat("met" if t < z else "soc", mieng=False) if False else mat_vat("met" if t < z else "soc"), "translate(-60 0) scale(1.2)"), bong=False); c.restore(); c.restore(); t > z and [giot_(c, 800 + 60 * u, 1290 + 260 * u * u, .5) for i in range(2) for u in [(t * 1.2 + i * .5) % 1]]
    dan_nhan(c, t, .1, 480, 500, "BỎ VÔ MÁY GIẶT", mau="#5A4A3A", co=106, den=z); dan_nhan(c, t, z, 480, 500, "HÁ MỎ LUÔN!", mau=DO, co=130)
def giot_(c, x, y, k=1.0, mau="#5BB8F0", mat=None): sv(c, p_("M0 -80 C-30 -34 -64 -6 -64 32 C-64 70 -34 92 0 92 C34 92 64 70 64 32 C64 -6 30 -34 0 -80 Z", mau) + (g_(mat_vat(mat), "translate(0 24) scale(.62)") if mat else ""), x, y, k)
def S4(c, t):
    b = luc(0, "Chất") - .12; n = gio(SC, 0, "nắm", 1) - .1; n2 = gio(SC, 0, "nắm", 2) - .1; e = luc(0, "dắt") - .1; m = May(c, kf(t, (0, 1.32), (.3, 1.2), (9, 1.26, em)), 480, 1230); dx = 700 * em((t - e - .1) / .9) if t > e else 0; j = 14 * abs(math.sin(t * 8))
    with m.lop(1):
        nen_doc(c, "#E3F4FF", "#BFE3FA"); sv(c, r_(-300, 1390, 1700, 800, "#F7F9FC", 0) + "".join(p_(f"M{-300+90*i} 1400 l45 40 l45 -40 M{-300+90*i} 1480 l45 40 l45 -40", s="#D5DEE8", v=8) for i in range(19)) + p_("M-300 1390 H1500", v=10), bong=False); dan(c, dong_nho("Mặt vải giày phóng to, hình minh họa", 26), 480, 1500)
        if t < b:
            sv(c, p_("M-150 0 C-170 -110 -90 -190 10 -190 C120 -190 170 -100 150 0 Z", "#C98A1E") + p_("M-90 -110 Q-50 -160 10 -160", s="#FFE08A", v=16) + g_(mat_vat("gian"), "translate(0 -80) scale(1.2)"), 480, 1390, 1.25); [giot_(c, 480 + s * (120 + 330 * u), 1130 - 90 * math.sin(math.pi * min(1, u * 1.2)) + 230 * u * u, .72, "#5BB8F0", "soc") for i in range(4) for s in ((-1) ** i,) for u in [(t * .9 + i / 4) % 1]]
        else:
            q = nay((t - b) / .3); X = 480 + dx; a1 = em((t - n) / .25); a2 = em((t - n2) / .25); sv(c, p_("M-130 0 C-146 -100 -80 -170 10 -170 C106 -170 146 -90 130 0 Z", "#C98A1E") + g_(mat_vat("soc" if t > n else "gian"), "translate(0 -74) scale(1.1)"), 215 + dx, 1390 - (j if t > e else 0), 1.0); giot_(c, 760 + dx, 1310 - (j if t > e else 0), 1.05, "#5BB8F0", "cuoi")
            sv(c, p_(f"M-90 -150 Q-170 {-150+30*a1:.0f} {-150-40*a1:.0f} {-230+140*a1:.0f} M90 -150 Q170 {-150+30*a2:.0f} {150+60*a2:.0f} {-230+130*a2:.0f}", s=MUC, v=22) + p_("M-44 -40 V0 h-30 M44 -40 V0 h30", s=MUC, v=20) + c_(0, -160, 118, "#19B5C9") + c_(-38, -216, 20, "#C9F5EE", 0) + g_(mat_vat("cuoi"), "translate(0 -156) scale(1.15)"), X, 1390 - j, 1.05 * q)
    dan_nhan(c, t, .1, 480, 500, "DẦU ĐẨY NƯỚC RA", mau="#8A5A14", co=104, den=b); dan_nhan(c, t, b, 480, 500, "CHẤT TẨY BẮT TAY 2 BÊN", mau="#0E7C8C", co=80, den=e); dan_nhan(c, t, e, 480, 500, "DẮT RA NGOÀI!", mau=XANH, co=116)
def S5(c, t):
    b = luc(0, "bỏ") - .12; d = luc(0, "dơ") - .1; m = May(c, kf(t, (0, 1.1), (.3, 1), (9, 1.05, em)), 480, 1000); q = em((t - b) / .4)
    with m.lop(1):
        nen_doc(c, "#FFE27A", "#FFC21E") if t < d else nen_doc(c, "#D9F7E6", "#8FE0B4"); cham_nen(c, "#FFFFFF", 140, 24, t * 20, .5)
        if t < d:
            t > b and sv(c, p_("M-250 -190 Q-250 -330 0 -330 Q250 -330 250 -190 V-120 H-250 Z", "#1C5FB8") + p_("M-70 -326 Q-70 -420 0 -420 Q70 -420 70 -326", s=MUC, v=26), 480, 1190 + 500 * (1 - ra((t - b) / .25))); hang(c, "52d", 480, 960 + 190 * q if t > b else 960, 236 - 60 * q, 3 * math.sin(t * 3)); t > b and sv(c, p_("M-280 -130 H280 V250 Q280 330 200 330 H-200 Q-280 330 -280 250 Z", "#2F7DE0") + r_(-190, 60, 380, 210, "#1C5FB8", 34) + p_("M-190 110 H190", s=VANG, v=10) + g_(mat_vat("cuoi"), "translate(0 -40) scale(1.5)"), 480, 1190 + 500 * (1 - ra((t - b) / .25))); t < b and dan_nhan(c, t, .4, 770, 1000, "100 ML", mau=DO, co=70)
        else:
            for i, (x, y, tt) in enumerate(((260, 830, 0), (680, 1080, .22), (290, 1330, .44))): p = _01((t - d - .12 - tt) / .25); giay_(c, x, y, .56, 1 if p < .6 else 0, "met" if p < .6 else "cuoi", 6 * math.sin(t * 6 + i)); 0 < p < 1 and bot(c, t * 2, x, y, 130, 12, 1.2); p >= 1 and lap_lanh(c, t, ((x + 120, y - 80, 1.0),))
            chai(c, 480 + 330 * math.sin(t * 5), 1080 + 200 * math.cos(t * 3.3), .4, 150 + 20 * math.sin(t * 9))
    dan_nhan(c, t, .1, 480, 500, "CHAI 100 ML", mau="#0B4FA8", co=120, den=b); dan_nhan(c, t, b, 480, 500, "BỎ GỌN BALO", mau="#0B4FA8", co=120, den=d); dan_nhan(c, t, d, 480, 500, "DƠ ĐÂU CHÀ ĐÓ", mau=XANH, co=110)
def S6(c, t):
    b, d = luc(0, "Da") - .12, luc(0, "giày") - .12; m = May(c, kf(t, (0, 1.1), (.3, 1), (9, 1.04, em)), 480, 1000); d = max(d, b + .5)
    with m.lop(1):
        if t < b: nen_doc(c, "#FFF7D6", "#F2DE9A"); bong_san(c, 480, 1370, 330, 34); giay_(c, 480, 1190, 1.15, .49, "buon", 0, 1, 1, "#C79A2A"); sv(c, p_("M-120 40 Q0 260 160 60", s="#E9E2D0", v=30) if False else p_("M-150 0 Q-150 -70 -60 -70 H60 Q150 -70 150 0 Q150 70 60 70 H-60 Q-150 70 -150 0 Z", "#FFFFFF"), 740, 800, 1); chu(c, "10 NĂM", 740, 800, 60, "#8A6A14")
        elif t < d: nen_doc(c, "#FFE0D6", "#FFB8A0"); bong_san(c, 480, 1370, 330, 34); giay_(c, 480, 1190, 1.15, 1, "gian", 0, 1, 1, "#B5763A"); [c.drawLine(230 + 47 * i, 1130 + (i % 3) * 30, 222 + 47 * i, 1154 + (i % 3) * 30, skia.Paint(AntiAlias=True, Color4f=_c4("#7A4A1E"), StrokeWidth=7)) for i in range(11)]; tich_x(c, 760, 860, 1.7 * nay((t - b - .1) / .25), False)
        else: nen_doc(c, "#E6E0FF", "#C3B4F5"); bong_san(c, 480, 1370, 330, 34); sv(c, p_(_THAN, "#F04FB4", 11) + p_("M-330 90 C-346 10 -332 -90 -300 -190 L-240 -206 C-226 -100 -250 0 -240 90 Z", "#5B4FD0", 8) + p_("M-140 -150 L-60 -190 M-106 -112 L-22 -160 M-58 -78 L24 -122 M0 -56 L74 -94", s="#FFFFFF", v=17) + r_(-352, 84, 712, 74, "#FFFFFF", 34, 11) + g_(mat_vat("nghi" if False else "vui"), "translate(10 20) scale(1.25)"), 480, 1190, 1.15); sv(c, c_(0, 0, 92, "none", 16, DO), 146, 1260, 1 + .08 * math.sin(t * 9)); bot(c, t, 146, 1260, 46, 6); chai(c, 200, 960, .36, 190 + 5 * math.sin(t * 12))
    dan_nhan(c, t, .1, 480, 500, "Ố VÀNG LÂU NĂM: KHÓ", mau="#8A6A14", co=86, den=b); dan_nhan(c, t, b, 480, 500, "DA LỘN: NÉ NHA", mau=DO, co=110, den=d); dan_nhan(c, t, d, 480, 500, "THỬ GÓC KHUẤT TRƯỚC", mau="#5B4FD0", co=86)
def vo_giay(c, x, y, k, t, mat="gian", ban="#8A7A4A"): sv(c, p_("M-90 -260 H90 V20 Q90 60 130 90 L230 160 Q280 210 230 260 Q190 300 120 280 L-40 220 Q-96 196 -96 130 Z", ban) + p_("M-90 -200 H90", s="#5A8A4A", v=24) + "".join(f'<ellipse cx="{a}" cy="{b}" rx="{r}" ry="{r*.7:.0f}" fill="#4A3A1E" opacity=".6"/>' for a, b, r in ((-30, 100, 34), (150, 210, 40), (40, 20, 22), (-50, -100, 20))) + g_(mat_vat(mat), "translate(0 -70) scale(1.0)"), x, y, k, 4 * math.sin(t * 5))
def S7(c, t):
    e = SC_LEN[SC]; g = luc(0, "Câu") - .1; h = luc(0, "đôi") - .12; k = luc(1, 0) - .06
    if t >= e - .1: M0(c, 0.0); return
    if t < g:
        m = May(c, kf(t, (0, 1.08), (.3, 1), (9, 1.03, em)), 480, 960)
        with m.lop(1): nen_doc(c, "#FFE27A", "#FFC21E"); tia_xoay(c, t, "#FFF3B0", 480, 930, 16, 14, .9); quang(c, 480, 930, 540, "#FFFFFF", .95); hang(c, "52d", 480, 960, 208, -4 + 2.5 * math.sin(t * 2.2)); giay_(c, 215, 1130, .4, 0, "cuoi", -8); giay_(c, 745, 1130, .4, 0, "cuoi", 8, -1)
        dan_nhan(c, t, .1, 480, 500, "Ở GIỎ HÀNG", mau="#0B4FA8", co=104); gio_goc(c, t); return
    if t < k:
        m = May(c, kf(t, (g, 1.1), (g + .3, 1), (9, 1.06, em)), 480, 1000); san(c, m, t)
        with m.lop(1):
            if t < h: nv(c, "G", 480, 1700, 960, t, "len_phai", mat="cuoi")
            else: quang(c, 480, 1000, 460, "#D7E86A", .7); z = nay((t - h) / .3); vo_giay(c, 270, 1010, 1.15 * z, t); vo_giay(c, 650, 1050, 1.15 * z, t + 1); [sv(c, p_("M0 0 q36 -36 0 -76 q-36 -40 0 -80", s="#A8C030", v=13), 210 + 180 * i, 740 - 40 * ((t * 1.2 + i * .3) % 1), 1, bong=False) for i in range(4)]; [cho(c, 265 + 430 * i, 1480, nay((t - h - .3 - .1 * i) / .25), s, mm) for i, (s, mm) in enumerate((("XÁM?", "#6E7690"), ("RÊU?", "#5A8A4A")))]
        dan_nhan(c, t, g, 480, 500, "CÂU TIẾP THEO!", mau="#0B4FA8", co=108, den=h); dan_nhan(c, t, h, 480, 500, "ĐÔI VỚ NÀY MÀU GÌ?", mau=DO, co=98); return
    m = May(c, kf(t, (k, 1.15), (k + .2, 1), (9, 1.06, em)), 480, 1000, 0, lac(t, k, .3, 14)); san(c, m, t); r = luc(1, "qua") - .1
    with m.lop(1): vo_giay(c, 760, 1180, .85, t); bong_san(c, 350, 1700, 220, 30); nv(c, "T", 350 - 900 * rot_v((t - r - .25) / .45), 1700, 960, t, "la_lang" if t < r else "xoe", mat="soc", nx=.8); [sv(c, p_("M0 0 q36 -36 0 -76 q-36 -40 0 -80", s="#A8C030", v=13), 680 + 90 * i, 900 - 40 * ((t * 1.2 + i * .3) % 1), 1, bong=False) for i in range(3)]
    dan_nhan(c, t, k, 480, 500, "CHO TUI QUA!", mau=DO, co=126)
het([M0, S1, S2, S3, S4, S5, S6, S7])
