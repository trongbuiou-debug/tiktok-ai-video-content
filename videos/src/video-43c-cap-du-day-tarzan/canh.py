"""Cáp sạc iPhone bọc dù: "Tarzan đu dây sạc". Rừng rậm, cá sấu chờ dưới suối, dây cũ sờn sắp đứt thì sợi cáp thật thả xuống."""
import os
NGHI = {(0, 'cuoi'): .1, (1, 'cuoi'): .5, (2, 'cuoi'): .3, (3, 'cuoi'): .3, (4, 'cuoi'): .3, (5, 'cuoi'): .35, (6, 'cuoi'): .3, (7, 'cuoi'): .3, (8, 1): .1, (8, 'cuoi'): .35}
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
TEM = ("CÁP SẠC iPHONE BỌC DÙ", "43d", "#1F7A54")
CHUYEN.update({1: ("pha", lambda A, B, p: loe(A, B, p), .1, .2), 2: ("chui", 480, 1000), 3: ("pha", lambda A, B, p: la_quet(A, B, p), .25, .35), 4: ("pha", lambda A, B, p: xe_doi(A, B, p), .05, .4), 5: ("pha", lambda A, B, p: dai_cheo(A, B, p, ("#1F7A54", "#F2C14E", "#E8643C")), .1, .4), 6: ("quet", 1), 7: ("pha", lambda A, B, p: la_quet(A, B, p, 1), .25, .35), 8: ("doc", 1)})
R1, R2, R3, NAU = "#0F3D2E", "#1F7A54", "#5BB46A", "#7A4B2A"
def la_quet(A, B, p, dao=0):                                          # lá chuối quét kín màn hình
    im = (A if p < .5 else B).copy(); d = ImageDraw.Draw(im); q = -700 + 2500 * em(p)
    for i in range(13):
        x = q + (i % 3) * 210 - 420; y = i * 165 - 40; x = 1080 - x if dao else x; m = ["#1F7A54", "#2E9A5E", "#14563F", "#5BB46A"][i % 4]
        d.ellipse([x - 620, y - 130, x + 620, y + 130], fill=_hex(m)[:3], outline=_hex(MUC)[:3], width=8); d.line([(x - 600, y), (x + 600, y)], fill=_hex("#BFE8A8")[:3], width=6)
    return im
@lru_cache(None)
def _la(mau="#2E9A5E", gan="#8FD98A"): return lop_svg(p_("M20 160 C120 20 420 -10 700 120 C480 260 160 300 20 160 Z", mau) + p_("M30 160 C240 130 480 120 680 122", s=gan, v=8) + "".join(p_(f"M{x} 140 L{x+46} {60 if s<0 else 212}", s=gan, v=6) for x in range(130, 600, 80) for s in (-1, 1)), 720, 290)
def rung(c, m, t, troi=0.0, suoi=True):
    with m.lop(.35):
        nen_doc(c, "#BFE8A8", "#7CCB84", "#2E8A5E"); quang(c, 480, 620, 700, "#FFF6C0", .7)
        for i, (x, w) in enumerate(((-120, 90), (160, 60), (420, 100), (700, 70), (960, 110), (1180, 80))): c.drawRect(skia.Rect.MakeXYWH(x - troi * 60, -200, w, 2400), skia.Paint(Color4f=_c4("#4E9A62", .55)))
    with m.lop(.7):
        for i, (x, y, r, k) in enumerate(((-40, 260, 30, 1.0), (1090, 330, 150, 1.0), (-60, 760, -20, .8), (1100, 900, 200, .9), (20, 1180, 10, .9), (1080, 1330, 170, 1))): dan(c, _la("#1F7A54" if i % 2 else "#2E9A5E"), x, y, k, r + 3 * math.sin(t * 1.6 + i))
        [sv(c, p_(f"M{x} -50 Q{x+40*math.sin(t+x)} 300 {x+10} {h}", s="#2F6B3A", v=16) + "".join(c_(x + 8 * math.sin(y), y, 13, "#5BB46A", 5, 9) for y in range(60, int(h), 90)), bong=False) for x, h in ((120, 520), (860, 640), (980, 400))]
def sau(c, x, y, k, t, i=0, lat=1, ngap=1.0):                         # cá sấu há miệng, nhô lên khỏi nước
    g = 16 + 16 * abs(math.sin(t * 5 + i)) * ngap; c.save(); c.translate(x, y); c.scale(k * lat, k)
    ham = lambda s: p_("M0 0 L250 -14 Q300 -10 300 20 Q296 46 250 46 L0 60 Z", "#4E9A3E") + "".join(p_(f"M{q} 46 l14 30 l14 -30 Z", "#FFFFFF", 5) for q in range(60, 270, 40))
    sv(c, g_(p_("M0 -30 L250 -10 Q300 -4 300 24 Q290 44 250 44 L0 50 Z", "#7BC45A") + "".join(p_(f"M{q} -10 l14 -30 l14 30 Z", "#FFFFFF", 5) for q in range(70, 270, 40)), "translate(0 40) rotate(6)") + p_("M10 -40 L240 -30 V60 L10 60 Z", "#C2453F") + g_(ham(1), f"rotate({-g})") + c_(-30, 20, 96, "#5BAA45", 8, 84) + c_(-20, -70, 34, "#5BAA45") + c_(-14, -72, 20, "#FFF6C0", 5) + c_(-8, -72, 7, MUC, 0, 15)); c.restore()
def nuoc(c, t, y=1500):
    c.drawRect(skia.Rect.MakeLTRB(-600, y, 1700, 2600), skia.Paint(Color4f=_c4("#3E9FC4"))); [sv(c, p_("M-700 0 " + "q50 -34 100 0 q50 34 100 0 " * 12, s="#FFFFFF" if j == 0 else "#8FD3E8", v=9), 40 * math.sin(t * 1.5 + j), y + j * 90 + 6, bong=False) for j in range(4)]
def day_cu(c, x0, y0, x1, y1, dut=0.0, w=26, y_so=.55, t=0.0):       # dây sạc cũ: vỏ trắng, chỗ sờn lòi đồng
    x, y = x0 + (x1 - x0) * y_so, y0 + (y1 - y0) * y_so; a = math.degrees(math.atan2(y1 - y0, x1 - x0)) - 90; h = 46 + 40 * dut
    [c.drawLine(*A_, *B_, skia.Paint(AntiAlias=True, StrokeWidth=v, StrokeCap=skia.Paint.kButt_Cap, Color4f=_c4(m))) for A_, B_ in (((x0, y0), (x, y)), ((x, y), (x1, y1))) for v, m in ((w + 14, MUC), (w, "#F2F2EE"))]
    sv(c, r_(-w / 2 - 12, -h, w + 24, 2 * h, "#BFE8A8" if False else "#3A2A20", 6, 0) + "".join(p_(f"M{q} {-h-6} Q{q+9*math.sin(i*3+t*9)} 0 {q*(1-dut*.3)} {h+6}", s="#E8923C" if i % 2 else "#C96F28", v=5) for i, q in enumerate(range(-12, 14, 5) if dut < .6 else (-3, 3))) + p_(f"M{-w/2-9} {-h} l-16 -20 l12 -14 M{w/2+9} {-h} l18 -16 M{-w/2-9} {h} l-18 16 M{w/2+9} {h} l14 22", s="#F2F2EE", v=9), x, y, 1, a)
@lru_cache(None)
def _tay_dieu(cao): q = skia.Surface(8, 8).getCanvas(); k = nv(q, "T", 0, 0, cao, 0, "len_phai", mat="soc", vaiR=150, khuyuR=172, tayR="nam", vaiL=100, khuyuL=150, tayL="xoe", bong=False)["tay"][1]; return k
def dieu(c, t, x, y, cao, goc, mat="soc", dut=0.0, cu=True):         # Đời đu dây bằng một tay, xoay quanh điểm treo phía trên
    c.save(); c.translate(x, -260); c.rotate(goc); c.translate(-x, 260); hx, hy = _tay_dieu(cao); X, Y = x + hx, y + hy
    if cu: day_cu(c, X, -500, X, Y + 210, dut, t=t, y_so=.86 - 130 / (Y + 710))
    nv(c, "T", x, y, cao, t, "len_phai", mat=mat, vaiR=150, khuyuR=172, tayR="nam", vaiL=100 + 16 * math.sin(t * 13), khuyuL=150, tayL="xoe", bong=False); c.restore()

def M0(c, t):
    g = kf(t, (0, -7), (.9, 10, em), (1.9, -7, em), (2.9, 8, em), (4, -5, em)); d = luc(0, "đứt", 0) - .15; dt_ = _01((t - .6) / 2.2); m = May(c, kf(t, (0, 1.18), (.5, 1.04, em), (d, 1.04), (d + .15, 1.16), (6, 1.2)), 500, kf(t, (d, 940), (d + .15, 860)), 0, lac(t, d, .4, 16)); rung(c, m, t)
    with m.lop(1):
        nuoc(c, t, 1530); [sau(c, x, 1530 + 14 * math.sin(t * 3 + i), k, t, i, l) for i, (x, k, l) in enumerate(((150, .95, 1), (830, 1.0, -1)))]; dieu(c, t, 450, 1400, 720, g, "soc", dt_)
        [c.drawCircle(480 + 70 * math.cos(i * 2.1) * u, 560 - 60 * u + 180 * u * u, 7 * (1 - u) + 2, skia.Paint(AntiAlias=True, Color4f=_c4(VANG))) for i in range(9) for u in [(t * 2.2 + i / 9) % 1]]
    with m.lop(1.7): dan(c, _la("#14563F", "#1F7A54"), -60, 1700, 1.3, -24); dan(c, _la("#14563F", "#1F7A54"), 1130, 1760, 1.3, 204)
    dan_nhan(c, t, -.3, 480, 500, "DÂY SẠC SẮP ĐỨT!", mau=DO, co=100, den=luc(0, "Cứu", 0) - .1); dan_nhan(c, t, luc(0, "Cứu", 0) - .1, 480, 500, "CỨU TUI!!!", mau=DO, co=130); toi_goc(c, .5)
def S1(c, t):
    k = luc(0, "Cáp") - .12; m = May(c, kf(t, (0, 1.12), (.3, 1), (9, 1.05, em)), 480, 960, 0, rung_(t, (.22, .35, 20))); 
    with m.lop(1):
        nen_doc(c, "#F7F3C8", "#A8E08F"); tia_xoay(c, t, "#FFFFFF", 480, 900, 14, 14, .55); quang(c, 480, 900, 620, "#FFFFFF", .8); y = kf(t, (0, -1200), (.24, 60, rot_v), (.42, -26), (.6, 0, em)); g = 3 * math.exp(-t * 1.5) * math.sin(t * 9)
        c.save(); c.rotate(g + .8 * math.sin(t * 2), 480, 300); hang(c, "43", 520, 350 + y, 750, 0, neo=(.5, 0)); c.restore(); tan_ra(c, t, .22, 480, 1000, 16, 420, 760, VANG, 22)
        [dan(c, _la("#1F7A54" if i % 2 else "#2E9A5E"), x, yy, 1.0, r + 3 * math.sin(t * 2 + i)) for i, (x, yy, r) in enumerate(((60, 330, 12), (920, 330, 168), (480, 270, 4)))]
        giay_mau(c, t, .25, 480, 900, 40)
    dan_nhan(c, t, k, 480, 1395, "BỌC DÙ, 20W", "Cáp sạc iPhone", mau=DO, co=104); anh_shop(c, t, .5, 1512); lap_lanh(c, t, ((180, 760, 1), (800, 620, 1.2), (700, 1150, .9)))
def rot_v(x): return _01(x) ** 2
def ong_du(c, x, w, y0, y1, mau="#8FE0B4", dam="#4FB98A", lech=0.0):       # đoạn dây bọc dù phóng to: vân đan chéo
    c.save(); p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y0, x + w / 2, y1), 30, 30); c.drawPath(p, skia.Paint(AntiAlias=True, Color4f=_c4(mau))); c.save(); c.clipPath(p, doAntiAlias=True)
    for i in range(int((y1 - y0 + w) / 62) + 3):
        yy = y0 - w + i * 62 + lech % 62
        for s, mm in ((1, dam), (-1, "#FFFFFF")): c.drawLine(x - w / 2, yy if s > 0 else yy + w, x + w / 2, yy + w if s > 0 else yy, skia.Paint(AntiAlias=True, StrokeWidth=17, Color4f=_c4(mm, .95 if s > 0 else .7)))
    c.drawRect(skia.Rect.MakeLTRB(x - w / 2, y0, x + w / 2, y1), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(x - w / 2, 0), skia.Point(x + w / 2, 0)], [0x66103020, 0x00FFFFFF, 0x33FFFFFF, 0x00FFFFFF, 0x77103020], [0, .25, .4, .6, 1]))); c.restore(); c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=9, Color4f=_c4(MUC))); c.restore()
def S2(c, t):
    b = luc(0, "bụng") - .25; u = _01((t - b) / .3); m = May(c, kf(t, (0, 1.08), (.4, 1), (b, 1.02, em), (b + .25, 1.08), (9, 1.12, em)), 480, 960)
    if t < b:
        rung(c, m, t)
        with m.lop(1):
            ong_du(c, 480, 300, -300, 2300, lech=t * 70); q = t * 1.7; nv(c, "T", 480, 1420 - 26 * abs(math.sin(q * 3)), 760, t, "len_troi", mat="cuoi", vaiL=120 + 14 * math.sin(q * 6), vaiR=120 - 14 * math.sin(q * 6), bong=False)
        dan_nhan(c, t, luc(0, "dù") - .1, 480, 500, "VỎ DÙ ĐAN CHÉO", mau=R2, co=96); return
    with m.lop(1):
        full(c, "#14563F"); tia_xoay(c, t, "#1F7A54", 480, 1000, 16, 8); k = nay(u); c.save(); c.translate(480, 1010); c.scale(k * .96, k * .96); c.rotate(4 * math.sin(t))
        sv(c, c_(0, 0, 370, "#8FE0B4") + "".join(p_(f"M{330*math.cos(g):.0f} {330*math.sin(g):.0f} L{366*math.cos(g+.12):.0f} {366*math.sin(g+.12):.0f}", s="#4FB98A", v=12) for g in [6.283 * i / 40 for i in range(40)]) + c_(0, 0, 316, "#F6F4EA") + c_(0, 0, 268, "#DDE6EA"))
        for i in range(5):
            g = 6.283 * i / 5 - 1.57; kk = nay((t - b - .25 - .13 * i) / .25); mm = ("#F0525A", "#3F7FE0", "#FFC93C", "#2FB55A", "#F2F2EE")[i]
            if kk > 0: sv(c, c_(0, 0, 80, mm) + "".join(c_(34 * math.cos(q) * (r > 0), 34 * math.sin(q) * (r > 0), 15, "#E8923C", 4) for r, q in [(0, 0)] + [(1, 1.047 * z) for z in range(6)]), 158 * math.cos(g), 158 * math.sin(g), kk, bong=False); chu(c, str(i + 1), 158 * math.cos(g) * 1.0, 158 * math.sin(g) - 58, 46, MUC, kk)
        c.restore()
    dan_nhan(c, t, luc(0, "ghi") - .1, 480, 500, "5 LÕI BÊN TRONG", "Theo shop ghi", mau=VANG, chu=MUC, co=96); dan(c, dong_nho("Hình minh họa ruột dây", 26), 480, 1450)
def S3(c, t):
    m = May(c, kf(t, (0, 1.12), (.35, 1), (9, 1.05, em)), 480, 960, 0, lac(t, luc(0, "lòi") - .1, .3, 14)); L = [luc(0, "băng") - .75 + .32 * i for i in range(3)]; l = luc(0, "lòi") - .1
    with m.lop(1):
        nen_doc(c, "#F6D9A8", "#E3A868"); soc_nen(c, "#EBC188", 90, 0, 60, .5); ban_go(c, 1330)
        c.save(); c.translate(500, 1010); c.rotate(-20 + (3 * math.sin(t * 40) * tat(t, l, .5)))
        sv(c, r_(-520, -34, 420, 68, "#F2F2EE", 30) + r_(60, -34, 660, 68, "#F2F2EE", 30) + r_(-330, -78, 240, 156, "#FFFFFF", 34) + r_(-430, -44, 104, 88, "#C9D0D8", 14) + "".join(r_(-420 + i * 22, -26, 12, 52, "#E8A23C", 3, 0) for i in range(4)) + r_(-110, -26, 190, 52, "#3A2A20", 6, 0) + "".join(p_(f"M-110 {q} Q-20 {q+(30 if t>l else 10)*math.sin(i*2+t*7):.0f} 80 {q}", s="#E8923C" if i % 2 else "#C96F28", v=7) for i, q in enumerate(range(-20, 24, 9))) + g_(mat_vat("met" if t < l else "soc"), "translate(-210 -10) rotate(20) scale(.9)"))
        for i, t0 in enumerate(L):
            kk = nay((t - t0) / .22); 
            if kk > 0: sv(c, p_("M-62 -56 L58 -64 L66 60 L-54 66 Z", ("#3E9FC4", "#F0525A", "#8A6BBE")[i]) + p_("M-40 -40 L44 -46", s="#FFFFFF", v=6), -56 + i * 52 + (0 if t < l else (i - 1) * 60), (0 if t < l else -40 * _01((t - l) / .1)), kk, -8 + 10 * i + (0 if t < l else 24 * (i - 1)), bong=False)
        c.restore(); nv(c, "T", 780, 1700, 760, t, "gay_co", mat="buon" if t < l else "soc", nx=-1.4)
    dan_nhan(c, t, .1, 480, 500, "DÂY CŨ CỦA TUI", mau="#8A5A2A", co=92, den=l); no_sao(c, t, l, 430, 640, "LÒI RUỘT!", DO, 190)
def S4(c, t):
    a, b, d, e = luc(0, "cổ") - .15, luc(0, "cứng") - .15, luc(0, "mềm") - .15, luc(0, "gập") - .1; m = May(c, kf(t, (0, 1.0), (a, 1.0), (a + .2, 1.12), (b - .1, 1.12), (b + .2, 1.0), (e, 1.02), (e + .25, 1.14), (9, 1.2, em)), 480, kf(t, (0, 960), (a, 960), (a + .2, 940), (9, 940)))
    with m.lop(1):
        full(c, "#F7F3C8"); cham_nen(c, "#EDE3A0", 120, 18); g = 34 * math.sin(t * 7) if t > e else 12 * math.sin(t * 2.4)
        if t > a: quang(c, 480, 1040, 230 + 40 * math.sin(t * 9), DO, .75)
        P = f"M480 1020 Q480 1130 {480+g*3.2:.0f} 1210 T{480+g*5:.0f} 1900"; sv(c, p_(P, s=MUC, v=84) + p_(P, s="#F2F2EE", v=66)); sv(c, r_(-92, -300, 184, 300, "#FFFFFF", 36) + r_(-56, -420, 112, 126, "#C9D0D8", 16) + "".join(r_(-42 + i * 23, -396, 13, 70, "#E8A23C", 3, 0) for i in range(4)) + r_(-52, -8, 104, 70, "#E4E4DE", 18) + g_(mat_vat("vui" if t < a else "soc", noi=0), "translate(0 -170)"), 480, 1020, 1, g * .12)
        if t > e: sv(c, "".join(p_(f"M{x} {y} l{dx} {dy}", s=DO, v=11) for x, y, dx, dy in ((330, 990, -60, -30), (320, 1070, -70, 10), (630, 990, 60, -30), (640, 1070, 70, 10))), bong=False)
    dan_nhan(c, t, a, 480, 500, "ĐỨT Ở CÁI CỔ", mau=DO, co=104, den=b); dan_nhan(c, t, b, 740, 860, "CỨNG", mau=CHAM if "CHAM" in globals() else "#3F7FE0", co=80); dan_nhan(c, t, d, 250, 1320, "MỀM", mau=R3, co=80); dan_nhan(c, t, e, 480, 500, "GẬP HOÀI 1 CHỖ", mau=DO, co=98); dan(c, dong_nho("Hình minh họa", 26), 480, 1480)
def dau_cap(c, x, y, k, rot, ten="43d"): hang(c, ten, x, y, 400, rot, k=k, neo=(.12, .92))
def S5(c, t):
    a, b, d = luc(0, "nắm") - .12, luc(0, "cuốn") - .12, luc(0, "đừng") - .1; m = May(c, kf(t, (0, 1.06), (.3, 1), (9, 1.03, em)), 480, 960); i = 0 if t < b else 1 if t < d else 2
    with m.lop(1):
        full(c, ("#DDF3D2", "#FFF0C2", "#FFD9CF")[i]); soc_nen(c, ("#CBE9BD", "#FFE6A3", "#FFC9BB")[i], 100, t * 30, 200)
        if i == 0:
            q = em((t - a - .45) / .35); sv(c, r_(-190, -420, 380, 560, "#2B2F45", 60) + r_(-164, -394, 328, 500, "#BFE8C8", 40, 4) + g_(mat_vat("cuoi"), "translate(0 -160) scale(1.7)") + r_(-46, 118, 92, 22, "#11131F", 8, 0), 480, 1000); hang(c, "43d", 300, 930 + 120 * q, 520, 0, neo=(0, 1)) if False else None
            c.save(); c.translate(480, 1160 + 130 * q); sv(c, r_(-34, -40, 68, 80, "#C9D0D8", 10) + "".join(r_(-26 + j * 15, -28, 8, 40, "#E8A23C", 2, 0) for j in range(4)) + r_(-62, 34, 124, 190, "#FFFFFF", 26) + r_(-36, 218, 72, 56, "#D7E8DE", 14)); ong_du(c, 0, 58, 266, 900); c.restore(); tay_minh(c, 640, 1300 + 130 * q, 1.55, -78, "nam", "G")
        elif i == 1:
            q = _01((t - b) / .7); [sv(c, p_(f"M{480+r} 960 A{r} {r*.86} 0 1 0 {480+r-1} 965", s=MUC, v=52, them=f'stroke-dasharray="{6.3*r*q:.0f} 9999"') + p_(f"M{480+r} 960 A{r} {r*.86} 0 1 0 {480+r-1} 965", s="#8FE0B4", v=36, them=f'stroke-dasharray="{6.3*r*q:.0f} 9999"') + p_(f"M{480+r} 960 A{r} {r*.86} 0 1 0 {480+r-1} 965", s="#FFFFFF", v=30, them=f'stroke-dasharray="7 24"') , 0, 0) for r in (300, 245, 190) if q > 0]; tich_x(c, 480, 960, 1.3 * nay((t - b - .6) / .25), True) if t > b + .6 else None; tay_minh(c, 760, 1260, 1.6, -30, "xoe", "G")
        else:
            P = "M250 1330 L470 900 L720 1330"; q = nay((t - d) / .3); sv(c, p_(P, s=MUC, v=84) + p_(P, s="#8FE0B4", v=66) + p_(P, s="#FFFFFF", v=60, them='stroke-dasharray="8 26"') + r_(400, 760, 140, 170, "#FFFFFF", 30) + r_(430, 680, 80, 86, "#C9D0D8", 12)); quang(c, 470, 920, 150, DO, .6); tich_x(c, 720, 860, 1.7 * q, False)
    buoc(c, t, [(a, "NẮM ĐẦU TRẮNG"), (b, "CUỐN LỎNG"), (d, "ĐỪNG GẬP CỔ")], R2, co=96)
def S6(c, t):
    a = luc(0, "Muốn") - .1; m = May(c, kf(t, (0, 1.06), (.3, 1), (9, 1.03, em)), 480, 960)
    with m.lop(1):
        nen_doc(c, "#CDE9F5", "#8FC9E8") if t < a else nen_doc(c, "#FFE9A8", "#F5B95A"); cham_nen(c, "#FFFFFF", 150, 20, t * 20, .5)
        if t < a:
            sv(c, r_(-240, -560, 480, 640, "#F4F6F8", 80) + r_(-210, -530, 420, 580, "#DDEBF2", 60, 4) + g_(mat_vat("cuoi"), "translate(0 -260) scale(2)") + r_(-56, 56, 112, 26, "#11131F", 10, 0), 480, 1040); y = kf(t, (.1, 420), (.55, 0)); c.save(); c.translate(480, 1100 + y); sv(c, r_(-40, -10, 80, 60, "#C9D0D8", 10) + r_(-74, 44, 148, 210, "#FFFFFF", 30) + r_(-42, 246, 84, 60, "#D7E8DE", 14)); ong_du(c, 0, 66, 300, 1000); c.restore()
            tan_ra(c, t, .5, 480, 1120, 12, 120, 330, VANG, 16)
        else:
            k = nay((t - a) / .3); sv(c, r_(-250, -330, 500, 520, "#FFFFFF", 80) + r_(-120, -470, 50, 150, "#C9D0D8", 10) + r_(70, -470, 50, 150, "#C9D0D8", 10) + r_(-70, 92, 140, 46, MUC, 23, 0) + r_(-44, 108, 88, 14, "#C9D0D8", 7, 0) + g_(mat_vat("vui"), "translate(0 -90) scale(2)"), 480, 1040, k); chu(c, "20W", 480, 1000, 0 or 60, "#8A95A3", k) if False else None; sv(c, p_("M0 -20 C-10 60 -10 60 -4 130", s=DO, v=16) + p_("M0 0 L-34 46 M0 0 L34 46", s=DO, v=16), 480, 1200, 1, 0); dan(c, nhan("CỔNG TYPE-C", "", R2, "#FFFFFF", 66, 0), 480, 1400, k)
    dan_nhan(c, t, .1, 480, 500, "CỔNG LIGHTNING", "iPhone 14 trở về trước", mau="#2F6FC4", co=92, den=a); dan_nhan(c, t, a, 480, 500, "CỦ SẠC CỔNG C", "Mới sạc nhanh được", mau=DO, co=96)
def S7(c, t):
    b = luc(0, "hai") - .12; m = May(c, kf(t, (0, 1.0), (b, 1.0), (b + .25, 1.06), (9, 1.09, em)), 480, kf(t, (0, 900), (b, 900), (b + .25, 1080)))
    with m.lop(1):
        full(c, "#CFE9DC"); c.drawRect(skia.Rect.MakeLTRB(-600, 1010, 1700, 2600), skia.Paint(Color4f=_c4("#2B3566"))); [c.drawCircle(120 * i - 60, 1080 + 70 * (i % 3), 5, skia.Paint(Color4f=_c4("#FFF6C0"))) for i in range(10)]
        # trên: bàn làm việc, dây 1 mét
        sv(c, r_(-60, 900, 1100, 40, "#C98B57", 8)); dan(c, dien_thoai("#BFE8C8", g_(mat_vat("cuoi"), "translate(123 220)")), 720, 740, .72); sv(c, r_(110, 640, 130, 130, "#FFFFFF", 20) + r_(150, 676, 12, 34, MUC, 4, 0) + r_(186, 676, 12, 34, MUC, 4, 0)); q = _01(t / .5); P = "M175 740 C190 900 420 860 520 880 S720 930 720 884"; [sv(c, p_(P, s=s, v=v), bong=False) for s, v in ((MUC, 30), ("#F2C2A8", 18))]
        dan(c, nhan("1 MÉT", "Để bàn", R2, "#FFFFFF", 78), 400, 730, nay((t - .15) / .3))
        # dưới: giường ngủ, dây 2 mét
        if t > b - .3:
            sv(c, r_(300, 1370, 760, 110, "#F7E3C8", 30) + r_(280, 1450, 800, 60, "#A96F40", 14) + r_(860, 1290, 190, 100, "#FFFFFF", 40)); q = _01((t - b) / .6); P = "M90 1240 C90 1460 240 1430 250 1330 S420 1240 480 1262"; dau_nam(c, 930, 1330, .62, 6, "cuoi", 0, noi_muc("T", GT), quay=0) if False else None
            c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, 1080, 1470)); nv(c, "T", 720, 1700, 640, t, "gay_co", mat="cuoi", nx=-1, bong=False); c.restore(); sv(c, p_("M380 1400 Q700 1330 1040 1400 V1540 H380 Z", "#F0525A") + "".join(c_(x, 1450 + 20 * (x % 3), 16, "#FFD9CF", 0) for x in range(430, 1030, 90))); dan(c, dien_thoai("#BFE8C8", g_(mat_vat("cuoi"), "translate(123 220)")), 470, 1270, .42, -10); sv(c, r_(30, 1130, 120, 120, "#FFFFFF", 20) + r_(66, 1162, 12, 34, MUC, 4, 0) + r_(98, 1162, 12, 34, MUC, 4, 0)); [sv(c, p_(P, s=s, v=v), bong=False) for s, v in ((MUC, 28), ("#B9B4F0", 17))]
            dan(c, nhan("2 MÉT", "Nằm giường", "#8A6BBE", "#FFFFFF", 78), 300, 1110, nay((t - b) / .3))
def S8(c, t):
    n = luc(0, "Mà") - .1; k = luc(1, 0) - .05; e = SC_LEN[SC]
    if t >= k: M0(c, max(0.0, min(.0, t - e))) if t > e - .12 else M0_lai(c, t - k); return
    m = May(c, kf(t, (0, 1.1), (.3, 1), (9, 1.03, em)), 480, 960)
    with m.lop(1):
        nen_doc(c, "#F7F3C8", "#A8E08F"); tia_xoay(c, t, "#FFFFFF", 480, 900, 14, 14, .55); hang(c, "43", 500, 480, 640, 1.2 * math.sin(t * 2), neo=(.5, 0)); [dan(c, _la("#1F7A54" if i % 2 else "#2E9A5E"), x, yy, .9, r + 3 * math.sin(t * 2 + i)) for i, (x, yy, r) in enumerate(((60, 420, 12), (920, 420, 168)))]
        if t > n: nv(c, "G", 760, 1640, 640, t, "chi_trai", mat="gian", nx=-1)
    dan_nhan(c, t, .1, 480, 500, "Ở GIỎ HÀNG", mau=DO, co=100, den=n); dan_nhan(c, t, n, 480, 500, "ĐỪNG ĐU THIỆT!", mau=DO, co=96); gio_goc(c, t)
def M0_lai(c, u):                                                     # Đời lao ngang vô khung rồi về đúng thế đu lúc đầu
    m = May(c, 1.18, 500, 940); rung(c, m, 0 * u)
    with m.lop(1): nuoc(c, u, 1530); [sau(c, x, 1530 + 14 * math.sin(i), .95 + .05 * i, 0, i, l) for i, (x, l) in enumerate(((150, 1), (830, -1)))]; dieu(c, u, 450, 1400, 720, kf(u, (0, -52), (.55, 12), (1.0, -7, em)), "soc", .0)
    toi_goc(c, .5); dan_nhan(c, u, .1, 480, 500, "TRỄ RỒI!!!", mau=DO, co=120, den=.95)
het([M0, S1, S2, S3, S4, S5, S6, S7, S8])
