"""Tai nghe chụp tai: "Đám cỏ trong tai". Truyện tranh thiếu nhi, đồng cỏ xanh non nằm trong cái hang tai màu hồng. Cỏ là tế bào lông, nhạc lớn là đàn trâu, đệm tai là hàng rào."""
import os
NGHI = {(3, 'cuoi'): 0.45, (4, 'cuoi'): 0.4, (5, 'cuoi'): 0.5, (2, 'cuoi'): 0.4, (6, 'cuoi'): 0.6, (7, 1): 0.02, (7, 'cuoi'): 0.5, (8, 'cuoi'): 0.8, (0, 'cuoi'): 0.15, (1, 'cuoi'): 1.1}
exec(open(os.environ.get("DAU_PHIM", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/dau_phim.py"), encoding="utf-8").read())
K = {6: 2, 0: 3, 1: 4, 4: 5, 7: 6, 8: 7, 9: 8}; TEM = ('TAI NGHE CHỤP TAI', '40', '#B8690A')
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

def song_am(A, B, p):                                                 # sóng âm loang tròn, mở cảnh sau theo vành rung
    a = np.arange(0, 6.284, .05); o = A.copy(); m = Image.new("L", A.size, 0); d = ImageDraw.Draw(m); v = Image.new("L", A.size, 0); dv = ImageDraw.Draw(v)
    def vong(R, bien): return [(480 + (R + bien * math.sin(x * 14 + p * 30)) * math.cos(x), 1000 + (R + bien * math.sin(x * 14 + p * 30)) * math.sin(x)) for x in a]
    R = 1500 * em(p); d.polygon(vong(R, 26), fill=255); [dv.line(vong(R + g, 26) + vong(R + g, 26)[:1], fill=255, width=22) for g in (0, 90, 180)]; o.paste(B, (0, 0), m); o.paste(Image.new("RGB", A.size, "#FFFFFF"), (0, 0), v) if p < .96 else None; return o
CU = dict({1: ("chui", 480, 900), 2: ("pha", song_am, .1, .4), 3: ("pha", lambda A, B, p: xe_doi(A, B, p), .05, .35), 4: ("quet", 1), 5: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#F7A8B8", .9), .1, .4), 6: ("pha", song_am, .1, .35), 7: ("doc", 1), 8: ("pha", lambda A, B, p: day_ngang(A, B, p), .05, .3), 9: ("pha", song_am, .1, .4)})
def day_ngang(A, B, p): e = em(p); d = int(1080 * e); o = Image.new("RGB", A.size); o.paste(A, (d, 0)); o.paste(B, (d - 1080, 0)); return o
# ---------- cỏ ----------
XANH_CO = ("#7CCB5E", "#5DB552", "#A4DB6B", "#49A05A")
def la(c, x, y, h, g, mau, w=26, gay=0.0):                            # một lá cỏ. g: độ nghiêng (radian), gay 0..1: gập xuống
    if gay > .02:
        k = .42; mx, my = x + math.sin(g) * h * k, y - math.cos(g) * h * k; a = g + (2.5 if g >= 0 else -2.5) * gay; ex, ey = mx + math.sin(a) * h * .56, my - math.cos(a) * h * .56; q = skia.Path(); q.moveTo(x - w / 2, y); q.lineTo(mx - w * .4, my); q.lineTo(ex, ey); q.lineTo(mx + w * .4, my); q.lineTo(x + w / 2, y); q.close(); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4(mau))); return ex, ey
    ex, ey = x + math.sin(g) * h, y - math.cos(g) * h; cx, cy = x + math.sin(g) * h * .18, y - h * .55; q = skia.Path(); q.moveTo(x - w / 2, y); q.quadTo(cx - w * .5, cy, ex, ey); q.quadTo(cx + w * .55, cy, x + w / 2, y); q.close(); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4(mau))); return ex, ey
def dong(c, t, y0=1040, y1=1560, gio_=.16, nhip=2.2, xep=0.0, n=3, gay=0.0, x0=-80, x1=1160, seed=1, h0=150, tho=0.0):     # đồng cỏ nhiều hàng
    rd = random.Random(seed)
    for j in range(n):
        y = y0 + (y1 - y0) * j / max(1, n - 1); s = .75 + .45 * j / max(1, n - 1); b = _tron(("#BFE88A"), "#4E9E55", j / max(1, n - 1)); q = skia.Path(); q.moveTo(-900, y - 6); [q.lineTo(X, y - 14 * math.sin(X / 170 + j * 2)) for X in range(-900, 2000, 60)]; q.lineTo(2000, 3400); q.lineTo(-900, 3400); q.close()
        x = x0
        while x < x1: hh = h0 * s * rd.uniform(.75, 1.25); gg = gio_ * math.sin(t * nhip + x / 150 + j) + rd.uniform(-.08, .08) + xep * (1.25 + rd.uniform(-.2, .2)) * (1 if rd.random() < .7 else -1); la(c, x, y + 10, hh, gg, XANH_CO[rd.randrange(4)] if tho <= 0 else _tron(XANH_CO[rd.randrange(4)], "#B99A5B", tho), 22 * s, gay if rd.random() < .8 else 0); x += rd.uniform(20, 38) * s
        c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4(b if tho <= 0 else _tron(b, "#C9A86A", tho))))
def _tron(a, b, k): A, B = _hex(a), _hex(b); return "#%02X%02X%02X" % tuple(int(A[i] + (B[i] - A[i]) * _01(k)) for i in range(3))
def co_be(c, x, y, k, t, mat="vui", g=0.0, mau="#5DB552", gay=0.0, bang=False, noi=0.0):     # nhân vật cọng cỏ: chùm ba lá, có mặt, hai tay tí xíu
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(math.degrees(g) * .35)
    if gay > 0: c.rotate(78 * gay)
    b = p_("M-64 0 C-86 -190 -60 -330 -6 -460 C44 -330 88 -190 64 0 Z", mau, 9) + p_("M-52 -8 C-130 -90 -150 -190 -142 -262 C-88 -214 -52 -140 -34 -60 Z", _tron(mau, "#FFFFFF", .22), 9) + p_("M52 -8 C130 -90 150 -190 142 -262 C88 -214 52 -140 34 -60 Z", _tron(mau, "#26603A", .25), 9)
    for s in (-1, 1):
        X = s * 29
        b += {"vui": c_(X, -190, 17, "#FFFFFF", 6) + c_(X + 3, -187, 8, MUC, 0), "phe": p_(f"M{X-15} -188 q15 -20 30 0", s=MUC, v=8), "so": c_(X, -194, 23, "#FFFFFF", 6) + c_(X, -192, 6, MUC, 0), "dau": p_(f"M{X-13*s} -204 L{X+11*s} -190 L{X-13*s} -176", s=MUC, v=8), "ngu": p_(f"M{X-15} -190 q15 16 30 0", s=MUC, v=8)}[mat]
    b += {"vui": p_("M-20 -150 Q0 -128 20 -150", s=MUC, v=7), "phe": p_("M-22 -156 Q0 -118 22 -156 Z", "#7A2436", 6), "so": c_(0, -136, 14, "#7A2436", 6, 19), "dau": p_("M-22 -136 q11 -14 22 0 t22 0", s=MUC, v=7), "ngu": c_(0, -146, 8, "#7A2436", 4)}[mat] + c_(-46, -160, 12, "#F7A8B8", 0) + c_(46, -160, 12, "#F7A8B8", 0)
    if bang: b += g_(r_(-52, -14, 104, 28, "#F7E3C8", 12, 6) + r_(-14, -14, 28, 28, "#E8C79A", 0, 0), "translate(0 -280) rotate(-24)")
    sv(c, b); c.restore()
def hang_tai(c, x=480, y=1010, rx=420, ry=520, mau="#F7A8B8"):        # vòm hang tai: khoét lỗ nhìn vô đồng cỏ
    q = skia.Path(); q.setFillType(skia.PathFillType.kEvenOdd); q.addRect(skia.Rect.MakeLTRB(-2500, -2500, 3600, 4500)); q.addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4(mau)))
    for i, (d, m) in enumerate(((0, "#E9879B"), (54, "#F08FA4"), (112, "#F59BB0"))): c.drawOval(skia.Rect.MakeLTRB(x - rx - d, y - ry - d, x + rx + d, y + ry + d), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=26 - 6 * i, Color4f=_c4(m)))
def troi(c, a="#CFF1F5", b="#FFF6DA"): c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, 3500), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 300), skia.Point(0, 1200)], [_c4(a).toColor(), _c4(b).toColor()])))
def not_nhac(c, x, y, k, rot=0, mau="#6B3FA0", hai=False): sv(c, (p_("M-40 60 V-70 L60 -96 V34", s=mau, v=17) + c_(-62, 62, 30, mau, 0, 22) + c_(38, 36, 30, mau, 0, 22)) if hai else (p_("M20 50 V-80 Q70 -60 62 -10", s=mau, v=17) + c_(-6, 54, 32, mau, 0, 24)), x, y, k, rot, bong=False)
def trau(c, x, y, k, t, pha=0.0, chay=1.0):                           # con trâu nhạc lớn, chạy về bên phải
    g = math.sin(t * 15 + pha); n = 26 * abs(g) * chay; L = "".join(p_(f"M{X} -90 L{X+s*52*g*chay:.0f} {-10-20*max(0,g*s)*chay:.0f}", s=MUC, v=52) + p_(f"M{X} -90 L{X+s*52*g*chay:.0f} {-10-20*max(0,g*s)*chay:.0f}", s="#4A4F63", v=34) for X, s in ((-150, 1), (-90, -1), (90, 1), (150, -1)))
    b = p_(f"M-216 -210 Q-280 {-240-30*g:.0f} -270 {-140+20*g:.0f}", s=MUC, v=15) + L + p_("M-220 -170 Q-226 -320 -60 -326 Q110 -340 190 -280 Q246 -220 200 -120 Q120 -60 -120 -70 Q-214 -80 -220 -170 Z", "#5B6178", 11)
    b += g_(p_("M-66 -74 Q-190 -90 -170 -190 Q-120 -130 -40 -110 Z M66 -74 Q190 -90 170 -190 Q120 -130 40 -110 Z", "#F1E4C6", 10) + p_("M-84 -84 Q0 -126 84 -84 Q92 20 50 92 Q0 122 -50 92 Q-92 20 -84 -84 Z", "#4A4F63", 11) + c_(0, 72, 46, "#8A90A6", 9, 32) + c_(-17, 72, 8, MUC, 0) + c_(17, 72, 8, MUC, 0) + "".join(c_(s * 34, -14, 18, "#FFFFFF", 6) + c_(s * 34 + 3, -10, 8, DO, 0) + p_(f"M{s*58} -50 L{s*12} -34", s=MUC, v=11) for s in (-1, 1)), f"translate(212 {-250+10*g:.0f}) rotate({6*g:.0f})")
    b += p_("M-50 -160 V-250 L30 -270 V-180", s=VANG, v=14) + c_(-66, -158, 21, VANG, 0, 16) + c_(14, -178, 21, VANG, 0, 16); sv(c, b, x, y - n * k, k, 3 * g * chay)
def bui_mu_(c, t, y=1560, n=16, k=1.0, mau="#E8D6A8"):
    for i in range(n): u = (t * 1.7 + i / n) % 1; c.drawCircle((i * 197) % 1100 - 160 * u, y - 170 * u * k, (40 + 90 * u) * k, skia.Paint(AntiAlias=True, Color4f=_c4(mau, .6 * (1 - u))))
def thanh_am(c, x, y, w, m, k=1.0, moc=None):                         # thanh âm lượng nằm ngang, m 0..1
    mm = XANH if m <= .6 else "#F2A02B" if m < .8 else DO; b = r_(-w / 2, -44, w, 88, "#FFFFFF", 44, 11) + r_(-w / 2 + 14, -30, max(60, (w - 28) * m), 60, mm, 30, 0)
    if moc: X = -w / 2 + w * moc; b += p_(f"M{X:.0f} -70 V70", s=MUC, v=13)
    sv(c, b + g_(p_("M-26 -14 H-8 L14 -34 V34 L-8 14 H-26 Z", MUC, 0) + p_("M28 -16 Q42 0 28 16 M44 -28 Q66 0 44 28", s=MUC, v=8), f"translate({-w/2-66} 0)"), x, y, k); chu(c, f"{int(m*100+.5)}%", x + w / 2 * k - 90 * k, y, 54 * k, "#FFFFFF" if m > .82 else MUC)

def S0(c, t):                       # áp sát mặt cọng cỏ, lùi ra khỏi hang tai, cọng cỏ gãy cái rắc
    a = luc(0, "có", K.get(0, 0)) - .1; g = luc(0, "Gãy", K.get(0, 0)) - .05; z = kf(t, (0, 3.0), (a, 2.7, em), (a + .5, 1.0), (g - .25, 1.02, em), (g, 1.5), (9, 1.6, em)); m = May(c, z, 480 + 60 / z, kf(t, (0, 1090), (a, 1090), (a + .5, 960), (g - .25, 960), (g, 1130)), 0, lac(t, g, .3, 14))
    with m.lop(1):
        troi(c); quang(c, 480, 760, 420, "#FFFFFF", .7); dong(c, t, 1080, 1420, .2, 2.6); u = ra((t - g) / .22) if t > g else 0
        co_be(c, 240, 1400, .72, t, "phe" if t < g else "so", .3 * math.sin(t * 2.6)); co_be(c, 725, 1410, .72, t, "phe" if t < g else "so", .3 * math.sin(t * 2.6 + 1), "#7CCB5E"); co_be(c, 480, 1430, .95, t, "vui" if t < g - .1 else "dau", .26 * math.sin(t * 2.6) * (t < g), "#5DB552", u)
        hang_tai(c, 480, 1050, 430, 510)
        sv(c, p_("M860 260 Q1120 420 1080 860 Q1050 1200 900 1420 Q820 1660 600 1700", s="#E9879B", v=40) + p_("M-60 700 Q-160 420 100 260", s="#E9879B", v=40), bong=False)
    no_sao(c, t, g, 700, 760, "RẮC!", DO, 150); dan_nhan(c, t, a + .3, 480, 500, "ĐÁM CỎ TRONG TAI", mau="#49A05A", co=88, den=g); dan_nhan(c, t, g + .15, 480, 500, "KHÔNG MỌC LẠI", mau=DO, co=100); toi_goc(c, .25)
@lru_cache(None)
def _oc():                                                          # ốc tai: vòng xoáy
    P = []; 
    for i in range(150): a = i / 150 * 2.6 * 2 * math.pi; r = 330 * (1 - i / 150) ** .8 + 18; P.append((400 + r * math.cos(a), 400 + r * math.sin(a)))
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in P); return lop_svg(p_(d, s=MUC, v=112) + p_(d, s="#F7A8B8", v=90) + p_(d, s="#FFD3DC", v=40), 860, 860), P
def S1(c, t):                       # ốc tai soi qua kính, nhạc tới thì lông lắc, đèn trên đầu bật
    n = luc(0, "nhỏ") - .1; l = luc(0, "lắc") - .1; ng = luc(0, "nghe") - .1; m = May(c, kf(t, (0, 1.15), (.3, 1.0), (9, 1.03)))
    with m.lop(1):
        dan(c, hat("giay", "#FFF3D6", do=8), 540, 960, 1.4); L, P = _oc(); dan(c, L, 420, 1010, .98); s_ = .5 if t > l else .08
        for i in range(4, 134, 2): x, y = P[i]; a = math.atan2(y - 400, x - 400); X, Y = 420 + (x - 430) * .98, 1010 + (y - 430) * .98; c.save(); c.translate(X, Y); c.rotate(math.degrees(a) - 90 + 180); la(c, 0, 20, 62, s_ * math.sin(t * 12 - i * .5), "#3F8F52", 15); c.restore()
        if t > l:
            for i in range(5): u = (t * .8 + i / 5) % 1; not_nhac(c, 880 - 150 * u, 1010 + 250 * math.sin(i * 2) * (1 - u), .55, 10 * math.sin(t * 6 + i), ("#6B3FA0", "#F2662B")[i % 2], i % 2)
        if n < t < l: k = nay((t - n) / .3); sv(c, f'<circle r="150" fill="#CFF1F5" stroke="{MUC}" stroke-width="30"/><circle r="150" fill="none" stroke="#F2662B" stroke-width="16"/>' + p_("M106 106 L220 220", s=MUC, v=52) + p_("M106 106 L220 220", s="#F2662B", v=34), 640, 1180, k); c.save(); q = skia.Path(); q.addCircle(640, 1180, 138 * k); c.clipPath(q, True); dong(c, t, 1240, 1330, .15, 3, n=2, x0=480, x1=800, h0=140); c.restore()
        if t > ng: k = nay((t - ng) / .3); sv(c, p_("M-60 40 A90 90 0 1 1 60 40 V80 H-60 Z", "#FFE07A", 11) + r_(-52, 86, 104, 40, "#C9D3DC", 14, 9) + "".join(p_("M0 -150 V-186", s="#F2A02B", v=14, them=f'transform="rotate({a} 0 -30)"') for a in (-70, -35, 0, 35, 70)), 800, 720, .9 * k)
    dan_nhan(c, t, .2, 480, 500, "TẾ BÀO LÔNG", mau="#49A05A", co=110, den=l); dan_nhan(c, t, l, 480, 500, "LẮC THEO NHẠC", mau="#6B3FA0", co=100, den=ng); dan_nhan(c, t, ng, 430, 500, "NGHE ĐƯỢC!", mau="#F2662B", co=108); dan(c, dong_nho("Hình minh họa ốc tai", 28), 480, 1450); toi_goc(c, .2)
def S2(c, t):                       # nhạc nhỏ: cả đồng đung đưa, Đời lim dim đứng giữa
    m = May(c, kf(t, (0, 1.12), (9, 1.0, em)), 540, 960, 1.6 * math.sin(t * 2.6))
    with m.lop(1):
        troi(c, "#FFE0EC", "#FFF6DA"); sv(c, c_(780, 700, 90, "#FFE07A", 0), bong=False); dong(c, t, 1100, 1240, .3, 2.6, n=2); nv(c, "T", 480, 1560, 780, t, "len_phai", mat="cuoi"); co_be(c, 170, 1500, .74, t, "phe", .45 * math.sin(t * 2.6)); co_be(c, 800, 1510, .8, t, "phe", .45 * math.sin(t * 2.6 + .6), "#7CCB5E"); dong(c, t, 1560, 1700, .3, 2.6, n=2, seed=4, h0=110)
        for i in range(6): u = (t * .35 + i / 6) % 1; not_nhac(c, 80 + 820 * u, 850 - 130 * math.sin(u * 6 + i), .62, 14 * math.sin(t * 3 + i), ("#6B3FA0", "#F2662B", "#1B9C8F")[i % 3], i % 2)
    dan_nhan(c, t, .15, 480, 500, "NHẠC NHỎ: CỎ ĐUNG ĐƯA", mau="#49A05A", co=72); toi_goc(c, .2)
def S3(c, t):                       # ngoài đường ồn, vặn 100%; cửa chuồng mở, đàn trâu ào qua
    v = luc(0, "vặn") - .15; b = luc(0, "Vậy") - .1; r = luc(0, "trâu") - .3; m = May(c, kf(t, (0, 1.0), (v, 1.02, em), (v + .2, 1.14), (b - .01, 1.17), (b, 1.0)), 540, 960, 0, lac(t, v + .5, .3, 9) if t < b else [8 * math.sin(t * 61) * (t > r), 9 * math.cos(t * 53) * (t > r)])
    with m.lop(1):
        if t < b:
            full(c, "#9FB4C7"); [sv(c, r_(x, y, w, 1500, mm, 0, 9) + "".join(r_(x + 30 + 74 * i, y + 50 + 110 * j, 42, 62, "#FFF3C4", 4, 0) for i in range(int(w / 80)) for j in range(6)), bong=False) for x, y, w, mm in ((-60, 700, 330, "#7D93AB"), (300, 820, 260, "#8AA0B8"), (600, 640, 420, "#7389A3"))]; sv(c, r_(-900, 1480, 3000, 1200, "#5B6178", 0, 10), bong=False)
            for i in range(2): u = (t * .6 + i / 2) % 1; dan(c, xe_may(), -260 + 1500 * u, 1390 + 40 * i, .62, neo=(.5, .5))
            nv(c, "T", 470, 1640, 800, t, "len_phai", mat="gian" if t < v else "cuoi"); q = .4 + .6 * ra((t - v) / .5); thanh_am(c, 500, 760, 600, q, 1.0) if t > v - .3 else None
            [chu_to_dan(c, s, x, y, 80 + 10 * math.sin(t * 20 + x), rr) for s, x, y, rr in (("TIN TIN!", 220, 1010, -12), ("RẦM!", 800, 930, 10))] if t < v - .3 else None
        else:
            troi(c, "#FFC98A", "#FFF0C4"); [trau(c, 170 + 155 * i + 14 * math.sin(t * 9 + i), 1110 - 8 * (i % 2), (.16 + .12 * (t - b)) * (1 + .15 * (i % 3)), t, i * 1.1) for i in range(5)] if t < r + .1 else None; dong(c, t, 1080, 1230, .3 + .5 * (t > r), 6, n=2, xep=.7 * _01((t - r) / .5)); 
            for i, (x0, y, k) in enumerate(((-300, 1300, .74), (-760, 1240, .6), (-900, 1420, .95), (-1500, 1330, .8), (-1700, 1480, 1.05), (-2300, 1380, .9), (-2700, 1500, 1.05))): X = x0 + 1500 * max(0, t - r + .15); trau(c, X, y + 60, k, t, i * 1.3) if -400 < X < 1500 else None
            co_be(c, 480, 1660, .9, t, "so", .5 * math.sin(t * 30) if t > r else 0); co_be(c, 160, 1680, .7, t, "so", .5 * math.sin(t * 28), "#7CCB5E"); co_be(c, 800, 1680, .75, t, "so", .5 * math.sin(t * 32), "#7CCB5E"); bui_mu_(c, t, 1600) if t > r else None; dong(c, t, 1700, 1780, .4, 9, n=2, seed=7, h0=110)
    dan_nhan(c, t, .1, 480, 500, "NGOÀI ĐƯỜNG ỒN", mau="#5B6178", co=92, den=v); dan_nhan(c, t, v, 480, 500, "VẶN HẾT CỠ!", mau=DO, co=112, den=b); dan_nhan(c, t, r + .1, 480, 500, "THẢ ĐÀN TRÂU!", mau=DO, co=104); toi_goc(c, .3)
def chu_to_dan(c, s, x, y, co, rot): dan(c, chu_to(s, VANG, 90, 14), x, y, co / 90, rot)
def S4(c, t):                       # cỏ nằm rạp, ráng ngồi dậy rồi xẹp; sau đó đồng trơ gốc
    x_ = luc(0, "cỏ") - .1; r = luc(0, "Riết") - .1; m = May(c, kf(t, (0, 1.12), (.4, 1.0), (r - .01, 1.04, em), (r, 1.12), (9, 1.0, em)))
    with m.lop(1):
        if t < r:
            troi(c, "#C9B7E8", "#FFE3D0"); dong(c, t, 1090, 1450, .05, 9, n=3, xep=1.0); [c.drawArc(skia.Rect.MakeLTRB(480 - R, 900 - R, 480 + R, 900 + R), 200, 140, False, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=12, Color4f=_c4("#FFFFFF", .8 * (1 - R / 520)))) for R in [130 + 390 * ((t * 1.2 + i / 4) % 1) for i in range(4)]] if t < x_ else None
            g = max(0, math.sin(max(0, t - x_) * 3.2)); co_be(c, 420, 1470, .95, t, "dau", 0, "#7CB55E", .95 - .5 * g, True); co_be(c, 180, 1380, .7, t + 1, "dau", 0, "#8CC16B", 1, True); co_be(c, 730, 1540, .8, t, "dau", 0, "#5DB552", 1)
        else:
            u = t - r; troi(c, "#D9C9A8", "#F2E3C0"); dong(c, t, 1100, 1440, .02, 3, n=3, gay=1.0, tho=.95, h0=110); sv(c, r_(-14, -260, 28, 270, "#A96F40", 6, 9) + r_(-190, -360, 380, 150, "#FFF3D6", 16, 10), 480, 1330, nay(u / .3), -3); chu(c, "KHÔNG MỌC LẠI", 485, 1048, 38, DO, nay(u / .3), -3)
            X = 1000 - 260 * u; sv(c, "".join(f'<ellipse cx="0" cy="0" rx="{58-13*i}" ry="{58-11*i}" fill="none" stroke="#A98A4A" stroke-width="8" transform="rotate({40*i})"/>' for i in range(4)), X, 1530 - 40 * abs(math.sin(u * 5)), 1, -u * 260)
    dan_nhan(c, t, .15, 480, 500, "Ù TAI", "Uuuuuuu...", mau="#6B3FA0", co=130, den=x_); dan_nhan(c, t, x_, 480, 500, "CỎ ĐANG XẸP", mau="#6B3FA0", co=104, den=r); dan_nhan(c, t, luc(0, "hư") - .15, 480, 500, "RIẾT LÀ HƯ LUÔN", mau=DO, co=88); toi_goc(c, .35)
def rao(c, x, y, w, k=1.0, n=7):                                      # hàng rào gỗ trắng
    b = p_(f"M{-w/2} -110 H{w/2} M{-w/2} -46 H{w/2}", s=MUC, v=36) + p_(f"M{-w/2} -110 H{w/2} M{-w/2} -46 H{w/2}", s="#FFF6E4", v=20) + "".join(p_(f"M{X-20:.0f} 10 V-150 L{X:.0f} -186 L{X+20:.0f} -150 V10 Z", "#FFFFFF", 8) for X in [-w / 2 + w * (i + .5) / n for i in range(n)]); sv(c, b, x, y, k)
def S5(c, t):                       # Đời ôm loa tiếc nuối; rào dựng lên quanh cỏ rồi tai nghe úp xuống
    b = luc(1, 0) - .06; r = luc(1, "Rào") - .1; h = gio(K.get(5, 0), 1, "tai") - .15; m = May(c, kf(t, (0, 1.1), (.3, 1.0), (b, 1.02), (h, 1.04, em), (h + .2, 1.1), (9, 1.0, em)), 540, 960, 0, lac(t, h + .2, .35, 14))
    with m.lop(1):
        if t < r:
            full(c, "#8FCFC4"); dan(c, hat("nen5", "#8FCFC4", do=8), 540, 960, 1.4); nv(c, "T", 330, 1600, 840, t, "om", mat="buon" if t < b else "vui", nx=1); sv(c, r_(-130, -190, 260, 400, "#5B4632", 26, 12) + c_(0, 60, 92, "#22252E", 10) + c_(0, 60, 46, "#5B6178", 8) + c_(0, -104, 46, "#22252E", 9) + c_(0, -104, 18, "#5B6178", 6), 330, 1320, .8); nv(c, "G", 790, 1600, 720, t, "len_troi" if t > b else "tay_hong", mat="cuoi", nx=-1) if t > .9 else None
        else:
            u = t - r; troi(c); quang(c, 480, 900, 560, "#FFFFFF", .8); dong(c, t, 1200, 1330, .16, 2.6, n=2); [co_be(c, X, 1420, .5, t + i, "vui", .2 * math.sin(t * 2.6 + i), XANH_CO[i % 2]) for i, X in enumerate((250, 480, 710))]; dong(c, t, 1470, 1600, .16, 2.6, n=2, seed=5, h0=100)
            [rao(c, 480 + s * (190 + 700 * (1 - ra(u / .35))), 1560, 380, 1, 5) for s in (-1, 1)]
            if t > h: q = ra((t - h) / .22); hang(c, "40", 480, 1010 - 900 * (1 - q), 720, 3 * math.sin(t * 2)); giay_mau(c, t, h + .2)
    dan_nhan(c, t, .1, 480, 500, "KHỎI NGHE LUÔN HẢ?", mau="#5B6178", co=80, den=b); dan_nhan(c, t, b, 480, 500, "NGHE CHỚ!", mau="#49A05A", co=130, den=r); dan_nhan(c, t, r, 480, 500, "RÀO CỎ LẠI", mau="#49A05A", co=112, den=h); dan_nhan(c, t, h + .2, 480, 490, "TAI NGHE CHỤP TAI", mau=DO, co=88); dan(c, dong_nho("Ảnh thật của shop", 28), 480, 1450, em((t - h) / .2)) if t > h else None; toi_goc(c, .2)
def S6(c, t):                       # chỉ hai miếng đệm; tiếng xe dội ra; thanh âm lượng tụt
    x_ = luc(0, "tiếng") - .1; v = luc(0, "khỏi") - .1; m = May(c, kf(t, (0, 1.25), (.35, 1.0), (x_, 1.0)))
    with m.lop(1):
        if t < x_:
            full(c, "#FFD9C9"); dan(c, hat("nen6", "#FFD9C9", do=7), 540, 960, 1.4); hang(c, "40", 480, 1000, 830, 0); vong_song(c, t, .5, 250, 1080, 150, DO, 16, 1.2, 190); vong_song(c, t, .75, 620, 1210, 170, DO, 16, 1.2, 190); [mui_ten(c, a, b_, x, y, DO, 20) for t0, a, b_, x, y in ((.45, 120, 1430, 200, 1290), (.65, 800, 1460, 700, 1370)) if t > t0]
        else:
            u = t - x_; full(c, "#9FB4C7"); c.save(); c.clipRect(skia.Rect.MakeLTRB(520, -900, 2200, 3400)); troi(c); dong(c, t, 1180, 1420, .16, 2.6, n=3, x0=500); co_be(c, 760, 1460, .8, t, "phe", .26 * math.sin(t * 2.6)); c.restore()
            sv(c, r_(410, 620, 150, 1500, "#E8C9A0", 70, 14) + "".join(p_(f"M424 {y} Q486 {y+26} 546 {y}", s="#C9A070", v=8) for y in range(720, 1700, 110)))
            for i in range(4):
                q = (t * 1.1 + i / 4) % 1; X = -80 + 620 * min(q, .72) / .72 * .72; a_ = 1 if q < .7 else 1 - (q - .7) / .3; [c.drawArc(skia.Rect.MakeLTRB(X - 90, 1030 + dy - 130, X + 40, 1030 + dy + 130), -60, 120, False, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=22, Color4f=_c4(DO, a_))) for dy in (0,)]
                [c.drawArc(skia.Rect.MakeLTRB(560 + 110 * q - 26, 1030 - 32, 560 + 110 * q + 8, 1030 + 32), -60, 120, False, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7, Color4f=_c4(DO, .7 * (1 - q)))) for _ in (0,)]
            dan(c, xe_may(), 150 + 8 * math.sin(t * 40), 1380, .5); hang(c, "40", 790, 760, 230, 0); thanh_am(c, 520, 1600, 620, .95 - .45 * em((t - v) / .5), 1.0) if False else None
            if t > v - .1: thanh_am(c, 500, 1330, 560, .95 - .45 * em((t - v) / .5), nay((t - v + .1) / .25))
    dan_nhan(c, t, .15, 480, 500, "HAI MIẾNG ĐỆM", mau=DO, co=108, den=x_); dan_nhan(c, t, x_, 480, 500, "TIẾNG XE BỚT LỌT", mau="#5B6178", co=88, den=v); dan_nhan(c, t, v, 480, 500, "KHỎI VẶN LỚN", mau="#49A05A", co=104); toi_goc(c, .2)
def S7(c, t):                       # thanh dừng ở 60; rồi tháo ra, cỏ ngủ dưới trăng
    n = luc(0, "lâu") - .12; m = May(c, 1 + .012 * t)
    with m.lop(1):
        if t < n:
            troi(c); dong(c, t, 1180, 1420, .2, 2.6, n=3); q = kf(t, (0, .95), (.9, .56, ra)); [co_be(c, X, 1500, .7, t + i, "phe" if q < .62 else "so", .3 * math.sin(t * 2.6 + i), XANH_CO[i % 2]) for i, X in enumerate((210, 480, 750))]; thanh_am(c, 500, 800, 680, q, 1.05, .6); chu(c, "60%", 500 - 340 * 1.05 + 680 * .6 * 1.05, 920, 66, MUC)
        else:
            u = t - n; troi(c, "#2A2A66", "#6B5BB0"); sv(c, p_("M60 -80 A100 100 0 1 0 80 70 A80 80 0 0 1 60 -80 Z", "#FFE07A", 9), 210, 720, 1); [c.drawCircle(x, y, 5 + 3 * math.sin(t * 4 + x), skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF"))) for x, y in ((120, 900), (380, 640), (600, 940), (830, 690), (460, 840), (900, 880))]
            dong(c, t, 1200, 1420, .08, 1.4, n=3); [co_be(c, X, 1500, .7, t, "ngu", .2 + .06 * math.sin(t * 1.6 + i), XANH_CO[i % 2]) for i, X in enumerate((210, 480, 750))]; hang(c, "40", 640, 1190 - 330 * ra(u / .5), 470, 8 * math.sin(t * 2)); toi(c, .12); [chu(c, "z", 300 + 270 * i + 20 * math.sin(t * 2 + i), 1130 - 130 * ((t * .6 + i * .3) % 1), 70, "#FFFFFF") for i in range(3)]
    dan_nhan(c, t, .2, 480, 500, "DƯỚI 60% ÂM LƯỢNG", mau="#49A05A", co=84, den=n); dan_nhan(c, t, n, 480, 500, "CHO CỎ NGHỈ", mau="#6B3FA0", co=112); toi_goc(c, .3)
def S8(c, t):                       # Đời ôm tai nghe định leo xe, Nợ thổi còi, còi xe tải
    b = luc(1, 0) - .06; k_ = luc(1, "Phải") - .1; m = May(c, kf(t, (0, 1.08), (.25, 1.0), (b, 1.02), (b + .18, 1.12), (k_ - .01, 1.14), (k_, 1.0)), 540, 960, 0, lac(t, k_ + .2, .4, 16) if t > k_ else lac(t, b, .3, 10))
    with m.lop(1):
        full(c, "#FFD98A"); sv(c, r_(-900, 1500, 3000, 1400, "#5B6178", 0, 10) + p_("M-200 1700 H1500", s="#FFFFFF", v=18, them='stroke-dasharray="110 80"'), bong=False)
        if t < k_: dan(c, xe_may(), 560, 1420, 1.15); nv(c, "T", 520, 1540, 760, t, "len_troi" if t < b else "xoe", mat="cuoi" if t < b else "soc", nx=-1); hang(c, "40", 520 + (0 if t < b + .3 else 300 * ra((t - b - .3) / .3)), 760 - (0 if t < b + .3 else -10 * ra((t - b - .3) / .3)), 360, 0 if t < b + .3 else 20) if t > .1 else None; nv(c, "G", 160, 1600, 640, t, "chi_phai", mat="gian", nx=1) if t > b else None
        else: u = t - k_; X = 1300 - 680 * ra(u / .4); sv(c, r_(-300, -520, 620, 560, "#2F6FD0", 40, 14) + r_(-250, -470, 250, 220, "#CFF1F5", 24, 11) + r_(-330, -90, 660, 90, "#C9D3DC", 20, 11) + c_(-250, -130, 42, "#FFF3C4", 10) + c_(-120, 70, 86, "#22252E", 12) + c_(210, 70, 86, "#22252E", 12) + c_(-120, 70, 34, "#C9D3DC", 8) + c_(210, 70, 34, "#C9D3DC", 8), X, 1440 - 8 * abs(math.sin(t * 20)), .95); nv(c, "T", 190, 1590, 700, t, "om", mat="soc", nx=1); chu_to_dan(c, "TIN! TIN!", 560, 800, 130 + 12 * math.sin(t * 24), -8)
    dan_nhan(c, t, .1, 480, 500, "ĐEO CHẠY XE LUÔN?", mau="#5B6178", co=84, den=b); dan_nhan(c, t, b, 480, 500, "THÁO RA!", mau=DO, co=140, den=k_); dan_nhan(c, t, k_, 480, 500, "PHẢI NGHE TIẾNG CÒI", mau="#2F6FD0", co=80); toi_goc(c, .2)
def S9(c, t):                       # tai nghe giữa đồng cỏ, rồi hỏi mấy phần trăm, áp sát lại cọng cỏ
    n = luc(0, "Bạn") - .1; e = SC_LEN[K.get(9, 0)]; z0 = e - .4; q = vo((t - z0) / .4)
    if q > .5: M0(c, 0.0); quang_cao(c); return
    m = May(c, kf(t, (0, 1.06), (.4, 1.0)) + 1.4 * q, 540, 960 + 160 * q)
    with m.lop(1):
        troi(c); quang(c, 480, 900, 560, "#FFFFFF", .8); dong(c, t, 1180, 1300, .2, 2.6, n=2)
        if t < n: hang(c, "40", 480, 960, 720, 3 * math.sin(t * 2)); dong(c, t, 1430, 1600, .2, 2.6, n=2, seed=5, h0=110)
        else: s = .55 + .45 * math.sin((t - n) * 2.6 - .6); [co_be(c, X, 1480, .85 if i == 1 else .68, t, "phe" if s < .62 else "vui" if s < .8 else "so", .3 * math.sin(t * 2.6 + i) if s < .8 else .14 * math.sin(t * 34 + i), XANH_CO[i % 2]) for i, X in enumerate((200, 480, 760))]; dong(c, t, 1510, 1620, .2, 2.6, n=2, seed=5, h0=100); thanh_am(c, 500, 760, 680, max(.12, min(1, s)), 1.05, .6)
    if q < .05: keu_mua(c, t, luc(0, "giỏ") - .1, 430, 1400) if t < n else None; dan_nhan(c, t, n, 480, 500, "BẠN MỞ MẤY %?", mau="#6B3FA0", co=108)
    quang_cao(c); toi_goc(c, .2)
# ---------- cảnh mới của bản 'c' ----------
@lru_cache(None)
def _tai():                                                         # cái tai khổng lồ nhìn nghiêng, lỗ tai đen thui
    return lop_svg(p_("M250 930 C130 900 150 760 190 690 C60 560 20 330 150 160 C280 0 520 20 600 180 C680 350 600 520 500 640 C430 730 440 900 350 940 C310 955 280 945 250 930 Z", "#FFD9BE", 15) + p_("M170 520 C90 340 180 120 370 110 C520 110 590 260 540 400", s="#E8A98A", v=26) + p_("M250 560 C190 420 240 240 370 230 C470 230 500 330 450 420", s="#E8A98A", v=20) + c_(330, 520, 92, "#3B1A22", 13, 112) + c_(318, 530, 60, "#1C0B10", 0, 80), 700, 980, 1, .6)
def M0(c, t):                       # đàn trâu ầm ầm phóng thẳng vô lỗ tai
    d = L0(0, "đàn") - .15; m = May(c, kf(t, (0, 1.22), (d, 1.12, em), (d + .3, 1.0), (9, 1.06, em)), kf(t, (0, 500), (d + .3, 540)), kf(t, (0, 1030), (d + .3, 960)), 0, [7 * math.sin(t * 61), 9 * math.cos(t * 53)])
    with m.lop(1):
        troi(c, "#FFB36B", "#FFF0C4"); sv(c, r_(-900, 1330, 3000, 1600, "#C98B4A", 0, 11), bong=False); [sv(c, p_("M0 0 H-190", s="#FFF3D6", v=13), 900 - (t * 1900 + i * 233) % 1500, 600 + 95 * i, 1, bong=False) for i in range(9)]
        dan(c, _tai(), 760, 1010, 1.22 + .03 * math.sin(t * 30), 3 * math.sin(t * 24)); hx, hy = 728, 1050
        L = []
        for i in range(9): u = (t * .62 + i / 9) % 1; e = u ** 1.6; L.append((u, -330 + (hx + 330) * u ** .9, 1640 + 130 * (i % 3 - 1) - (1640 + 130 * (i % 3 - 1) - hy - 30) * e, 1.12 * (1 - .84 * e), i))
        for u, x, y, k, i in sorted(L, key=lambda q: -q[0]):
            if u < .965: trau(c, x, y, k, t, i * 1.3)
        bui_mu_(c, t, 1720, 14, 1.2, "#F2DDB0"); trau(c, 170 + 26 * math.sin(t * 6), 1690, 1.3, t, .5) if t < d + .25 else None
        [chu_to_dan(c, s, x + 6 * math.sin(t * 40), y, 78 + 8 * math.sin(t * 22 + x), r) for s, x, y, r in (("TIN TIN!", 330, 800, -10), ("ẦM! ẦM!", 300, 960, 7))]
    dan_nhan(c, t, -.3, 480, 480, "COI CHỪNG LỖ TAI!", mau=DO, co=100, den=d); dan_nhan(c, t, d, 480, 480, "TIẾNG XE = ĐÀN TRÂU", mau="#4A4F63", co=80); toi_goc(c, .3)
def M1(c, t):                       # miếng đệm sập lại như cánh cổng, trâu tông vô xỉu; tai nghe thật choán khung
    s = luc(0, "cổng") - .1; n = luc(0, "Tai") - .12
    if t < n:
        q = ra((t - s) / .16); m = May(c, 1.04, 540, 960, 0, rung_(t, (s + .1, .45, 22)))
        with m.lop(1):
            troi(c, "#FFB36B", "#FFF0C4"); sv(c, r_(-900, 1330, 3000, 1600, "#C98B4A", 0, 11), bong=False); dan(c, _tai(), 760, 1010, 1.22); X = 760 + 700 * (1 - q); sv(c, c_(0, 0, 330, "#C9A07A", 15, 430) + c_(-26, 0, 300, "#EBCBA8", 11, 400) + c_(-34, 0, 176, "#B98A66", 10, 262) + p_("M-250 -190 Q-190 -330 -60 -372", s="#FFF3E0", v=20), X, 1030)
            for i, (x0, y, k) in enumerate(((330, 1420, .8), (180, 1620, .95), (60, 1270, .6))): v = max(0, t - s - .12); trau(c, x0 - 360 * ra(v / .5), y - 160 * math.sin(math.pi * _01(v / .4)), k, t, i, 1 if v == 0 else 0)
        no_sao(c, t, s + .1, 330, 900, "CỐP!", DO, 190); dan_nhan(c, t, -.2, 480, 480, "ĐÓNG CỔNG LẠI!", mau="#49A05A", co=112); toi_goc(c, .3); return
    u = t - n; m = May(c, kf(t, (n, 1.45), (n + .22, 1.0, ra), (9, 1.09, em)), 540, 960, 0, lac(t, n + .12, .4, 18))
    with m.lop(1):
        troi(c); quang(c, 480, 940, 640, "#FFFFFF", .95); dong(c, t, 1260, 1360, .16, 2.6, n=2); hang(c, "40", 480, 960, 880 * (1 + .4 * (1 - ra(u / .18))), 3 * math.sin(t * 2.2)); dong(c, t, 1600, 1720, .16, 2.6, n=2, seed=5, h0=110)
        [(c.save(), c.translate(x, 1690), c.rotate(z * 172), trau(c, 0, 260 * .42, .42, .1, i, 0), c.restore(), [sv(c, p_("M0 -16 L5 -5 L16 0 L5 5 L0 16 L-5 5 L-16 0 L-5 -5 Z", VANG, 5), x + 60 * math.cos(t * 5 + q), 1560 + 16 * math.sin(t * 5 + q), 1.4) for q in (0, 2.1, 4.2)]) for i, (x, z) in enumerate(((190, 1), (770, -1)))] if u > .3 else None
        giay_mau(c, t, n + .12)
    loe_trang(c, .85 * (1 - u / .22)); dan_nhan(c, t, n + .15, 480, 1420, "TAI NGHE CHỤP TAI", "Ảnh thật của shop", mau=DO, co=98); toi_goc(c, .2)
CM = {1: ("quet", -1), 2: ("pha", song_am, .1, .35), 3: ("chui", 480, 900), 4: ("pha", song_am, .1, .4), 5: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#F7A8B8", .9), .1, .4)}
CHUYEN.clear(); CHUYEN.update({v: CU[k] for k, v in K.items() if k in CU and v}); CHUYEN.update(CM); [CHUYEN.pop(k) for k in list(CHUYEN) if CHUYEN[k] is None]
het([M0, M1, S6, S0, S1, S4, S7, S8, S9])
