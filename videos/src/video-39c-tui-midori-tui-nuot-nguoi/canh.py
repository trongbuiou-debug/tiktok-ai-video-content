"""Túi Midori: "Chìa khóa dưới đáy biển". Lặn vô đáy túi như lặn biển sâu; đồ nhỏ chìm vì hiệu ứng hạt Brazil; túi mới là tàu ngầm có ngăn hông."""
import os
NGHI = {(3, 'cuoi'): 0.45, (4, 'cuoi'): 0.5, (5, 1): 0.05, (5, 'cuoi'): 0.5, (1, 'cuoi'): 0.8, (2, 'cuoi'): 0.4, (6, 'cuoi'): 0.4, (7, 1): 0.05, (7, 'cuoi'): 0.5, (8, 'cuoi'): 0.8, (0, 1): 0.05, (0, 'cuoi'): 0.25}
exec(open(os.environ.get("DAU_PHIM", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/dau_phim.py"), encoding="utf-8").read())
K = {5: 1, 6: 2, 1: 3, 2: 4, 3: 5, 7: 6, 8: 7, 9: 8}; TEM = ('TÚI TOTE MIDORI', '39', '#2F6FD0')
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

def bong_len(A, B, p):                                                # màn bong bóng dâng lên che rồi mở
    im = (A if p < .5 else B).copy(); m = Image.new("L", (270, 480), 0); d = ImageDraw.Draw(m); rd = random.Random(8); q = 1 - abs(2 * p - 1); hl = []
    for i in range(70): r = rd.uniform(24, 62) * min(1, q * 1.7); x, y = rd.uniform(0, 270), 560 - 700 * p * rd.uniform(.8, 1.3) + rd.uniform(-240, 240); d.ellipse([x - r, y - r, x + r, y + r], fill=235); hl.append((x, y, r))
    if q > .86: d.rectangle([0, 0, 270, 480], fill=255)
    im.paste(Image.new("RGB", im.size, "#BFF0F5"), (0, 0), m.resize(im.size, Image.BILINEAR)); e = ImageDraw.Draw(im); [e.ellipse([4 * (x - r), 4 * (y - r), 4 * (x + r), 4 * (y + r)], outline=(255, 255, 255), width=8) for x, y, r in hl if r > 6]; return im
CU = dict({1: ("pha", lambda A, B, p: lat_trang(A, B, p), .05, .3), 2: ("pha", bong_len, .2, .4), 3: ("pha", lambda A, B, p: xoay_vong(A, B, p), .15, .35), 4: ("quet", 1), 5: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#58C6F2", 1.2, False), .15, .5), 6: ("chui", 420, 1000), 7: ("pha", bong_len, .12, .35), 8: ("pha", lambda A, B, p: cua_cuon(A, B, p), .05, .35), 9: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#BFF0F5", 1), .15, .4)})
# ---------- biển ----------
MAU_BIEN = ((0, "#7FE3E8", "#2FA9C9"), (1, "#2FA9C9", "#1B6FA8"), (2, "#1B6FA8", "#14407A"), (3, "#0F2F63", "#06142F"))
def _tron(a, b, k): A, B = _hex(a), _hex(b); return "#%02X%02X%02X" % tuple(int(A[i] + (B[i] - A[i]) * _01(k)) for i in range(3))
def bien(c, t, sau=0.0, tia_=None):
    i = int(min(2, max(0, sau))); u = _01(sau - i); a, b = _tron(MAU_BIEN[i][1], MAU_BIEN[i + 1][1], u), _tron(MAU_BIEN[i][2], MAU_BIEN[i + 1][2], u)
    c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, 3600), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 1920)], [_c4(a).toColor(), _c4(b).toColor()]))); s = max(0, 1 - sau / 2.2) if tia_ is None else tia_
    if s > 0:
        for k in range(6): x = -100 + 240 * k + 50 * math.sin(t * .8 + k * 1.7); w = 50 + 26 * math.sin(t * 1.1 + k); q = skia.Path(); q.addPoly([skia.Point(x, -300), skia.Point(x + w, -300), skia.Point(x - 260 + 2.4 * w, 1900), skia.Point(x - 420, 1900)], True); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .13 * s)))
def bot(c, t, n=16, seed=1, x0=0, x1=1000, y1=1900, mau="#DDF7FA", cao=1700, v=.28):
    rd = random.Random(seed)
    for i in range(n): u = (t * v * rd.uniform(.7, 1.4) + rd.random()) % 1; x = rd.uniform(x0, x1) + 22 * math.sin(t * 2.4 + i); y = y1 - cao * u; r = rd.uniform(7, 24); c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color4f=_c4(mau, .28))); c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4, Color4f=_c4("#FFFFFF", .85))); c.drawCircle(x - r * .35, y - r * .35, r * .2, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF")))
def dien_tuyet(c, t, n=50):                                           # vụn trôi trong nước sâu
    rd = random.Random(4); [c.drawCircle((rd.uniform(-50, 1130) + 30 * math.sin(t * .6 + i)) , (rd.uniform(0, 1920) + t * 34) % 1920, rd.uniform(2, 6), skia.Paint(AntiAlias=True, Color4f=_c4("#CFEFFF", .4))) for i in range(n)]
@lru_cache(None)
def _chia(): return lop_svg(c_(90, 90, 74, "#FFC93C", 13) + c_(90, 90, 34, "#8A5E14", 9) + p_("M150 72 H400 V108 H372 V150 H336 V108 H304 V138 H270 V108 H150 Z", "#FFC93C", 13) + p_("M44 66 Q60 36 96 36", s="#FFF3C4", v=10), 420, 190)
def chia(c, x, y, k, rot=0, mat=None, t=0):
    dan(c, _chia(), x, y, k, rot)
    if mat: c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); sv(c, "".join(c_(s * 20 - 120, -14, 13, "#FFFFFF", 5) + c_(s * 20 - 118, -12, 5, MUC, 0) for s in (-1, 1)) + p_("M-134 16 q14 -12 28 0", s=MUC, v=6), bong=False); c.restore()
def day_bien(c, y=1500, mau="#C9A86A"):
    sv(c, p_(f"M-900 {y+40} Q-300 {y-60} 200 {y+10} T1100 {y-10} T2000 {y+30} V3400 H-900 Z", mau, 9), bong=False); rd = random.Random(6); [sv(c, c_(0, 0, rd.uniform(5, 13), "#A9864A", 0), rd.uniform(-60, 1140), y + rd.uniform(50, 420), bong=False) for _ in range(26)]
def tho_lan(c, x, y, cao, t, dang="xoe", mat="cuoi", rot=0, nx=0, ong=True):     # Đời đội nồi thủy tinh, mang chân vịt
    c.save(); c.translate(x, y); c.rotate(rot); g = math.sin(t * 6)
    J = nv(c, "T", 0, 0, cao, t, dang, mat=mat, nx=nx, bong=False); hx, hy = J["dau"]; k = cao / 760; r = 232 * k; hy -= 46 * k
    [sv(c, p_("M-34 -26 Q0 -44 34 -26 L74 60 Q0 86 -74 60 Z", "#FFC93C", 9) + p_("M-24 0 L-40 60 M0 0 V70 M24 0 L40 60", s="#D9951C", v=7), s * 62 * k, 6 * k, k, s * -12 + 8 * g * s) for s in (-1, 1)]
    if ong: sv(c, p_(f"M{r*.7:.0f} {-r*.5:.0f} Q{r*1.9:.0f} {-r*1.4 + 30*g:.0f} {r*1.3:.0f} {-r*3.2:.0f}", s=MUC, v=30 * k) + p_(f"M{r*.7:.0f} {-r*.5:.0f} Q{r*1.9:.0f} {-r*1.4 + 30*g:.0f} {r*1.3:.0f} {-r*3.2:.0f}", s="#F2662B", v=16 * k), hx, hy, bong=False)
    c.drawCircle(hx, hy, r, skia.Paint(AntiAlias=True, Color4f=_c4("#CFF3FA", .11))); sv(c, f'<circle r="{r:.0f}" fill="none" stroke="{MUC}" stroke-width="{30*k:.0f}"/><circle r="{r:.0f}" fill="none" stroke="#C9D3DC" stroke-width="{16*k:.0f}"/>' + p_(f"M{-r*.7:.0f} {-r*.3:.0f} Q{-r*.55:.0f} {-r*.72:.0f} {-r*.1:.0f} {-r*.8:.0f}", s="#FFFFFF", v=18 * k), hx, hy, bong=False); c.restore()
def tui_cu(c, x, y, k, t, mieng=0.0, rot=0, mat=True):                # túi cũ một ngăn, phình và quạu
    b = p_("M-150 -250 Q-150 -560 0 -560 Q150 -560 150 -250", s=MUC, v=44) + p_("M-150 -250 Q-150 -560 0 -560 Q150 -560 150 -250", s="#C96F3B", v=28) + p_("M-270 -250 Q0 -290 270 -250 Q330 60 300 230 Q0 290 -300 230 Q-330 60 -270 -250 Z", "#F08A4B", 12) + p_("M-262 -200 Q0 -236 262 -200", s="#C96F3B", v=9, them='stroke-dasharray="22 14"')
    if mat: b += "".join(c_(s * 76, -40, 36, "#FFFFFF", 8) + c_(s * 76 + 8, -34, 14, MUC, 0) + p_(f"M{s*76-44*s} -96 L{s*76+36*s} -82", s=MUC, v=12) for s in (-1, 1)) + p_("M-60 70 Q0 30 60 70", s=MUC, v=13)
    sv(c, b, x, y, k, rot)
def vat_noi(i):                                                        # đồ trong túi: (hình, bán kính)
    return ((p_("M-60 -90 H60 V90 H-60 Z", "#7FC8E8", 8) + r_(-34, -118, 68, 30, "#2F6FD0", 8, 8) + r_(-60, -20, 120, 50, "#FFFFFF", 0, 6), 100), (r_(-86, -62, 172, 124, "#EF6C93", 26, 8) + p_("M-86 -10 H86", s=MUC, v=7) + c_(0, -8, 13, "#FFD43B", 6), 92), (r_(-80, -56, 160, 112, "#FFFFFF", 12, 8) + p_("M-54 -26 H54 M-54 0 H54 M-54 26 H20", s="#8A94A3", v=8), 84), (c_(0, 0, 66, "#8CC152", 8) + p_("M0 -62 q6 -30 30 -34", s=MUC, v=9), 70), (r_(-30, -64, 60, 128, "#6B3FA0", 14, 8) + r_(-30, -64, 60, 44, "#FFC93C", 10, 7), 56))[i]
@lru_cache(None)
def _vat(i): b, r = vat_noi(i); return lop_svg(g_(b, "translate(140 140)"), 280, 280)
def sua(c, x, y, k, t):                                              # sứa khăn giấy
    g = math.sin(t * 4 + x); sv(c, "".join(p_(f"M{q} 40 Q{q+26*math.sin(t*4+q)} 130 {q+14*math.sin(t*3+q)} 220", "none", 22) + p_(f"M{q} 40 Q{q+26*math.sin(t*4+q)} 130 {q+14*math.sin(t*3+q)} 220", s="#F7F5EF", v=12) for q in (-80, -28, 28, 80)) + p_(f"M-140 50 Q{-150-8*g:.0f} -120 0 -126 Q{150+8*g:.0f} -120 140 50 Q106 22 70 50 Q34 22 0 50 Q-34 22 -70 50 Q-106 22 -140 50 Z", "#FFFFFF", 10) + "".join(c_(s * 44, -30, 15, MUC, 0) for s in (-1, 1)) + p_("M-20 0 Q0 18 20 0", s=MUC, v=8) + p_("M-96 -30 Q-86 -80 -40 -96", s="#CFE3EE", v=9), x, y + 18 * g, k)
def luon(c, x, y, k, t):                                             # lươn dây sạc
    P = [(-420 + 60 * i, 60 * math.sin(i * .9 + t * 5)) for i in range(13)]; d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in P); a, b = P[-1]; sv(c, p_(d, s=MUC, v=58) + p_(d, s="#F7F5EF", v=38) + g_(r_(0, -56, 130, 112, "#F7F5EF", 26, 10) + r_(130, -30, 70, 60, "#C9D3DC", 6, 9) + c_(60, -16, 17, "#FFFFFF", 7) + c_(64, -14, 7, MUC, 0) + p_("M40 26 q26 16 56 0", s=MUC, v=8), f"translate({a:.0f} {b:.0f})"), x, y, k)
def hoa_don(c, x, y, k, t):                                          # hóa đơn dài thượt mọc như rong
    n = 10; L = [(x + 40 * math.sin(i * .6 + t * 2.4), y - 74 * i * k) for i in range(n)]; w = 100 * k; d = "M" + " L".join(f"{a-w:.0f} {b:.0f}" for a, b in L) + " L" + " L".join(f"{a+w:.0f} {b:.0f}" for a, b in L[::-1]) + " Z"; sv(c, p_(d, "#FFFDF4", 9))
    for i in range(1, n - 1): a, b = L[i]; sv(c, p_(f"M{a-w*.7:.0f} {b:.0f} H{a+w*.2:.0f} M{a+w*.45:.0f} {b:.0f} H{a+w*.7:.0f}", s="#7A8696", v=8 * k), bong=False) if i != n - 3 else chu(c, "THÁNG 3", a, b, 46 * k, DO)
def thuoc_sau(c, sau, met):                                          # đồng hồ độ sâu bên trái dưới
    sv(c, r_(60, 1330, 300, 110, "#0B1E3F", 26, 8), bong=True); chu(c, f"SÂU {met:.0f} CM", 210, 1385, 48, "#FFD43B")

def S0(c, t):                       # chìa khóa dưới đáy tối om, đèn rọi; cắt: Đời chỉ cái túi, đĩa xước
    b = luc(1, 0, K.get(0, 0)) - .06; z = kf(t, (0, 2.3), (1.7, 1.25, em), (b - .01, 1.2), (b, 1.12), (b + .3, 1.0)); m = May(c, z, 500 if t < b else 540, 1150 if t < b else 960, 2 * math.sin(t * 1.4) if t < b else 0)
    if t < b:
        with m.lop(1): bien(c, t, 3, 0); dien_tuyet(c, t); day_bien(c, 1290, "#3A5A7A"); chum(c, 200, -80, 78, 26, 1500, "#FFF6D0", .5); bong_san(c, 480, 1290, 190, 24); quang(c, 480, 1200, 380, "#FFE07A", .6); chia(c, 480, 1190 + 6 * math.sin(t * 2), .95, -14, "so", t); bot(c, t, 7, 3, 380, 600, 1200, cao=900)
        toi_goc(c, 1)
    else:
        with m.lop(1): full(c, "#FFE3B0"); nen_mau(c, t, "#FFE3B0", "#FFC98A", .5, 480, 900); nv(c, "G", 270, 1590, 800, t, "om", mat="soc", nx=1); tui_cu(c, 290, 1330, .62, t); nv(c, "T", 750, 1590, 820, t, "chi_trai", mat="nghi", nx=-1)
        toi_goc(c, .2)
    dan_nhan(c, t, .35, 480, 520, "ĐÁY BIỂN, 6.000 MÉT?", mau="#14407A", co=74, den=b); dan_nhan(c, t, b + .1, 480, 510, "ĐÁY TÚI!", mau=DO, co=130)
def S1(c, t):                       # miệng túi nhìn từ trên, Đời nhảy ùm vô
    n = luc(0, "lặn") - .1; u = _01((t - n) / .55); m = May(c, kf(t, (0, 1.0), (n + .4, 1.05, em), (9, 1.35, vo)), 480, kf(t, (n + .4, 960), (9, 1060)), 0, lac(t, n + .5, .3, 14))
    with m.lop(1):
        full(c, "#F08A4B"); [sv(c, p_(f"M{-900} {y} H2000", s="#D9743A", v=8, them='stroke-dasharray="40 24"'), bong=False) for y in range(300, 1900, 120)]; sv(c, c_(480, 1080, 440, "#C96F3B", 14, 330) + c_(480, 1090, 386, "#1B6FA8", 10, 276) + c_(480, 1120, 330, "#2FA9C9", 0, 200))
        [sv(c, p_("M-60 0 q30 -22 60 0 t60 0", s="#BFF0F5", v=11), 480 + 170 * math.sin(i * 2.2 + t), 1010 + 60 * i, 1, bong=False) for i in range(4)]
        if t < n + .5: tho_lan(c, 480 + 40 * math.sin(u * 3), 900 - 260 * math.sin(math.pi * min(1, u * 1.1)) + 300 * u * u, 560 * (1 - .5 * u), t, "len_troi", "cuoi" if u > 0 else "vui", 180 * em(u), ong=False)
        else:
            v = t - n - .5; [sv(c, p_("M0 -34 C22 0 26 14 0 26 C-26 14 -22 0 0 -34 Z", "#BFF0F5", 8), 480 + 420 * math.cos(a) * ra(v * 2), 1060 - 560 * abs(math.sin(a)) * ra(v * 2.2) + 900 * v * v, 1.3) for a in [math.pi * (1 + i / 9) for i in range(10)]]; [c.drawOval(skia.Rect.MakeLTRB(480 - r, 1090 - r * .6, 480 + r, 1090 + r * .6), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=14, Color4f=_c4("#FFFFFF", .9))) for r in (330 * _01(v * 2), 330 * _01(v * 2 - .4)) if 0 < r < 325]
    no_sao(c, t, n + .5, 480, 600, "ÙM!", "#2F6FD0", 190); toi_goc(c, .3)
def S2(c, t):                       # một cú lặn liền mạch qua ba tầng
    g2, g3 = luc(0, "hai") - .45, gio(K.get(2, 0), 0, "Tầng", 3) - .2; Y = kf(t, (0, 0), (.5, 120, em), (g2, 200), (g2 + .5, 1500, em), (g3, 1580), (g3 + .5, 2950, em), (9, 3060)); sau = Y / 1100
    bien(c, t, min(3, sau)); dien_tuyet(c, t) if sau > 1 else None
    c.save(); c.translate(0, -Y); [sua(c, x, y, s, t) for x, y, s in ((240, 900, 1.1), (730, 1180, .85), (640, 640, .6))]; luon(c, 480 + 60 * math.sin(t * 2), 2330, .95, t); luon(c, 380 - 60 * math.sin(t * 2), 2700, .6, t + 2); [hoa_don(c, x, 4560, k, t + x) for x, k in ((190, 1.15), (780, 1.0), (500, .8))]; c.restore()
    tho_lan(c, 520 + 60 * math.sin(t * 1.6), 1500 + 20 * math.sin(t * 2.2), 430, t, "xoe", "soc" if sau > .6 else "cuoi", 10 * math.sin(t * 1.3)); bot(c, t, 14, 2)
    for t0, t1, s, mm in ((.1, g2, "TẦNG 1: SỨA KHĂN GIẤY", "#2FA9C9"), (g2 + .3, g3, "TẦNG 2: LƯƠN DÂY SẠC", "#1B6FA8"), (g3 + .3, 9, "TẦNG 3: HÓA ĐƠN THÁNG 3", "#6B3FA0")): dan_nhan(c, t, t0, 480, 510, s, mau=mm, co=66, den=t1)
    thuoc_sau(c, sau, 2 + Y / 90); toi_goc(c, .3 + .25 * min(2, sau))
XEP = [(0, 230, 900, 240, 930), (1, 480, 1300, 480, 860), (2, 700, 960, 640, 1230), (3, 260, 1140, 710, 880), (4, 690, 1290, 470, 1270), (3, 470, 1060, 500, 1060)]
def S3(c, t):                       # cắt đôi cái túi: đi bộ xóc, đồ nhỏ lọt kẽ, đồ bự trồi lên
    b = luc(1, 0) - .06; x_ = luc(1, "xóc") - .1; n = luc(1, "nhỏ") - .1; bu = luc(1, "bự") - .1
    if t < b:
        with May(c, kf(t, (0, 1.12), (b, 1.0, em)), 540, 960).lop(1): bien(c, t, 2.6, 0); dien_tuyet(c, t); day_bien(c, 1420, "#4F7499"); quang(c, 660, 1370, 260, "#FFE07A", .6); chia(c, 660, 1370, .5, -10, "so"); tho_lan(c, 300, 1500, 640, t, "chi_phai", "nghi", nx=1); bot(c, t, 10, 5)
        dan_nhan(c, t, .15, 480, 510, "SAO CỨ CHÌM HOÀI?", mau="#14407A", co=88); toi_goc(c, .7); return
    q = _01((t - x_) / 1.0) if t < 99 else 0; q = em((t - x_ - .1) / 2.2); xo = 0 if t < x_ else 26 * math.sin(t * 24) * (1 if t < bu + .5 else .35); m = May(c, kf(t, (b, 1.1), (b + .25, 1.0)), 540, 960)
    with m.lop(1):
        full(c, "#F7C98A"); sv(c, p_("M-900 1500 H2000", s="#D99A55", v=16), bong=False); c.save(); c.translate(0, -abs(xo)); c.rotate(xo * .12, 480, 1100)
        sv(c, p_("M300 700 Q300 420 480 420 Q660 420 660 700", s=MUC, v=46) + p_("M300 700 Q300 420 480 420 Q660 420 660 700", s="#C96F3B", v=30) + p_("M100 700 H860 L830 1440 Q480 1490 130 1440 Z", "#1B6FA8", 20) + p_("M100 700 H860", s="#F08A4B", v=30) + p_("M100 700 L130 1440 Q480 1490 830 1440 L860 700", s="#F08A4B", v=26))
        for k, (i, x0, y0, x1, y1) in enumerate(XEP): e = em(q * 1.3 - .05 * k); dan(c, _vat(i), x0 + (x1 - x0) * e + 9 * math.sin(t * 21 + k), y0 + (y1 - y0) * e, 1.12, 24 * math.sin(k * 2 + t * 5 * (0 < q < 1)))
        for k, (x0, y0, x1, y1) in enumerate(((330, 780, 300, 1412), (620, 800, 660, 1420), (440, 760, 520, 1424))): e = em(q * 1.6 - .12 * k); xx, yy = x0 + (x1 - x0) * e + 40 * math.sin(e * 9 + k), y0 + (y1 - y0) * e; (quang(c, xx, yy, 130, "#FFE07A", .8), chia(c, xx, yy, .46, -10 + 60 * math.sin(e * 6), "so")) if k == 0 else sv(c, c_(0, 0, 32, "#FFC93C" if k == 1 else "#EF6C93", 8) + c_(0, 0, 14, "#FFE9A8", 0), xx, yy)
        c.restore(); [sv(c, p_("M0 0 q-34 -30 0 -60", s="#A96F40", v=12), 60 if s < 0 else 900, 1200 + 90 * i, s, bong=False) for i in range(3) for s in (-1, 1)] if x_ < t < bu + .5 else None
        if t > n: mui_ten(c, 190, 900, 190, 1290, DO, 22) if t < bu else None
        if t > bu: mui_ten(c, 800, 1320, 800, 900, XANH, 22)
    dan_nhan(c, t, x_, 480, 510, "BÀ ĐI, NÓ XÓC", mau="#C96F3B", co=88, den=n); dan_nhan(c, t, n, 480, 510, "ĐỒ NHỎ LỌT XUỐNG", mau=DO, co=80, den=bu); dan_nhan(c, t, bu, 480, 510, "ĐỒ BỰ LÊN TRÊN", mau=XANH, co=88); toi_goc(c, .2)
def S4(c, t):                       # trước cửa nhà, Nợ nhún nhún, tay trong túi tới vai
    mo = luc(0, "mò") - .1; te = luc(0, "mắc") - .1; m = May(c, kf(t, (0, 1.0), (te, 1.03, em), (te + .2, 1.28), (9, 1.34, em)), kf(t, (te, 540), (te + .2, 470)), kf(t, (te, 960), (te + .2, 1010)))
    with m.lop(1):
        full(c, "#5B4B8A"); sv(c, r_(-900, 1540, 3000, 900, "#3A2F63", 0, 10) + r_(560, 640, 400, 900, "#8A3B1E", 14, 14) + r_(610, 700, 300, 340, "#A9512C", 8, 9) + r_(610, 1090, 300, 380, "#A9512C", 8, 9) + c_(630, 1090, 30, "#FFC93C", 9) + p_("M630 1086 v26", s=MUC, v=10)); quang(c, 760, 560, 300, "#FFE07A", .7); sv(c, c_(760, 560, 40, "#FFF3C4", 8))
        g = math.sin(t * 17) * (1 if t > te else .35); nv(c, "G", 330 + 9 * g, 1590 - 14 * abs(g), 860, t, "om", mat="buon" if t < te else "met", nx=1); tui_cu(c, 350 + 9 * g, 1330 - 14 * abs(g), .66, t, rot=5 * math.sin(t * 13), mat=True)
        [sv(c, p_("M0 -26 C16 0 20 10 0 20 C-20 10 -16 0 0 -26 Z", "#8FD3E8", 7), 330 + s * 210, 900 + 60 * ((t * 1.6 + i * .5) % 1), 1.1) for i, s in enumerate((-1, 1, -.8, .9))] if t > te else None
        if mo - .1 < t < te: k = nay((t - mo) / .3); s = min(300, int(300 * (t - mo) / 1.0)); sv(c, r_(-150, -70, 300, 140, "#16161A", 26, 10), 210, 700, k); chu(c, f"0{s//60}:{s%60:02d}", 210, 700, 104, "#FF5A5A", k)
        if t > te: sv(c, r_(-90, -60, 180, 120, "#2F6FD0", 16, 9) + "".join(c_(q, -20, 15, "#FFFFFF", 0) for q in (-36, 36)) + p_("M-52 40 L-36 4 L-20 40 Z M20 40 V4 H52 V40", "#FFFFFF", 0), 760, 830, nay((t - te) / .3) * .9, 6 * math.sin(t * 9))
    dan_nhan(c, t, mo, 480, 500, "MÒ 5 PHÚT", mau="#6B3FA0", co=110, den=te); dan_nhan(c, t, te, 480, 490, "SẮP XỈU!", mau=DO, co=130); toi_goc(c, .5)
def S5(c, t):                       # túi thật trồi lên như tàu ngầm, có kính tiềm vọng
    n = luc(0, "Túi") - .15; u = nay((t - n) / .5, 1.1) if t > n else 0; m = May(c, kf(t, (0, 1.1), (n, 1.05, em), (n + .4, 1.0), (9, 1.04, em)), 540, 960, 0, lac(t, n + .3, .35, 12)); Y = 1070 + 1100 * (1 - u) + 14 * math.sin(t * 2)
    with m.lop(1):
        full(c, "#FFD98A"); quang(c, 480, 700, 700, "#FFF6D0", .9); [sv(c, c_(0, 0, 90, "#FFFFFF", 0, 46) + c_(90, 14, 70, "#FFFFFF", 0, 38), x + 20 * math.sin(t + x), y, 1, bong=False) for x, y in ((120, 660), (800, 760))]
        if t < n: sv(c, p_("M0 60 V-130 H90", s=MUC, v=62) + p_("M0 60 V-130 H90", s="#F2662B", v=42) + c_(96, -130, 34, "#8FD3E8", 11), 480, 1130 + 260 * (1 - ra(t / .5)), 1.1, 0)
        else: sv(c, p_("M0 60 V-130 H90", s=MUC, v=62) + p_("M0 60 V-130 H90", s="#F2662B", v=42) + c_(96, -130, 34, "#8FD3E8", 11), 700, Y - 84, .8); sv(c, "".join(p_("M0 0 Q30 -90 0 -120 Q-30 -90 0 0 Z", "#FFC93C", 9, them=f'transform="rotate({a})"') for a in (0, 120, 240)) + c_(0, 0, 20, "#C9D3DC", 8), 905, Y + 190, .75, t * 500); hang(c, "39", 460, Y, 860, 2 * math.sin(t * 1.7))
        w = t * 160; sv(c, "M".join([""]) + p_("M" + " L".join(f"{x} {1340 + 26*math.sin((x+w)/80):.0f}" for x in range(-300, 1500, 30)) + " V3000 H-300 Z", "#2FA9C9", 10) + p_("M" + " L".join(f"{x} {1420 + 22*math.sin((x-w)/90):.0f}" for x in range(-300, 1500, 30)) + " V3000 H-300 Z", "#1B6FA8", 0), bong=False) if False else None
        for y, a, mm, op in ((1385, 26, "#2FA9C9", 1), (1470, 22, "#1B6FA8", 1)): q = skia.Path(); q.moveTo(-500, 3000); [q.lineTo(x, y + a * math.sin((x + w * (1 if a > 23 else -1)) / 85)) for x in range(-500, 1700, 26)]; q.lineTo(1700, 3000); q.close(); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4(mm)))
        [sv(c, p_("M0 -34 C22 0 26 14 0 26 C-26 14 -22 0 0 -34 Z", "#BFF0F5", 8), 480 + 480 * math.cos(a) * ra((t - n) * 1.6), 1380 - 420 * abs(math.sin(a)) * ra((t - n) * 2) + 900 * (t - n - .1) ** 2, 1.2) for a in [math.pi * (1 + i / 9) for i in range(10)]] if n < t < n + 1 else None
    dan_nhan(c, t, .08, 480, 500, "ĐỔI TÚI LIỀN!", mau=DO, co=112, den=n); dan_nhan(c, t, n + .2, 480, 480, "TÚI MIDORI", "Vải taslan chần bông", mau="#2F6FD0", co=136); dan(c, dong_nho("Ảnh thật của shop", 28), 480, 1450, em((t - n) / .2)) if t > n else None; toi_goc(c, .2)
def S6(c, t):                       # hai ngăn hông: bình nước một bên, điện thoại một bên
    h1, h2 = luc(0, "bình") - .12, luc(0, "điện") - .12; k_ = luc(0, "khỏi") - .1; m = May(c, kf(t, (0, 1.0), (h1, 1.02, em), (h1 + .2, 1.45), (h2, 1.45), (h2 + .22, 1.45), (k_, 1.45), (k_ + .22, 1.0)), kf(t, (h1, 540), (h1 + .2, 380), (h2, 380), (h2 + .22, 650), (k_, 650), (k_ + .22, 540)), kf(t, (h1, 960), (h1 + .2, 1040), (k_, 1040), (k_ + .22, 960))); X, Y, W = 480, 1040, 900
    f = lambda px, py: (X - W / 2 + px / 700 * W, Y - W / 2 * 639 / 700 + py / 700 * W)
    with m.lop(1):
        bien(c, t, .35); bot(c, t, 14, 9); hang(c, "39", X, Y, W); yb = f(0, 414)[1]
        for t0, px, ve in ((h1, 102, r_(-34, -250, 68, 290, "#7FD6F2", 22, 9) + r_(-24, -292, 48, 46, "#F2662B", 10, 9) + p_("M-14 -210 V-60", s="#FFFFFF", v=10)), (h2, 596, r_(-34, -170, 68, 210, "#2B2F45", 16, 9) + r_(-25, -156, 50, 180, "#FFD43B", 8, 0) + c_(0, -110, 10, "#FFFFFF", 0))):
            if t > t0: a = f(px, 0)[0]; d = -420 * (1 - ra((t - t0) / .35)); c.save(); c.clipRect(skia.Rect.MakeLTRB(a - 90, -400, a + 90, yb)); sv(c, ve, a, yb + d, 1.05, 0); c.restore(); vong_song(c, t, t0 + .3, a, yb + 90, 110, VANG)
        if t > k_: tho_lan(c, 480, 1640, 300, t, "tay_hong", "nghi", 6 * math.sin(t * 3))
    dan_nhan(c, t, .08, 480, 500, "HAI NGĂN HÔNG", mau="#2F6FD0", co=108, den=h1); dan_nhan(c, t, h1, 480, 500, "BÌNH NƯỚC", mau="#F2662B", co=100, den=h2); dan_nhan(c, t, h2, 480, 500, "ĐIỆN THOẠI", mau="#6B3FA0", co=100, den=k_); dan_nhan(c, t, k_, 480, 500, "KHỎI LẶN!", mau=XANH, co=130); toi_goc(c, .2)
def S7(c, t):                       # ba mẹo, mỗi mẹo một khoang tàu
    a, b, d = luc(0, "đồ") - .1, luc(0, "chìa") - .1, luc(0, "nặng") - .35; L = [0, 0]; m = May(c, kf(t, (0, 1.06), (.3, 1.0), (9, 1.02)))
    with m.lop(1):
        if t < b:
            bien(c, t, 1.1); bot(c, t, 10, 4); q = em((t - a - .3) / .7); sv(c, r_(-250, -160, 500, 330, "#EF6C93", 60, 13) + p_("M-230 -100 H230", s=MUC, v=22) + p_("M-230 -100 H230", s="#FFD43B", v=10, them='stroke-dasharray="14 8"') + c_(210, -100, 24, "#FFD43B", 8) + "".join(c_(s * 80, 10, 32, "#FFFFFF", 9) + c_(s * 80, 4, 13, MUC, 0) for s in (-1, 1)) + p_("M-46 76 Q0 116 46 76", s=MUC, v=12), 480, 1220, 1.1 + .06 * math.sin(t * 9) * (0 < q < 1))
            for i, (x, y) in enumerate(((200, 780), (420, 700), (620, 760), (800, 860))): e = em(q * 1.7 - .22 * i); xx, yy, kk = x + (480 - x) * e, y + (1110 - y) * e, 1 - .75 * e; (chia(c, xx, yy, .6 * kk, 20 * math.sin(t * 3)) if i == 0 else sv(c, (c_(0, 0, 46, "#FFC93C", 9) + c_(0, 0, 24, "#FFE9A8", 6), r_(-24, -64, 48, 128, "#6B3FA0", 14, 9) + r_(-24, -64, 48, 46, "#FFC93C", 10, 8), p_("M-60 0 q0 -50 30 -50 q30 0 30 50 q0 50 30 50 q30 0 30 -50", s="#FFFFFF", v=13))[i - 1], xx, yy, kk, 20 * math.sin(t * 3 + i))) if e < .97 else None
        elif t < d:
            u = t - b; bien(c, t, .5); hang(c, "39", 480, 1330, 1250); k = ra(u / .25); g = 16 * math.sin(u * 7) * math.exp(-u * .8); c.save(); c.translate(330, 800); c.rotate(g); sv(c, p_("M0 -30 V120", s=MUC, v=30) + p_("M0 -30 V120", s="#F2662B", v=16) + r_(-34, 110, 68, 60, "#C9D3DC", 26, 11)); chia(c, 0, 290 * k, .85, 90, None); c.restore(); quang(c, 330, 1100, 260, "#FFE07A", .4)
        else:
            u = t - d; full(c, "#FFE3B0"); nv(c, "G", 330, 1600, 900, t, "tay_hong", mat="vui", nx=1); q = ra((u - .1) / .4); sv(c, p_("M420 700 Q560 760 600 860", s=MUC, v=36) + p_("M420 700 Q560 760 600 860", s="#22252E", v=22) + p_("M470 850 H880 L850 1370 H500 Z", "#22252E", 15) + p_("M500 890 H850 L826 1336 H526 Z", "#FFF3D6", 8)); sv(c, r_(-36, -190, 72, 380, "#8A94A3", 12, 10) + c_(0, -120, 13, "#FFFFFF", 0), 800 - 215 * q, 1130, 1, 4); [dan(c, _vat(i), x, y, .56) for i, x, y in ((2, 700, 1240), (3, 790, 1250), (1, 740, 1120))]; mui_ten(c, 800, 960, 640, 960, DO, 20) if u > .15 else None
    dan_nhan(c, t, a, 480, 500, "1. ĐỒ NHỎ: TÚI CON", mau="#EF6C93", co=84, den=b); dan_nhan(c, t, b, 480, 500, "2. CHÌA KHÓA: MÓC QUAI", mau="#F2662B", co=72, den=d); dan_nhan(c, t, d, 480, 500, "3. ĐỒ NẶNG: SÁT LƯNG", mau="#2F6FD0", co=76); toi_goc(c, .2)
def S8(c, t):                       # Đời lao xuống biển với cái túi, Nợ tuýt còi
    b = luc(1, 0) - .06; ch = luc(1, "Chưa") - .1; m = May(c, kf(t, (0, 1.08), (.3, 1.0), (ch - .01, 1.02), (ch, 1.12), (ch + .25, 1.0)), 540, 960, 0, lac(t, b, .3, 12))
    with m.lop(1):
        if t < ch:
            full(c, "#8FE0EA"); sv(c, p_("M-900 1330 Q0 1290 480 1340 T2000 1330 V3400 H-900 Z", "#2FA9C9", 10) + p_("M-900 1480 Q200 1440 480 1500 T2000 1470 V3400 H-900 Z", "#FFE3A0", 10)); u = _01(t / b); tho_lan(c, 690, 1560, 660, t, "len_troi" if t < b else "xoe", "cuoi" if t < b else "soc", -6 + 4 * math.sin(t * 8), ong=False); hang(c, "39", 690, 1390, 400, 6 * math.sin(t * 5)); nv(c, "G", 200, 1600, 640, t, "chi_phai" if t > b else "tay_hong", mat="gian" if t > b else "nghi", nx=1); no_sao(c, t, b, 240, 780, "TUÝT!", DO, 130) if t > b else None
        else:
            u = t - ch; full(c, "#5B6B8A"); mua_roi(c, t, 70); hang(c, "39", 480, 1060, 800, 0); [sv(c, p_("M0 -34 C22 0 26 14 0 26 C-26 14 -22 0 0 -34 Z", "#8FD3E8", 8), x, 1000 + y + 10 * math.sin(t * 5 + x), 1.2 * nay((u - .1 * i) / .3)) for i, (x, y) in enumerate(((300, 40), (650, 0), (500, 180), (380, 230)))]; tich_x(c, 780, 800, 1.7 * nay((u - .3) / .3), False)
    dan_nhan(c, t, .1, 480, 500, "ĐEM ĐI LẶN BIỂN?", mau="#2F6FD0", co=92, den=b); dan_nhan(c, t, b + .1, 480, 500, "ĐI HỌC, ĐI GYM", mau=XANH, co=100, den=ch); dan_nhan(c, t, ch, 480, 500, "CHƯA CHẮC CHỐNG NƯỚC", mau=DO, co=68); toi_goc(c, .25)
def S9(c, t):                       # tàu ngầm túi, rồi chìm xuống đáy túi của người xem, mắt ai mở trong tối
    n = luc(0, "Dưới") - .1; g = luc(0, "gì") - .1; e = SC_LEN[K.get(9, 0)]; z0 = e - .45; q = em((t - z0) / .45)
    if t > z0 + .2: M0(c, 0.0); full(c, "#06142F", 1 - _01((t - z0 - .2) / .2)); quang_cao(c); return
    Y = 2600 * em((t - n) / .9); bien(c, t, min(3, Y / 850)); dien_tuyet(c, t) if Y > 900 else None; c.save(); c.translate(0, -Y); bot(c, t, 12, 7); hang(c, "39", 480, 1000, 820, 3 * math.sin(t * 1.8)); c.restore()
    if Y > 1500:
        c.save(); c.translate(0, 2600 - Y); day_bien(c, 1420, "#1F3A63"); rd = random.Random(3)
        for i, (x, y, s) in enumerate(((200, 1180, 1.1), (480, 1050, 1.5), (760, 1210, 1.0), (330, 860, .7), (690, 880, .8))): k = nay((t - n - .5 - .12 * i) / .25); h = 0 if (t + i * .37) % 1.7 < .1 else 1; [sv(c, c_(0, 0, 40, "#FFE07A", 0, 40 * h + 3) + (c_(5, 4, 15, "#06142F", 0) if h else ""), x + d * 56 * s, y, s * k, bong=False) for d in (-1, 1)]
        c.restore()
    keu_mua(c, t, luc(0, "giỏ") - .1, 430, 1400) if t < n else None; dan_nhan(c, t, n + .5, 480, 500, "ĐÁY TÚI BẠN CÓ GÌ?", mau="#6B3FA0", co=88); quang_cao(c); toi_goc(c, .3 + .5 * min(1, Y / 2600))
# ---------- cảnh mới của bản 'c' ----------
def M0(c, t):                       # cái túi cũ nuốt Đời, chỉ còn hai cẳng giãy; Nợ khoanh tay đứng coi
    n = L0(0, "nuốt") - .1; b = L0(1, 0) - .06; e = SC_LEN[0]; k_ = L0(1, "khóa") - .05; an = abs(math.sin(t * 13)) * (t < b); sau = 120 * em((t - n) / .4) + 60 * em((t - b) / 1.2)
    m = May(c, kf(t, (0, 1.12), (.2, 1.0), (n, 1.04, em), (n + .15, 1.16), (b - .01, 1.18), (b, 1.0), (9, 1.05, em)), kf(t, (0, 540), (b - .01, 540), (b, 540)), 960, 0, rung_(t, (0, .4, 14), (n + .1, .3, 14))); X = 480 if t < b else 600; K_ = 1.32 if t < b else 1.08
    with m.lop(1):
        full(c, "#FFD98A" if t < b else "#BFE6F2"); nen_mau(c, t, "#FFD98A" if t < b else "#BFE6F2", "#F7A35B" if t < b else "#8FD3E8", .8, X, 1100)
        c.save(); q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(-900, -900, 2000, 1250 - 240 * K_ * (1 - .06 * an))); c.clipPath(q); g = math.sin(t * 19); c.translate(X, 560 + sau + 30 * abs(g)); c.rotate(180 + 9 * g); nv(c, "T", 0, 0, 980 * K_ / 1.32, t, "la_lang", mat="soc", bong=False); c.restore()
        c.save(); c.translate(X, 1250); c.scale(1 + .05 * an, 1 - .06 * an); tui_cu(c, 0, 0, K_, t, rot=2 * math.sin(t * 9), mat=False)
        sv(c, "".join(c_(s * 100, -70, 50, "#FFFFFF", 10) + c_(s * 100 + (8 if t < b else -16), -62, 20, MUC, 0) + p_(f"M{s*100-58*s} {-146} L{s*100+48*s} {-124}", s=MUC, v=15) for s in (-1, 1)) + (p_(f"M-150 {60-20*an:.0f} Q0 {30-30*an:.0f} 150 {60-20*an:.0f} Q130 {200+20*an:.0f} 0 {210+20*an:.0f} Q-130 {200+20*an:.0f} -150 {60-20*an:.0f} Z", "#7A2436", 12) + "".join(p_(f"M{x} {52-22*an:.0f} l26 44 l26 -44 Z", "#FFFFFF", 8) for x in (-110, -54, 2, 58)) if t < b else p_("M-90 90 Q0 150 90 80", s=MUC, v=15)), 0, 0, K_ * .86); c.restore()
        if t > b: nv(c, "G", 200, 1620, 820, t, "om", mat="nghi", nx=1)
        if t < b: [sv(c, p_("M0 0 V-90", s=MUC, v=15), 480 + s * (330 + 30 * i), 760 + 110 * i, 1, s * (40 + 20 * i), bong=False) for s in (-1, 1) for i in (0, 1)]
    dan_nhan(c, t, -.3, 480, 480, "CỨU! TÚI NUỐT TUI!", mau=DO, co=94, den=b); dan_nhan(c, t, b + .05, 480, 480, "AI BIỂU TÌM CHÌA KHÓA", mau="#6B3FA0", co=74); no_sao(c, t, k_, 780, 830, "Ợ!", "#F2662B", 130); toi_goc(c, .25)
CM = {1: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#58C6F2", 1.2, False), .15, .45), 2: ("pha", bong_len, .12, .35), 3: ("pha", lambda A, B, p: lat_trang(A, B, p), .05, .3), 4: ("pha", bong_len, .2, .4), 5: ("pha", lambda A, B, p: xoay_vong(A, B, p), .15, .35), 6: ("quet", 1)}
CHUYEN.clear(); CHUYEN.update({v: CU[k] for k, v in K.items() if k in CU and v}); CHUYEN.update(CM); [CHUYEN.pop(k) for k in list(CHUYEN) if CHUYEN[k] is None]
het([M0, S5, S6, S1, S2, S3, S7, S8, S9])
