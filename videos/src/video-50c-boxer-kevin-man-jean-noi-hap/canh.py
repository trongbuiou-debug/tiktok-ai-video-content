"""Boxer thun lạnh Kevin Man: "Quần jean trong nồi hấp". Bếp bánh bao nóng rực đổi sang bạc hà mát; vải, đùi gà, bánh bao có mặt mũi, không vẽ người mặc đồ lót."""
import os
NGHI = {(0, 1): .1, (0, 'cuoi'): .2, (1, 'cuoi'): .5, (2, 'cuoi'): .3, (3, 'cuoi'): .4, (4, 'cuoi'): .4, (5, 'cuoi'): .35, (6, 'cuoi'): .35, (7, 'cuoi'): .35, (8, 'cuoi'): .75}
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
TEM = ("BOXER THUN LẠNH KEVIN MAN", "50f", "#0F6E72")
CHUYEN.update({1: ("pha", lambda A, B, p: hoi_nuoc(A, B, p), .15, .4), 2: ("tron", 480, 1000, "#8FE3DC"), 3: ("quet", -1), 4: ("pha", lambda A, B, p: xe_doi(A, B, p), .1, .35), 5: ("doc", -1), 6: ("pha", lambda A, B, p: chay_nuoc(A, B, p), .15, .4), 7: ("quet", 1), 8: ("pha", lambda A, B, p: hoi_nuoc(A, B, p), .15, .4)})
def hoi_nuoc(A, B, p):                                                # hơi nước phủ kín rồi tan
    o = (A if p < .5 else B).convert("RGBA"); l = Image.new("RGBA", (270, 480), (255, 255, 255, 0)); d = ImageDraw.Draw(l); k = 1 - abs(2 * p - 1)
    for i in range(26): r = (30 + (i * 37) % 46) * min(1.25, k * 1.7); x, y = (i * 71) % 290 - 10, 480 - ((i * 97) % 500) * min(1, k * 1.5); r > 1 and d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 255))
    if k > .9: d.rectangle([0, 0, 270, 480], fill=(255, 255, 255, 255))
    return Image.alpha_composite(o, l.filter(ImageFilter.GaussianBlur(4)).resize(o.size, Image.BICUBIC)).convert("RGB")
def bep(c, m, t, nong=1):
    with m.lop(.5):
        nen_doc(c, *(("#FF6A3D", "#FFA24A", "#FFD37A") if nong else ("#C9F5EE", "#8FE3DC", "#5CC9C4"))); mm = "#FFFFFF"
        for i in range(9): c.drawLine(i * 150 - 40, 0, i * 150 - 40, 1500, skia.Paint(Color4f=_c4(mm, .22), StrokeWidth=7))
        for i in range(11): c.drawLine(0, i * 150, 1080, i * 150, skia.Paint(Color4f=_c4(mm, .22), StrokeWidth=7))
    with m.lop(1): sv(c, r_(-300, 1500, 1700, 900, "#A3522A" if nong else "#2E8F8C", 0) + r_(-300, 1500, 1700, 46, "#D97B45" if nong else "#8FE3DC", 0), bong=False)
def hoi(c, t, x, y, rong=300, n=7, mo=.75, cao=620):                  # hơi bốc
    for i in range(n):
        u = (t * .55 + i / n) % 1; X = x + rong * math.sin(i * 2.4) + 40 * math.sin(t * 2 + i + u * 5); a = mo * math.sin(math.pi * u); r = 50 + 100 * u
        c.drawCircle(X, y - cao * u, r, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", a * .75), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, .3 * r + 1)))
@lru_cache(None)
def _xung(): return lop_svg(r_(4, 120, 90, 60, "#2B2F45", 26) + r_(766, 120, 90, 60, "#2B2F45", 26) + p_("M70 50 L104 310 Q108 350 150 350 H710 Q752 350 756 310 L790 50 Z", "#9AA7B4") + p_("M126 90 L152 300", s="#E3EAF0", v=26) + p_("M176 96 L186 170", s="#E3EAF0", v=14) + p_("M744 96 L722 300", s="#7C8996", v=16) + r_(44, 14, 772, 58, "#C9D3DC", 28) + p_("M80 34 H560", s="#FFFFFF", v=9), 860, 360)
def xung(c, x, y, k, rot=0.0, t=0.0, mat=None): dan(c, _xung(), x, y, k, rot, neo=(.5, 1)); mat and sv(c, g_(mat_vat(mat, w=20)), x, y - 170 * k, 2.0 * k, rot, bong=False)
def lua(c, x, y, t, n=9):                                          # hàng lửa dưới đáy nồi
    for i in range(n): h = 1 + .28 * math.sin(t * 17 + i * 2.1); sv(c, f'<g transform="scale(1 {h:.2f})">' + p_("M-44 0 C-60 -50 -14 -70 -6 -130 C30 -90 58 -50 44 0 Z", "#FF5A2A", 6) + p_("M-20 0 C-28 -28 -4 -40 0 -66 C16 -40 28 -24 20 0 Z", "#FFD84A", 0) + "</g>", x + (i - (n - 1) / 2) * 74, y, 1, bong=False)
def _jean(): return p_("M-190 -300 H190 L236 330 H44 L6 -40 L-36 330 H-236 Z", "#3E6FB0") + p_("M-190 -300 H190 L196 -224 H-196 Z", "#33609C") + p_("M0 -224 V-60 M-150 -224 Q-130 -150 -196 -140 M150 -224 Q130 -150 196 -140", s="#F2B45A", v=7, them='stroke-dasharray="16 10"') + c_(0, -262, 20, "#E8B24A", 6) + p_("M-226 270 L-44 270 M46 270 L228 270", s="#F2B45A", v=7, them='stroke-dasharray="16 10"')
def jean(c, x, y, k, t, mat="met", rot=0.0, sy=1.0): b = 1 + .025 * math.sin(t * 8); sv(c, f'<g transform="scale({b:.3f} {sy/b:.3f})">{_jean()}<ellipse cx="-112" cy="-66" rx="34" ry="20" fill="#FF6A5A" opacity=".55"/><ellipse cx="112" cy="-66" rx="34" ry="20" fill="#FF6A5A" opacity=".55"/>{g_(mat_vat(mat, vien="#FFFFFF" if mat in ("met", "cuoi") else MUC), "translate(0 -110) scale(1.35)")}</g>', x, y, k, rot)
def bao(c, x, y, k, t, mat="gian", i=0): b = 1 + .05 * math.sin(t * 7 + i * 2); sv(c, f'<g transform="scale({b:.3f} {1/b:.3f})">' + p_("M-130 60 C-150 -40 -70 -110 0 -124 C70 -110 150 -40 130 60 Q120 96 0 96 Q-120 96 -130 60 Z", "#FFF8EA") + p_("M0 -122 Q-20 -90 -60 -76 M0 -122 Q4 -84 0 -62 M0 -122 Q24 -90 62 -74", s="#D9C2A0", v=7) + g_(mat_vat(mat), "translate(0 10) scale(.9)") + "</g>", x, y, k)
def giot(c, x, y, k=1.0, mau="#5BB8F0", mat=None, canh=0.0): sv(c, (p_(f"M-50 10 Q-150 {-40-60*canh:.0f} -140 {30+40*canh:.0f} Q-90 50 -50 30 M50 10 Q150 {-40-60*canh:.0f} 140 {30+40*canh:.0f} Q90 50 50 30", "#FFFFFF", v=7) if canh else "") + p_("M0 -80 C-30 -34 -64 -6 -64 32 C-64 70 -34 92 0 92 C34 92 64 70 64 32 C64 -6 30 -34 0 -80 Z", mau) + (g_(mat_vat(mat), "translate(0 24) scale(.62)") if mat else ""), x, y, k)
def mat_troi(c, x, y, k, t): sv(c, "".join(p_("M0 -170 V-230", s="#FFC93C", v=26, them=f'transform="rotate({30*i+t*40:.0f})"') for i in range(12)) + c_(0, 0, 140, "#FFD84A") + g_(mat_vat("gian"), "scale(1.3)"), x, y, k)
def M0(c, t):
    b = luc(1, 0, 0) - .08; n = luc(0, "jean", 0) - .1
    if t < b:
        m = May(c, kf(t, (0, 1.2), (.45, 1.02, em), (n, 1.03), (n + .16, 1.13), (6, 1.17, em)), 480, 1000, 0, rung_(t, (0, .35, 12), (n, .35, 14))); bep(c, m, t)
        with m.lop(1):
            hoi(c, t, 480, 1200, 330, 7, .55); jean(c, 480 + 8 * math.sin(t * 30), 970 + 12 * math.sin(t * 6), 1.12, t, "met"); [giot(c, 480 + s * (250 + 70 * u), 800 + 420 * u * u, .5) for s in (-1, 1) for q in (0, .5) for u in [(t * 1.2 + q + .2 * s) % 1]]; lua(c, 480, 1600, t); xung(c, 480, 1500, 1.0); [bao(c, x, 1660, 1.0, t, "gian", i) for i, x in enumerate((170, 800))]; hoi(c, t + 3, 480, 1260, 380, 6, .6, 760)
        dan_nhan(c, t, -.3, 480, 500, "HẤP CÁI GÌ VẬY???", mau=DO, co=106, den=n); dan_nhan(c, t, n, 480, 500, "HẤP QUẦN JEAN HẢ?", mau=DO, co=102); return
    u = t - b; g = luc(1, "chạy") - .1; m = May(c, kf(u, (0, 1.12), (.3, 1), (9, 1.05, em)), 480, 1000)
    with m.lop(1):
        nen_doc(c, "#FF8A4A", "#FFD37A"); sv(c, r_(-300, 1420, 1700, 900, "#5A5F6E", 0) + "".join(r_(-400 + 320 * i - (t * 900 % 320 if t > g else 0), 1560, 170, 26, "#FFFFFF", 6, 0) for i in range(7)), bong=False); mat_troi(c, 800, 760, .9, t); nv(c, "T", 330, 1690, 1000, t, "la_lang" if t < g else "xoe", mat="met", nx=.8); jean(c, 740, 1410, .72, t + 1, "met", 6 * math.sin(t * 5)); hoi(c, t, 740, 1250, 120, 5, .8, 330)
        [giot(c, 330 + s * (190 + 80 * q), 900 + 300 * q * q, .4) for s in (-1, 1) for q in [(t * 1.3 + (s > 0) * .5) % 1]]
    dan_nhan(c, t, b + .1, 480, 500, "MỚI CHẠY XE TRƯA VỀ", mau="#2B2F45", co=90)
def S1(c, t):
    d = luc(0, "Boxer") - .12; m = May(c, kf(t, (0, 1.14), (.35, 1), (9, 1.05, em)), 480, 960, 0, rung_(t, (.28, .3, 18)))
    with m.lop(1): nen_doc(c, "#C9F5EE", "#4CC4BE"); tia_xoay(c, t, "#FFFFFF", 480, 940, 16, 14, .5); quang(c, 480, 940, 600, "#FFFFFF", .95); y = kf(t, (0, -1300), (.28, 34, rot_v), (.45, 0, em)); [sv(c, p_("M0 -34 V34 M-30 -17 L30 17 M-30 17 L30 -17", s="#FFFFFF", v=10), (i * 211) % 860 + 60, 620 + (i * 263 + t * 160) % 840, .8 + .1 * (i % 3), t * 60, bong=False) for i in range(9)]; hang(c, "50f", 480, 950 + y, 850, 3 * math.sin(t * 2.2), k=1 + .02 * math.sin(t * 5)); tan_ra(c, t, .28, 480, 950, 18, 440, 780, "#FFFFFF", 22); giay_mau(c, t, .3, 480, 900, 40)
    dan_nhan(c, t, d, 480, 1390, "THUN LẠNH", "Boxer nam Kevin Man", mau="#0F6E72", co=126); anh_shop(c, t, .5, 1516); lap_lanh(c, t, ((150, 680, 1.2), (850, 700, 1.1)))
def rot_v(x): return _01(x) ** 2
def S2(c, t):
    k = luc(0, "kéo") - .1; e = luc(0, "Leo") - .12; m = May(c, kf(t, (0, 1.1), (.3, 1), (9, 1.04, em)), 480, 1000)
    with m.lop(1):
        full(c, "#FFE27A"); cham_nen(c, "#FFD04A", 130, 26, t * 24, .8)
        if t < e:
            g = ra((t - k) / .3) * (.16 * math.sin((t - k) * 7)) if t > k else 0; sx, sy = 1 + .1 * ra((t - k) / .3) + g, 1 + .1 * ra((t - k) / .3) - g; W, H = 210 * sx, 210 * sy; P = f"M{-W:.0f} {-H:.0f} Q0 {-H+40*sy:.0f} {W:.0f} {-H:.0f} Q{W-40*sx:.0f} 0 {W:.0f} {H:.0f} Q0 {H-40*sy:.0f} {-W:.0f} {H:.0f} Q{-W+40*sx:.0f} 0 {-W:.0f} {-H:.0f} Z"
            sv(c, p_(P, "#23262E") + "".join(p_(f"M{-W*.8:.0f} {-H*.7+i*H*.28:.0f} H{W*.8:.0f}", s="#3A3F4B", v=4) for i in range(6)) + g_(mat_vat("cuoi" if t > k else "vui", vien="#FFFFFF"), f"scale({1.7*sx:.2f} {1.7*sy:.2f})"), 480, 1010); lap_lanh(c, t, ((400, 900, .8), (590, 1080, .7))) if t < k else None
            if t > k: [mui_ten(c, 480 + dx * (W + 90), 1010 + dy * (H + 90), DO, 1.0, r) if False else sv(c, p_("M-60 -24 H10 V-62 L80 0 L10 62 V24 H-60 Z", DO), 480 + dx * (W + 96), 1010 + dy * (H + 96), .95, r) for dx, dy, r in ((1, 0, 0), (-1, 0, 180), (0, 1, 90), (0, -1, -90))]
        else: bong_san(c, 480, 1560, 230, 30); nv(c, "T", 480, 1560 - 60 * abs(math.sin(t * 5)), 930, t, "len_phai", mat="cuoi"); [sv(c, p_("M0 0 L90 0", s=MUC, v=14), 480 + s * 330, 1000 + 130 * j, 1, 0 if s > 0 else 180, bong=False) for s in (-1, 1) for j in range(3)]
    dan_nhan(c, t, .1, 480, 500, "TRƠN, MỎNG", mau="#0F6E72", co=116, den=k); dan_nhan(c, t, k, 480, 500, "GIÃN 4 CHIỀU", mau=DO, co=120, den=e); dan_nhan(c, t, e, 480, 500, "LEO XE KHỎI BÓ", mau="#0F6E72", co=108); dan(c, dong_nho("Vải giãn theo mô tả của shop" if t >= e else "Hình minh họa, giãn theo shop ghi", 26), 480, 1505)
def S3(c, t):
    b = luc(0, "Vải") - .12; n = luc(0, "nồi") - .15; m = May(c, kf(t, (0, 1.1), (.3, 1), (b, 1), (b + .15, 1.08), (b + .4, 1), (9, 1.05, em)), 480, 1000)
    with m.lop(1):
        if t < b:
            nen_doc(c, "#D9F7FF", "#8FE3DC"); sv(c, p_("M-200 1330 Q480 1270 1200 1330 V2100 H-200 Z", "#FFD0AE") + p_(" ".join(f"M{-100+130*i} 1250 Q{-35+130*i} 1212 {30+130*i} 1250" for i in range(10)), s="#23262E", v=22), bong=False)
            for i in range(5): u = (t * .6 + i / 5) % 1; giot(c, 150 + 165 * i + 20 * math.sin(t * 3 + i), 1330 - 680 * u, .72 * min(1, (1 - u) * 4), "#5BB8F0", "cuoi" if u > .1 else "vui", .01 + abs(math.sin(t * 16 + i)))
        else:
            nen_doc(c, "#FF8A4A", "#FFC06A"); nap = 14 * abs(math.sin(t * 16)); sv(c, p_("M-330 0 L-290 380 Q-284 420 -240 420 H240 Q284 420 290 380 L330 0 Z", "#8A95A3") + r_(-420, 60, 90, 50, "#5A6478", 20) + r_(330, 60, 90, 50, "#5A6478", 20) + p_("M-270 40 L-240 360", s="#C9D0D8", v=22), 480, 1090)
            [giot(c, 260 + 110 * i, 1260 + 26 * math.sin(t * 9 + i * 2) + 90 * (i % 2), .82, "#5BB8F0", "soc" if i % 2 else "met") for i in range(5)]; sv(c, p_("M-350 0 Q-340 -150 0 -160 Q340 -150 350 0 Z", "#3E6FB0") + p_("M-320 -20 Q-300 -120 0 -130 Q300 -120 320 -20", s="#F2B45A", v=7, them='stroke-dasharray="16 10"') + c_(0, -180, 34, "#E8B24A") + g_(mat_vat("gian"), "translate(0 -76) scale(.95)"), 480, 1092 - nap, 1, 2.4 * math.sin(t * 13)); [hoi(c, t + s, 480 + s * 390, 1090, 40, 4, .8, 260) for s in (-1, 1)]
    dan_nhan(c, t, .1, 480, 500, "MỒ HÔI PHẢI BAY ĐI", mau="#0F6E72", co=94, den=b); dan_nhan(c, t, b, 480, 500, "VẢI DÀY ÔM NƯỚC", mau=DO, co=100, den=n); dan_nhan(c, t, n, 480, 500, "NHƯ NỒI ĐẬY NẮP", mau=DO, co=100); dan(c, dong_nho("Hình minh họa", 26), 480, 1545)
def dui_ga(c, x, y, k, t, mat, lat, do=0.0): sv(c, f'<g transform="scale({lat} 1)">' + r_(-24, 170, 48, 200, "#FFF8EA", 22) + c_(-22, 380, 34, "#FFF8EA") + c_(24, 380, 34, "#FFF8EA") + r_(-20, 330, 42, 40, "#FFF8EA", 8, 0) + p_("M-10 -260 C-150 -260 -190 -90 -160 30 C-140 120 -60 200 0 200 C60 200 140 120 160 30 C190 -90 130 -260 -10 -260 Z", "#E89A4A") + (f'<ellipse cx="130" cy="-20" rx="50" ry="120" fill="#FF3B2F" opacity="{do:.2f}"/>' if do else "") + "</g>" + g_(mat_vat(mat), "translate(0 -60) scale(1.3)"), x, y, k)
def S4(c, t):
    r = luc(0, "rát") - .15; b = luc(0, "Bởi") - .1; g = 24 * math.sin(t * 16); m = May(c, kf(t, (0, 1.1), (.3, 1), (r, 1.02), (r + .15, 1.12), (9, 1.15, em)), 480, 1020, 0, lac(t, r, .35, 14))
    with m.lop(1):
        full(c, "#FFB8A0" if t < b else "#FF8A6A"); soc_nen(c, "#FFA68A" if t < b else "#FF7A58", 100, t * 40, 140); q = ra(t / .3); dui_ga(c, 300 - 400 * (1 - q), 1010 + g, 1.12, t, "vui" if t < r else "soc" if t < b else "met", 1, .0 if t < r else .7); dui_ga(c, 660 + 400 * (1 - q), 1010 - g, 1.12, t, "vui" if t < r else "soc" if t < b else "met", -1, .0 if t < r else .7)
        for i in range(5): u = (t * 1.5 + i / 5) % 1; giot(c, 480 + (-1) ** i * 90 * u, 1000 + 330 * u * u - 160, .4 * (1 - .4 * u))
        t > r and sv(c, p_("M0 -120 L26 -40 L110 -60 L50 0 L110 60 L26 40 L0 120 L-26 40 L-110 60 L-50 0 L-110 -60 L-26 -40 Z", VANG), 480, 960, 1 + .2 * math.sin(t * 22), t * 60)
    dan_nhan(c, t, .1, 480, 500, "ƯỚT MÀ CÒN CỌ", mau="#2B2F45", co=106, den=r); dan_nhan(c, t, r, 480, 500, "RÁT ĐÙI!", mau=DO, co=140); dan(c, dong_nho("Hình minh họa", 26), 480, 1505)
def S5(c, t):
    a, b, d = luc(0, "Coi") - .05, luc(0, "giặt") - .12, luc(0, "mỗi") - .12; m = May(c, kf(t, (0, 1.05), (.3, 1), (9, 1.03)), 480, 960)
    with m.lop(1):
        nen_doc(c, *(("#FFF2C9", "#FFD98A") if t < b else ("#D9F7FF", "#8FD3F2") if t < d else ("#E4F9D9", "#A5E39A"))); cham_nen(c, "#FFFFFF", 140, 24, t * 20, .5)
        if t < b:
            i0 = int(t * 5) % 4; sv(c, r_(110, 640, 740, 680, "#FFFFFF", 40)); [sv(c, r_(150, 680 + 152 * i, 660, 130, "#8FE3DC" if i == i0 else "#F0F4F4", 26, 6)) or chu(c, s, 250, 746 + 152 * i, 74, MUC) or sv(c, "".join(r_(360 + 42 * j, 712 + 152 * i + (0 if j % 2 else 0), 34, 66, ("#F0A03C", "#5BB8F0")[j % 2], 6, 0) for j in range(5 + i)), bong=False) for i, s in enumerate(("L", "XL", "2XL", "3XL"))]; tay_minh(c, 820, 790 + 152 * i0, .62, -50, "chi", "G")
        elif t < d: q = t * 400; bong_san(c, 480, 1440, 330, 36); L_ = anh_that("50f"); sv(c, r_(-310, -400, 620, 800, "#FFFFFF", 50) + r_(-270, -365, 540, 100, "#D7E3EA", 24, 5) + c_(-200, -315, 30, "#5BB8F0", 6) + c_(-110, -315, 30, "#FFC93C", 6) + c_(0, 80, 260, "#C9D0D8") + c_(0, 80, 210, "#8FD3F2"), 480 + 6 * math.sin(t * 50), 1040); c.save(); pa = skia.Path(); pa.addCircle(480, 1120, 204); c.clipPath(pa, True); dan(c, L_, 480, 1120, .33, q); [c.drawCircle(480 + 150 * math.cos(q / 57 + i), 1120 + 150 * math.sin(q / 57 + i), 26 + 8 * (i % 3), skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .85))) for i in range(6)]; c.restore()
        else:
            for i in range(7):
                k = nay((t - d - .06 * i) / .25); x, y = 185 + 195 * (i % 4) if i < 4 else 282 + 195 * (i - 4), 830 if i < 4 else 1120
                if k > 0: sv(c, r_(-88, -120, 176, 250, "#FFFFFF", 24) + r_(-88, -120, 176, 64, DO if i == 6 else "#0F6E72", 24), x, y, k); chu(c, "CN" if i == 6 else f"T{i+2}", x, y - 88 * k, 44, "#FFFFFF", k); hang(c, "50f", x, y + 34, 140 * k, 5 * math.sin(t * 6 + i))
    buoc(c, t, [(a, "COI SỐ ĐO"), (b, "GIẶT TRƯỚC"), (d, "NGÀY THAY 1 CÁI")], "#0F6E72", y=500, co=94)
def S6(c, t):
    b = luc(0, "Vẫn") - .12; m = May(c, kf(t, (0, 1.1), (.3, 1), (b, 1), (b + .15, 1.08), (9, 1.12, em)), 480, 1000, 0, lac(t, b, .25, 12))
    with m.lop(1):
        full(c, "#CDEBFF"); soc_nen(c, "#B7E0FB", 110, 0, 150)
        if t < b: s = luc(0, "shop") - .15; hang(c, "50f", 480, 950, 740, 2 * math.sin(t * 2)); k = kf(t, (s, 2.4), (s + .14, 1, rot_v)) if t > s else 0; k and (sv(c, r_(-300, -86, 600, 172, "#FFF8EA", 26, 16).replace(MUC, DO), 480, 1240, k, -8), chu(c, "THEO SHOP GHI", 480, 1240, 74, DO, k, -8))
        else:
            nv(c, "T", 480, 1500, 880, t, "chi_phai", mat="nghi"); sv(c, p_("M-360 0 L-300 260 Q-290 300 -240 300 H240 Q290 300 300 260 L360 0 Z", "#FF6FB0") + r_(-380, -40, 760, 70, "#FF9CCB", 34), 480, 1330); [c.drawCircle(170 + 70 * i, 1290 + 12 * math.sin(t * 5 + i * 2), 50 + 12 * (i % 3), skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF"))) or c.drawCircle(170 + 70 * i, 1290 + 12 * math.sin(t * 5 + i * 2), 50 + 12 * (i % 3), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color4f=_c4("#9CC9E0"))) for i in range(10)]
    dan_nhan(c, t, .1, 480, 500, "KHÁNG KHUẨN?", mau="#2B2F45", co=116, den=b); dan_nhan(c, t, b, 480, 500, "VẪN PHẢI GIẶT!", mau=DO, co=116)
def S7(c, t):
    b = luc(0, "Trưa") - .12; m = May(c, kf(t, (0, 1.1), (.3, 1), (9, 1.05, em)), 480, 1000)
    with m.lop(1):
        if t < b:
            nen_doc(c, "#D9F7FF", "#8FD3F2"); sv(c, r_(-360, -120, 720, 240, "#FFFFFF", 44) + r_(-320, 60, 640, 34, "#5A6478", 16, 6) + g_(mat_vat("cuoi"), "translate(0 -24) scale(1.2)"), 480, 760, 1, 1.5 * math.sin(t * 9)); [sv(c, p_(f"M{-240+160*i} 0 q30 50 0 100 t0 100", s="#FFFFFF", v=16), 480, 900 + 40 * ((t * 1.6 + i * .3) % 1), 1, bong=False) for i in range(4)]; hang(c, "50f", 480, 1310, 460, 3 * math.sin(t * 3)); chu(c, "≠", 480, 1060, 210, DO, nay((t - .5) / .3))
        else: nen_doc(c, "#FF8A4A", "#FFD37A"); mat_troi(c, 750, 770, 1.0, t); bong_san(c, 400, 1580, 240, 30); nv(c, "G", 400, 1580, 960, t, "gay_co", mat="met", nx=.6); [giot(c, 400 + s * (170 + 90 * u), 900 + 330 * u * u, .5) for s in (-1, 1) for q in (0, .5) for u in [(t * 1.3 + q + .2 * s) % 1]]
    dan_nhan(c, t, .1, 480, 500, "HÔNG PHẢI MÁY LẠNH", mau="#0F6E72", co=92, den=b); dan_nhan(c, t, b, 480, 500, "VẪN ĐỔ MỒ HÔI À", mau=DO, co=102)
def S8(c, t):
    e = SC_LEN[SC]; g = luc(0, "Còn") - .1; k = g + .12; z = e - .62
    if t >= e - .1: M0(c, 0.0); return
    if t < g:
        m = May(c, kf(t, (0, 1.08), (.3, 1), (9, 1.03, em)), 480, 960)
        with m.lop(1): nen_doc(c, "#C9F5EE", "#4CC4BE"); tia_xoay(c, t, "#FFFFFF", 480, 940, 16, 14, .5); quang(c, 480, 940, 600, "#FFFFFF", .9); hang(c, "50f", 480, 960, 740, 3 * math.sin(t * 2.2))
        dan_nhan(c, t, .1, 480, 500, "Ở GIỎ HÀNG", mau="#0F6E72", co=104); gio_goc(c, t); return
    m = May(c, kf(t, (g, 1.12), (g + .3, 1), (9, 1.05, em)), 480, 1020, 0, lac(t, z + .15, .3, 14)); bep(c, m, t, 1 if t > z else 0)
    with m.lop(1):
        hoi(c, t, 480, 1230, 330, 6, .5)
        if t < z: [bao(c, 270 + 210 * i, 1090 + kf(t, (k + .08 * i, -900), (k + .08 * i + .25, 0, rot_v)) - 36 * abs(math.sin(t * 7 + i)), 1.0, t, "cuoi", i) for i in range(3)] if t > k else None
        else: jean(c, 480, 970 + kf(t, (z, -1100), (z + .15, 0, rot_v)), 1.12, t, "met"); [bao(c, x, 1660, 1.0, t, "soc", i) for i, x in enumerate((170, 800))]
        lua(c, 480, 1600, t); xung(c, 480, 1500, 1.0, 1.6 * math.sin(t * 8))
    dan_nhan(c, t, g, 480, 500, "TRẢ CÁI NỒI!", mau="#0F6E72", co=116, den=z); dan_nhan(c, t, z, 480, 500, "NỮA HẢ???", mau=DO, co=140)
het([M0, S1, S2, S3, S4, S5, S6, S7, S8])
