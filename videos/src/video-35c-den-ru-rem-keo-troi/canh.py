"""Đèn LED rủ rèm: "Ai lấy mất sao trên trời?". Tranh giấy cắt nhiều lớp, đêm xanh thẫm và vàng; bầu trời được kéo xuống sân như kéo rèm."""
import os
NGHI = {(2, 'cuoi'): 0.45, (3, 1): 0.1, (3, 'cuoi'): 0.3, (4, 'cuoi'): 0.5, (6, 'cuoi'): 0.7, (7, 'cuoi'): 0.3, (8, 'cuoi'): 0.9, (0, 'cuoi'): 0.25, (1, 1): 0.02, (1, 'cuoi'): 1.0, (5, 'cuoi'): 0.5}
exec(open(os.environ.get("DAU_PHIM", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/dau_phim.py"), encoding="utf-8").read())
K = {3: 2, 4: 3, 5: 4, 7: 6, 8: 7, 9: 8}; TEM = ('ĐÈN LED RỦ RÈM', 'shop', '#B8690A')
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

CU = dict({1: ("doc", 1), 3: ("pha", lambda A, B, p: suong(A, B, p), .3, .4), 5: ("pha", lambda A, B, p: chum_sao(A, B, p), .2, .4), 7: ("pha", lambda A, B, p: xep_man(A, B, p), .15, .4), 8: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#3E6FB0", .7), .25, .35), 9: ("pha", lambda A, B, p: suong(A, B, p, "#F2B84B"), .25, .35)})
def suong(A, B, p, mau="#101B3F"):                                    # sương giấy hai bên khép lại rồi mở ra
    im = (A if p < .5 else B).copy(); q = 1 - abs(2 * p - 1); d = ImageDraw.Draw(im); h = _hex(mau)[:3]
    for lop in range(3):
        m = tuple(int(v + (255 - v) * .10 * (2 - lop)) for v in h); e = em(_01(q * 1.5 - lop * .2)); 
        for s in (-1, 1):
            x0 = 540 + s * (980 - 1010 * e + 60 * lop * 0); [d.ellipse([x0 + s * 170 - 260, y - 190, x0 + s * 170 + 260, y + 190], fill=m) for y in range(0, 2100, 230)]; d.rectangle([x0 + s * 170, -10, 2000, 1930] if s > 0 else [-1000, -10, x0 + s * 170, 1930], fill=m)
    return im
def chum_sao(A, B, p):                                                # một ngôi sao năm cánh nở to dần, cảnh sau nằm trong sao
    m = Image.new("L", (540, 960), 0); R = 1500 * vo(p) ** .7 + 5; P = [(270 + (R if i % 2 == 0 else R * .45) * math.sin(i * math.pi / 5 + p), 470 - (R if i % 2 == 0 else R * .45) * math.cos(i * math.pi / 5 + p)) for i in range(10)]; ImageDraw.Draw(m).polygon(P, fill=255); return _mat_na(A, B, m, "#FFD66B", 26)
def xep_man(A, B, p):                                                 # cảnh cũ cuốn lên như cuốn rèm
    e = em(p); y = int(1920 * (1 - e)); o = B.copy(); o.paste(A.crop((0, 0, 1080, y)), (0, 0)); h = int(60 + 60 * e); g = Image.linear_gradient("L").resize((1080, h)); q = Image.composite(Image.new("RGB", (1080, h), (242, 200, 110)), Image.new("RGB", (1080, h), (120, 80, 40)), g.point(lambda v: int(255 * math.sin(v / 255 * math.pi)))); o.paste(q, (0, y - h // 2)) if p < .97 else None; return o
# ---------- giấy cắt ----------
XD = ("#0D1533", "#16224F", "#20306B", "#2E4488", "#4562A8")
def nen_dem(c, sang=0.0): c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, 3500), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 1700)], [_c4("#0B1230").toColor(), _c4("#2A3F86" if sang < .5 else "#6E5A8C").toColor()]))); dan(c, hat("dem", "#808080", do=14), 540, 960, 1.6, mo=.06)
def lop_giay(c, d, mau, x=0, y=0, k=1.0): sv(c, p_(d, mau, 0), x, y, k)
@lru_cache(None)
def _sao5(m, r=60): P = [(80 + (r if i % 2 == 0 else r * .46) * math.sin(i * math.pi / 5), 80 - (r if i % 2 == 0 else r * .46) * math.cos(i * math.pi / 5)) for i in range(10)]; return lop_svg(p_("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in P) + " Z", m, 0) + p_(f"M80 {80-r} L80 80 L{P[1][0]:.1f} {P[1][1]:.1f} Z M80 80 L{P[4][0]:.1f} {P[4][1]:.1f} L{P[5][0]:.1f} {P[5][1]:.1f} Z M80 80 L{P[8][0]:.1f} {P[8][1]:.1f} L{P[9][0]:.1f} {P[9][1]:.1f} Z", "#FFFFFF", 0, them='fill-opacity=".28"'), 160, 160, 1, 0)
def sao(c, x, y, k=1.0, rot=0.0, m="#FFD66B", mo=1.0, sang=.5): quang(c, x, y, 130 * k, "#FFC34D", sang * mo) if sang else None; dan(c, _sao5(m), x, y, k, rot, mo=mo)
def nha_pho(c, y, mau, seed, den=1.0, t=0.0, h0=260, h1=620):          # dãy phố giấy, cửa sổ sáng
    rd = random.Random(seed); d = f"M-700 {y+900} V{y} "; x = -700; cs = []
    while x < 1900:
        w = rd.randint(90, 190); h = rd.randint(h0, h1); d += f"V{y-h} " + (f"L{x+w/2} {y-h-70} L{x+w} {y-h} " if rd.random() < .3 else f"H{x+w} "); [cs.append((x + 24 + 44 * i, y - h + 40 + 66 * j)) for i in range(int((w - 30) / 44)) for j in range(int(h / 66) - 1) if rd.random() < .5]; x += w
    lop_giay(c, d + f"V{y+900} Z", mau)
    if den: q = skia.Paint(Color4f=_c4("#FFD66B", .9 * den)); [c.drawRect(skia.Rect.MakeXYWH(a, b, 20, 30), q) for a, b in cs]
def bong_nguoi(c, who, x, y, cao, t, dang="", mat="vui", **k): return nv(c, who, x, y, cao, t, dang, mat=mat, **k)
def rem(c, t, x0, x1, y0, dai=620, n=13, k=1.0, sang=1.0, so=11, rong=1.0):      # rèm đèn: k 0..1 các sợi thả xuống, sang 0..1 bật từng sợi
    sv(c, p_(f"M{x0} {y0} Q{(x0+x1)/2} {y0+44} {x1} {y0}", s="#3A2C1A", v=9), bong=False); q = skia.Paint(BlendMode=_pl)
    for i in range(n):
        u = i / (n - 1); X = x0 + (x1 - x0) * u; Y = y0 + 44 * 4 * u * (1 - u) * .5; kk = em(_01(k * 1.6 - u * .6)); L = dai * (.72 + .28 * abs(math.sin(i * 2.3))) * kk
        if L < 5: continue
        g = 7 * math.sin(t * 1.6 + i * .7); sv(c, p_(f"M{X} {Y} Q{X+g*.4} {Y+L/2} {X+g} {Y+L}", s="#5A4526", v=3), bong=False); bat = _01(sang * (n + 3) - i)
        for j in range(so):
            v = (j + .6) / so; yy = Y + L * v; xx = X + g * v * v
            if bat > .02: s = (.72 + .28 * math.sin(t * 4 + i * 1.9 + j * 2.7)) * bat; r = 23 * rong * (.8 + .4 * s); c.drawImageRect(_dom_mem("#FFB52E"), skia.Rect.MakeLTRB(xx - r, yy - r, xx + r, yy + r), LAY_, skia.Paint(BlendMode=_pl, Alphaf=.62 * s)); c.drawCircle(xx, yy, 6.5 * rong, skia.Paint(AntiAlias=True, Color4f=_c4("#FFF6D0", s)))
            else: c.drawCircle(xx, yy, 6 * rong, skia.Paint(AntiAlias=True, Color4f=_c4("#A08B5E")))
def san_nha(c, m, t, sang=0.0):                                       # sân: tường nhà, cột, mái ngói, chậu cây, tất cả là giấy
    with m.lop(.5): nen_dem(c, sang); nha_pho(c, 1000, XD[2], 3, .25)
    with m.lop(.8):
        lop_giay(c, "M-400 1420 V640 H1500 V1420 Z", "#3A3A6E" if sang < .5 else "#8A5A3C"); lop_giay(c, "M-420 660 L-300 470 H1400 L1520 660 Z", "#2B2450" if sang < .5 else "#6E3B2C"); [sv(c, p_(f"M{x} 480 L{x+(x-540)*.12} 655", s="#1D1840" if sang < .5 else "#4E2820", v=7), bong=False) for x in range(-300, 1420, 86)]
        lop_giay(c, "M390 1420 V960 Q540 860 690 960 V1420 Z", "#1D1840" if sang < .5 else "#5A3020"); [lop_giay(c, f"M{x} 1200 V900 H{x+190} V1200 Z", "#232058" if sang < .5 else "#FFD66B") for x in (90, 800)]
    with m.lop(1):
        lop_giay(c, "M-600 1420 H1700 V2600 H-600 Z", "#26264F" if sang < .5 else "#B9764A"); [sv(c, p_(f"M{540+(x-540)*.7} 1420 L{540+(x-540)*2.4} 2300", s="#1B1B40" if sang < .5 else "#9A5E38", v=6), bong=False) for x in range(-500, 1700, 170)]
        for x, s in ((-10, 1), (1020, 1.1)): lop_giay(c, "M-70 0 L-54 130 H54 L70 0 Z", "#7A3B2E", x, 1420, s); [lop_giay(c, "M0 0 Q-60 -160 0 -300 Q60 -160 0 0 Z", ("#1F5A4A", "#2E7A5E")[i % 2], x, 1425, s) for i in (0,)]; [sv(c, p_("M0 0 Q-60 -130 0 -250 Q60 -130 0 0 Z", ("#1F5A4A", "#2E7A5E")[i % 2], 0), x, 1425, s, a) for i, a in enumerate((-62, 55, -32, 28))]
@lru_cache(None)
def _mat_to(): return lop_svg(p_("M20 260 Q260 10 500 260 Q260 470 20 260 Z", "#FFFFFF", 14) + c_(260, 250, 118, "#6B4A2F", 12) + c_(260, 250, 62, "#1C1210", 0) + c_(216, 206, 30, "#FFFFFF", 0) + c_(300, 296, 14, "#FFFFFF", 0) + p_("M20 260 Q260 10 500 260", s=MUC, v=30) + "".join(p_(f"M{x} {y} L{x2} {y2}", s=MUC, v=18) for x, y, x2, y2 in ((70, 190, 24, 140), (150, 132, 118, 70), (260, 112, 260, 40), (370, 132, 402, 70), (450, 190, 496, 140))), 520, 500, 0, 0)
def ong_nhom(c, t, R, zoom=1.0):                                       # nhìn qua ống kính thiên văn: con mắt khổng lồ
    full(c, "#070B1E"); c.save(); p = skia.Path(); p.addCircle(480, 860, R); c.clipPath(p, doAntiAlias=True); full(c, "#FFE3CC"); ch = _chop(t, 2.5); dan(c, _mat_to(), 480, 880, 1.55 * zoom, sy=max(.08, 1 - ch)); sv(c, p_("M120 560 Q480 400 840 560", s="#3B3335", v=44), 0, -30 + 20 * math.sin(t * 3), bong=False); c.restore()
    sv(c, f'<circle cx="480" cy="860" r="{R+30}" fill="none" stroke="#1B2550" stroke-width="80"/><circle cx="480" cy="860" r="{R+2}" fill="none" stroke="#FFD66B" stroke-width="16"/>', bong=False)
def S0(c, t):                       # mắt to trong ống nhòm, rồi lùi ra nóc nhà, trời trống trơn
    a = luc(0, "mất") - .15; b = luc(0, "trời") - .1
    if t < a: ong_nhom(c, t, 400 + 30 * em(t / a), 1.0 + .12 * em(t / a)); return
    u = t - a; m = May(c, kf(t, (a, 1.9), (a + .4, 1.0), (9, 1.04, em)), 540, kf(t, (a, 1350), (a + .4, 960)))
    with m.lop(.5):
        nen_dem(c); rd = random.Random(8)
        for i in range(12): x, y = 120 + 250 * (i % 4) + 60 * math.sin(i * 2.3), 640 + 170 * (i // 4) + 50 * math.cos(i * 1.7); k = nay((t - b - .04 * i) / .25); sv(c, p_("M" + " L".join(f"{(50 if j%2==0 else 23)*math.sin(j*math.pi/5):.1f} {-(50 if j%2==0 else 23)*math.cos(j*math.pi/5):.1f}" for j in range(10)) + " Z", s="#8FA6E0", v=6, them='stroke-dasharray="12 10"'), x, y, k, 10 * math.sin(i), bong=False) if k > 0 else None
    with m.lop(.8): nha_pho(c, 1560, XD[2], 6, .8, h0=200, h1=420)
    with m.lop(1):
        lop_giay(c, "M-300 2300 V1560 L480 1400 L1400 1560 V2300 Z", "#7A3B2E"); [sv(c, p_(f"M{480+(x-480)*.8} {1420+abs(x-480)*.17} L{480+(x-480)*1.5} 2200", s="#5A2820", v=8), bong=False) for x in range(-200, 1300, 90)]
        J = nv(c, "G", 430, 1560, 760, t, "xoe", mat="soc", ny=-1.8, nx=.6); sv(c, r_(-40, -46, 210, 92, "#E8842C", 14) + r_(160, -58, 130, 116, "#D9A441", 14) + r_(284, -66, 26, 132, "#FFD66B", 8) + p_("M60 46 L20 330 M60 46 L130 330", s=MUC, v=16), 690, 1240, 1, -34)
    dan_nhan(c, t, b + .25, 480, 500, "MẤT HẾT SAO!", mau=DO, co=104); toi_goc(c, .7)
def S1(c, t):                       # phố sáng quá, quầng sáng dâng lên nhấn chìm sao
    s = luc(0, "sáng") - .15; h = luc(0, "chìm") - .1; q = em((t - s) / 1.0); m = May(c, 1 + .012 * t)
    with m.lop(.5):
        nen_dem(c)
        for i in range(9): x, y = 140 + 300 * (i % 3) + 80 * math.sin(i * 2.3), 640 + 150 * (i // 3) + 40 * math.cos(i * 1.7); k = em((t - h - .05 * i) / .5); sao(c, x + 16 * math.sin(t * 3 + i), y + 260 * k, .62 * (1 - .5 * k), 14 * math.sin(t * 4 + i), mo=1 - k, sang=.5 * (1 - q)); [c.drawCircle(x + 14 * math.sin(j * 2 + t * 6), y + 260 * k - 50 * j, 9, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4, Color4f=_c4("#FFFFFF", .8 * math.sin(math.pi * k)))) for j in range(1, 4)] if 0 < k < 1 else None
        Y = 1500 - 900 * q; [lop_giay(c, f"M-700 {Y+60+90*j} " + " ".join(f"Q{-600+200*i} {Y-40+90*j+34*math.sin(t*2+i+j)} {-500+200*i} {Y+60+90*j}" for i in range(12)) + " V2600 H-700 Z", ("#E9A93C", "#F2BE58", "#FFD98A")[j]) for j in range(3)] if q > 0 else None
    with m.lop(.8): nha_pho(c, 1500, XD[3], 11, 1, h0=300, h1=700)
    with m.lop(1): nha_pho(c, 1750, XD[1], 4, 1, h0=260, h1=560); [quang(c, x, y, 260, "#FFD66B", .5 * q) for x, y in ((120, 1350), (480, 1420), (860, 1330))]
    dan_nhan(c, t, s + .1, 480, 500, "ĐÈN PHỐ SÁNG QUÁ", mau="#E8842C", co=84, den=h); dan_nhan(c, t, h, 480, 500, "SAO CHÌM MẤT", mau="#3A56A8", co=100); toi_goc(c, .4)
def dai_ngan_ha(c, t, a=1.0, x=0):
    c.save(); c.translate(480 + x, 760); c.rotate(-32); [quang(c, dx, 0, 420, m, .40 * a, ry=150) for dx, m in ((-500, "#8A6BE0"), (-200, "#C79BFF"), (120, "#8FB4FF"), (450, "#8A6BE0"))]; rd = random.Random(2); [c.drawCircle(rd.uniform(-760, 760), rd.gauss(0, 70), rd.uniform(2, 6), skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", a * (.5 + .5 * math.sin(t * 3 + i))))) for i in range(110)]; c.restore()
def S2(c, t):                       # ba người ngước lên, một người trời đục
    a = luc(0, "ba") - .1; b = luc(0, "một") - .15; h = luc(0, "hông") - .1; m = May(c, 1 + .015 * t); q = em((t - b) / .35)
    with m.lop(.5): nen_dem(c); dai_ngan_ha(c, t)
    with m.lop(1):
        lop_giay(c, "M-300 2300 V1420 Q480 1250 1400 1420 V2300 Z", XD[1]); nv(c, "T", 190, 1520, 620, t, "len_phai", mat="cuoi", ny=-1.8) if t > a else None
        nv(c, "G", 770, 1520, 600, t, "len_troi", mat="cuoi", ny=-1.8) if t > a + .12 else None
        if t > a + .06: sv(c, p_("M-70 0 L-54 -210 Q0 -250 54 -210 L70 0 Z", "#8A8FA8", 7) + c_(0, -320, 104, "#B9A48F", 7) + p_("M-104 -330 Q0 -480 104 -330 Q40 -380 0 -376 Q-40 -380 -104 -330 Z", "#55586E", 7) + p_("M-52 -318 h30 M22 -318 h30 M-22 -270 Q0 -286 22 -270", s=MUC, v=8), 480, 1520, 1.05)
        if q > 0: [lop_giay(c, "M-190 60 Q-250 -20 -160 -60 Q-150 -170 -30 -140 Q50 -220 120 -120 Q230 -130 210 0 Q250 60 170 70 Z", mm, 480 + dx, 880 + dy + 8 * math.sin(t * 2), 1.0 * nay((t - b) / .35)) for dx, dy, mm in ((-30, -60, "#8F8468"), (20, 10, "#C9B37C"))]
    if t > b: dan(c, chu_to("1/3", VANG, 230, 18), 480, 585, nay((t - b) / .3))
    dan_nhan(c, t, h, 480, 1400 + 60, "KHÔNG THẤY DẢI NGÂN HÀ", mau="#3A56A8", co=66); dan(c, dong_nho("Theo bản đồ ô nhiễm ánh sáng toàn cầu, 2016", 24), 480, 420 if False else 1360 - 0, em((t - h - .2) / .2)) if False else None; toi_goc(c, .5)
def S3(c, t):                       # sân tối, bạn bỏ về
    a = luc(0, "Bạn") - .1; n = luc(0, "năm") - .1; v = luc(0, "đòi") - .15; m = May(c, kf(t, (0, 1.12), (a, 1.0, em), (9, 1.05, em))); san_nha(c, m, t)
    with m.lop(1):
        toi(c, .30, "#070B22")
        if t < a: nv(c, "G", 480, 1600, 720, t, "gay_co", mat="buon")
        else:
            nv(c, "G", 250, 1600, 660, t, "xoe" if t > v else "", mat="buon" if t < v else "soc", nx=1.2); x = 700 + 620 * vo((t - v) / .9); y = -26 * abs(math.sin(t * 12)) * (t > v); nv(c, "T", x, 1600 + y, 680, t, "" if t < v else "len_troi", mat="met" if t < v else "soc", nx=1)
            if n < t < v + .3: dan(c, _dong_ho_giay(), 480, 760, nay((t - n) / .3)); sv(c, p_("M0 0 V-86", s=DO, v=14), 480, 760, 1, 30 * min(5, (t - n) * 9), bong=False)
        for i in range(3): x, y = 480 + 330 * math.sin(t * 1.3 + i * 2.1), 700 + 130 * math.sin(t * 2.1 + i); sv(c, c_(0, 0, 9, MUC, 0) + p_("M-4 -4 L-20 -20 M4 -4 L20 -20", s="#AAB4E0", v=5), x, y, bong=False)
    dan_nhan(c, t, .15, 480, 510, "SÂN TỐI THUI", mau="#3A3A6E", co=96, den=a); dan_nhan(c, t, n, 480, 520, "5 PHÚT LÀ VỀ", mau=DO, co=96); toi_goc(c, .9)
@lru_cache(None)
def _dong_ho_giay(): return lop_svg(c_(140, 140, 128, "#FFF3DA", 0) + "".join(p_(f"M{140+104*math.sin(a):.0f} {140-104*math.cos(a):.0f} L{140+118*math.sin(a):.0f} {140-118*math.cos(a):.0f}", s="#3A3A6E", v=9) for a in [i * math.pi / 6 for i in range(12)]) + p_("M140 140 L140 36 A104 104 0 0 1 192 50 Z", DO, 0) + c_(140, 140, 10, "#3A3A6E", 0), 280, 280)
def S4(c, t):                       # một bóng trắng chói lọi
    s = luc(0, "sáng") - .05; b = luc(1, 0) - .05; x = luc(1, "xung") - .1; q = 1 if t > s + .1 else 0; L = lac(t, s + .1, .3, 12); m = May(c, kf(t, (0, 1.0), (b, 1.02, em), (b + .2, 1.25), (x, 1.27, em), (x + .3, 1.0), (9, 1.02)), 480 + 60 / 1.1, kf(t, (0, 960), (b + .2, 1080), (x, 1080), (x + .3, 960)), 0, L); san_nha(c, m, t)
    with m.lop(1):
        toi(c, .45 if not q else .74, "#04061A"); sv(c, p_("M0 -900 V0", s="#5B6470", v=10), 480, 700, bong=False)
        if q: chum(c, 480, 740, 90, 330, 900, "#FFFFFF", 1.0, 40); quang(c, 480, 740, 620, "#FFFFFF", 1.0); quang(c, 480, 740, 300, "#FFFFFF", 1.0); bong_san(c, 480, 1600, 380, 60, 0); c.drawOval(skia.Rect.MakeLTRB(130, 1530, 830, 1690), skia.Paint(AntiAlias=True, BlendMode=_pl, Color4f=_c4("#FFFFFF", .5)))
        nv(c, "T", 300, 1600, 690, t, "len_phai" if t < b else "xoe", mat="cuoi" if t < b else "soc", bong=False); nv(c, "G", 690, 1600, 660, t, "" if t < b else "la_lang", mat="vui" if t < b else "gian", bong=False)
        sv(c, r_(-34, -70, 68, 54, "#8A95A3", 8) + c_(0, 34, 70, "#FFFFFF" if q else "#C9D3DD", 8, 74), 480, 700)
        if q and t > x: [sv(c, p_("M-60 0 Q0 -40 60 0", s="#FFFFFF", v=0), 0, 0)]; [chu(c, "?", X, Y + 10 * math.sin(t * 4 + X), 120, "#4B5A96") for X, Y in ((110, 900), (850, 930), (90, 1260), (880, 1280))]
    loe_trang(c, tat(t, s + .1, .3)); dan_nhan(c, t, b, 480, 1455, "CHÓI!", mau=DO, co=120, den=x); dan_nhan(c, t, x, 480, 1455, "XUNG QUANH TỐI HƠN", mau="#3A3A6E", co=76); toi_goc(c, .6)
VIT = ((250, 860), (330, 740), (450, 720), (530, 800), (520, 910), (620, 980), (800, 930), (770, 1100), (640, 1190), (440, 1180), (350, 1070), (400, 950), (250, 900))
def S5(c, t):                       # đốm nhỏ tự nối thành con vịt
    n = luc(0, "Mắt") - .1; h = luc(0, "hình") - .15; m = May(c, 1 + .012 * t)
    with m.lop(.5): nen_dem(c); dai_ngan_ha(c, t, .35)
    with m.lop(1):
        rd = random.Random(4)
        for i in range(26): x, y = rd.uniform(60, 1020), rd.uniform(480, 1480); sao(c, x, y, .2, i * 20, mo=.8 * _01((t - .03 * i) / .2), sang=.3)
        if t > h: sv(c, p_("M" + " L".join(f"{x} {y}" for x, y in VIT) + " Z", "#FFD66B", 0, them=f'fill-opacity="{.55*em((t-h)/.3):.2f}"'), bong=False)
        k = _01((t - n) / (h - n)) * len(VIT)
        for i in range(len(VIT)):
            a, b = VIT[i], VIT[(i + 1) % len(VIT)]; u = _01(k - i)
            if u > 0: sv(c, p_(f"M{a[0]} {a[1]} L{a[0]+(b[0]-a[0])*u:.1f} {a[1]+(b[1]-a[1])*u:.1f}", s="#FFF3C4", v=8), bong=False)
        for i, (x, y) in enumerate(VIT): sao(c, x, y, .48 * nay((t - .3 - .06 * i) / .25) * (1 + .1 * math.sin(t * 6 + i)), 10 * math.sin(t * 3 + i))
        if t > h: sv(c, p_("M254 846 L150 884 L256 908 Z", "#E8842C", 0) + c_(420, 800, 14, "#1B2550", 0) + p_("M560 1040 Q640 1090 700 1030", s="#1B2550", v=9), bong=False)
    dan_nhan(c, t, luc(0, "nhiều") - .1, 480, 510, "NHIỀU ĐỐM NHỎ", mau=VANG, chu=MUC, co=92, den=n); dan_nhan(c, t, n, 480, 510, "MẮT TỰ NỐI LẠI", mau="#3A56A8", co=92, den=h); dan_nhan(c, t, h, 480, 510, "THÀNH CON VỊT!", mau=XANH, co=92); toi_goc(c, .5)
@lru_cache(None)
def _khung_nha():                                                     # tờ giấy khoét hình mái nhà, nhìn qua thấy ảnh thật
    return lop_svg(p_("M-40 -40 H1120 V1960 H-40 Z M90 1440 V800 L480 520 L870 800 V1440 Z", "#16224F", 0, them='fill-rule="evenodd"') + p_("M90 1440 V800 L480 520 L870 800 V1440 Z", s="#FFD66B", v=12), 1080, 1920, 2.5, 0, k=1.5)
def S6(c, t):                       # Nợ níu bầu trời kéo xuống như kéo rèm, rồi thấy ảnh thật
    k0 = luc(0, "kéo") - .1; d = luc(0, "đèn") - .1; g = luc(0, "rèm") if False else d + .1
    if t < d:
        q = em((t - k0) / max(.4, d - k0 - .05)); m = May(c, kf(t, (0, 1.05), (k0, 1.0, em), (d, 1.06, em)), 540, 960); san_nha(c, m, t)
        with m.lop(1):
            Y = -300 + 1640 * q + 14 * math.sin(t * 14) * (q < 1) * (t > k0); c.save(); lop_giay(c, f"M-300 -900 H1400 V{Y} " + " ".join(f"Q{1300-200*i} {Y+90} {1200-200*i} {Y}" for i in range(8)) + " Z", "#20306B"); p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-400, -900, 1500, Y + 30)); c.clipPath(p); [sao(c, 540 + 520 * math.sin(i * 12.9898 + 1), Y - 60 - 52 * i, .3 + .1 * (i % 3), i * 30, sang=.6) for i in range(28)]; c.restore()
            for x in (300, 660): sv(c, p_(f"M0 -60 V60", s="#FFD66B", v=14) + c_(0, 76, 22, "#FFD66B", 6), x, Y + 90)
            nv(c, "G", 480, 1900 - 160 * (1 - q) * 0, 900, t, "len_troi", mat="cuoi" if t > k0 else "vui", ny=-1.4)
        toi_goc(c, .6); return
    u = t - d; z = kf(t, (d, 1.5), (d + .4, 1.0), (9, 1.06, em)); m = May(c, z, 480 + 60 / z, 1000)
    with m.lop(.6): full(c, "#0D1533"); im = anh_that("shop") if False else _LOP.setdefault("ah", Lop(_sk(Image.open(f"{VD}/anh/shop.png").convert("RGB").resize((1600, 1600), Image.LANCZOS)), 1000, 1000)); dan(c, im, 480, 985, 1.12 + .02 * u); [quang(c, x, y, 160, "#FFC34D", .35 * (.5 + .5 * math.sin(t * 5 + x))) for x, y in ((250, 700), (420, 620), (640, 690), (760, 820), (330, 860), (560, 900))]
    with m.lop(1): dan(c, _khung_nha(), 540, 960)
    with m.lop(1.3): lop_giay(c, "M-300 2300 V1640 Q100 1500 480 1600 T1400 1540 V2300 Z", "#0D1533")
    loe_trang(c, .8 * (1 - u / .3)); dan_nhan(c, t, d + .25, 480, 1440, "ĐÈN LED RỦ RÈM", mau=VANG, chu=MUC, co=100); dan(c, dong_nho("Ảnh thật của shop", 28), 480, 480, em((u - .4) / .2)); toi_goc(c, .4)
def S7(c, t):                       # bốn bước trên cùng một mái hiên
    d, g, h, p = luc(0, "Đo") - .05, luc(0, "Móc") - .1, luc(0, "thả") - .1, luc(0, "cắm") - .1; on = p + .55; q = em((t - on) / .5); m = May(c, kf(t, (0, 1.08), (.3, 1.0), (p, 1.02, em), (p + .25, 1.10), (on, 1.1), (on + .4, 1.0)), kf(t, (p, 540), (p + .25, 600), (on, 600), (on + .4, 540)), kf(t, (p, 960), (p + .25, 1010), (on, 1010), (on + .4, 960)), 0, lac(t, on, .15, 4)); san_nha(c, m, t, q)
    with m.lop(1):
        if q > 0: quang(c, 480, 900, 900, "#FFB52E", .38 * q)
        if t < g + .2: w = 780 * ra((t - d) / .5); sv(c, r_(90, 690, w, 58, VANG, 6) + "".join(p_(f"M{x} 694 V{724 if i%5 else 740}", s=MUC, v=5) for i, x in enumerate(np.arange(104, 90 + w - 8, 26))), 0, 0); dan(c, _hop_do(), 100 + w, 720, .8)
        if t > g: rem(c, t, 70, 70 + 820 * em((t - g) / .35), 690, 640, 13, em((t - h) / .7) if t > h else 0, _01((t - on) / .45))
        if t > g: [sv(c, p_("M0 -34 V0 Q0 26 -22 20", s="#FFD66B", v=11), x, 690) for x in (76, 480, 884) if (x - 70) / 820 < (t - g) / .35]
        sv(c, r_(-66, -66, 132, 132, "#FFF3DA", 18, 0) + r_(-30, -34, 16, 40, "#1B2550", 4, 0) + r_(14, -34, 16, 40, "#1B2550", 4, 0), 800, 1560); X = 800 + 230 * (1 - em((t - p) / .45)); 
        if t > p - .2: sv(c, p_("M0 0 Q160 60 220 -160 T80 -870", s="#3A2C1A", v=9) + r_(-44, -36, 88, 72, "#3A2C1A", 14, 0), X, 1556); tay_minh(c, X + 90, 1610, 1.6, -40, "nam", "G") if t < on + .3 else None
        if q > 0: nv(c, "G", 240, 1640, 600, t, "len_troi", mat="cuoi", ny=-1.2); nv(c, "T", 560, 1640, 620, t, "len_troi", mat="cuoi", ny=-1.2)
    for t0, s, e in ((d, "1. ĐO BỀ NGANG", g), (g, "2. MÓC DÂY NGANG", h), (h, "3. THẢ RỦ XUỐNG", p), (p, "4. CẮM PHÍCH", 9)): dan_nhan(c, t, t0, 480, 500, s, mau="#3A56A8", co=84, den=e)
    toi_goc(c, .5)
@lru_cache(None)
def _hop_do(): return lop_svg(r_(10, 10, 170, 150, DO, 34, 0) + c_(95, 85, 44, "#FFF3DA", 0) + c_(95, 85, 14, "#3A3A6E", 0), 190, 170)
def S8(c, t):                       # mưa giấy, rút phích, rồi trăng ngủ
    b = luc(1, 0); r = luc(1, "rút") - .1; n = luc(1, "Đi") - .1; tat_ = 1 - em((t - r - .25) / .15); m = May(c, kf(t, (0, 1.0), (r, 1.03, em), (r + .2, 1.18), (n, 1.18), (n + .4, 1.0)), 540, kf(t, (r, 960), (r + .2, 1080), (n, 1080), (n + .4, 960))); san_nha(c, m, t, .6 * tat_)
    with m.lop(1):
        toi(c, .28, "#0B1A44"); rem(c, t, 70, 890, 690, 560, 11, 1, 1.0 if tat_ > .5 else 0)
        if t < n: rd = random.Random(3); [sv(c, p_("M0 -34 Q20 4 0 16 Q-20 4 0 -34 Z", "#7FB4E3", 0), rd.uniform(-60, 1100), (rd.uniform(0, 1700) + t * 1300 * rd.uniform(.8, 1.2)) % 1750 + 120, 1.3, 8, bong=False) for _ in range(46)]
        if t < n:
            sv(c, r_(-90, -90, 180, 180, "#FFF3DA", 22, 0) + r_(-40, -46, 20, 54, "#1B2550", 4, 0) + r_(20, -46, 20, 54, "#1B2550", 4, 0), 330, 1400); X = 330 + 270 * em((t - r) / .3); sv(c, p_("M0 0 Q200 30 420 140 T900 60", s="#3A2C1A", v=12) + r_(-60, -48, 120, 96, "#3A2C1A", 18, 0) + (p_("M-60 -18 h-40 M-60 18 h-40", s="#D9A441", v=13) if t > r else ""), X, 1396)
            tay_minh(c, X + 120, 1480, 2.0, -42, "nam", "G") if t > r - .35 else None
            if t < b: nv(c, "T", 700, 1900, 980, t, "gay_co", mat="nghi", ny=-1)
        else: lop_giay(c, "M60 -120 A130 130 0 1 0 60 120 A100 100 0 1 1 60 -120 Z", "#FFD66B", 730, 640, nay((t - n) / .4)); [chu(c, "z", 430 + 60 * i + 8 * math.sin(t * 3 + i), 1180 - 70 * i, 60 + 16 * i, "#FFFFFF") for i in range(3)]; nv(c, "G", 300, 1610, 640, t, "om", mat="met"); nv(c, "T", 640, 1610, 660, t, "om", mat="met")
    dan_nhan(c, t, .1, 480, 510, "MƯA THÌ SAO?", mau="#3A56A8", co=96, den=b + .1); dan_nhan(c, t, b + .15, 480, 510, "CHƯA CHẮC CHỐNG NƯỚC", mau=DO, co=70, den=r); dan_nhan(c, t, r, 480, 510, "RÚT PHÍCH LIỀN", mau=DO, co=96, den=n); dan_nhan(c, t, n, 400, 510, "ĐI NGỦ: TẮT", mau="#3A56A8", co=96); toi_goc(c, .6)
def S9(c, t):                       # sân đầy sao, kêu mua, rồi thu lại thành con mắt trong ống nhòm
    n = luc(0, "Ai") - .1; e = SC_LEN[K.get(9, 0)]; z0 = e - .55
    if t > z0 + .28: M0(c, 0.0); return
    m = May(c, kf(t, (0, 1.15), (.45, 1.0), (z0, 1.04, em))); san_nha(c, m, t, 1)
    with m.lop(1): quang(c, 480, 900, 1000, "#FFB52E", .4); [sao(c, 80 + (i * 197) % 900, 480 + (i * 71) % 160, .3, t * 20 + i * 30) for i in range(7)]; rem(c, t, 40, 920, 680, 620, 15, 1, 1, rong=1.15); nv(c, "G", 270, 1640, 700, t, "xoe" if t > n else "len_troi", mat="cuoi", dt="nhun"); nv(c, "T", 680, 1640, 720, t, "len_troi", mat="cuoi", dt="nhun")
    keu_mua(c, t, luc(0, "giỏ") - .1, 430, 1400) if t < n else None; dan_nhan(c, t, n, 480, 500, "AI BỊ MẤT SAO?", mau="#3A56A8", co=92); quang_cao(c); toi_goc(c, .4)
    if t > z0: R = 1300 * (1 - em((t - z0) / .28)); p = skia.Path(); p.setFillType(skia.PathFillType.kInverseWinding); p.addCircle(480, 860, max(1, R)); c.drawPath(p, skia.Paint(AntiAlias=True, Color4f=_c4("#070B1E")))
# ---------- cảnh mới của bản 'c' ----------
@lru_cache(None)
def _anh_shop(): return Lop(_sk(Image.open(f"{VD}/anh/shop.png").convert("RGB").resize((1600, 1600), Image.LANCZOS)), 1000, 1000)
def M0(c, t):                       # hai bàn tay níu bầu trời sao giật xuống, sau lưng là sân nhà sáng rực
    k0 = L0(0, "kéo") - .1; s = L0(0, "xuống") + .1; q = em((t - k0) / (s - k0)); m = May(c, kf(t, (0, 1.12), (k0, 1.16, em), (s, 1.0, em), (9, 1.05, em)), 540, 960, 0, rung_(t, (0, .4, 10), (s, .35, 16))); san_nha(c, m, t, 1)
    with m.lop(1):
        quang(c, 480, 900, 1000, "#FFB52E", .4); rem(c, t, 40, 920, 680, 640, 15, 1, 1, rong=1.15)
        if t > s - .2: nv(c, "G", 480, 1640, 820, t, "len_troi", mat="cuoi", dt="nhun")
        Y0 = 1180 + 26 * math.sin(t * 22) * (t < k0); Y = Y0 + 3600 * q; T_ = Y - 2700
        c.save(); lop_giay(c, f"M-300 {T_} H1400 V{Y} " + " ".join(f"Q{1300-200*i} {Y+110} {1200-200*i} {Y}" for i in range(8)) + " Z", "#1B2A6B"); p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-400, T_, 1500, Y + 20)); c.clipPath(p); rd = random.Random(5)
        for i in range(60): sao(c, 40 + (i * 233) % 1010, Y - 90 - 44 * i - 30 * math.sin(i * 3.1), (.34, .6, .95)[i % 3], 14 * math.sin(t * 3 + i), sang=.8)
        c.restore(); lop_giay(c, f"M-300 {Y-16} " + " ".join(f"Q{-200+200*i} {Y+94} {-100+200*i} {Y-16}" for i in range(8)) + f" V{Y+26} " + " ".join(f"Q{1200-200*i} {Y+136} {1100-200*i} {Y+26}" for i in range(8)) + " Z", "#FFD66B")
        if Y < 2300: [(c.save(), c.translate(x, Y + 40), c.scale(z, 1), tay_minh(c, 0, 0, 2.3, 8, "nam", "G"), c.restore()) for x, z in ((230, 1), (730, -1))]
    dan_nhan(c, t, -.3, 480, 560, "KÉO TRỜI XUỐNG SÂN!", mau=DO, co=86, den=s); dan_nhan(c, t, s + .05, 480, 540, "SÁNG RỰC!", mau=VANG, chu=MUC, co=130); toi_goc(c, .4)
def M1(c, t):                       # Đời hết hồn, rồi ảnh thật choán hết khung
    b = luc(1, 0) - .05; d = luc(1, "Đèn") - .12
    if t < d:
        m = May(c, kf(t, (0, 1.25), (.2, 1.0), (b, 1.03, em), (b + .16, 1.18)), 540, kf(t, (b, 960), (b + .16, 1040))); san_nha(c, m, t, 1)
        with m.lop(1): quang(c, 480, 900, 1000, "#FFB52E", .4); rem(c, t, 40, 920, 680, 560, 15, 1, 1, rong=1.15); nv(c, "T", 250, 1640, 860, t, "la_lang" if t < b else "xoe", mat="soc", nx=1); nv(c, "G", 710, 1640, 820, t, "tay_hong" if t < b else "len_troi", mat="cuoi", nx=-1); sv(c, "".join(p_("M0 -34 L10 -10 L34 0 L10 10 L0 34 L-10 10 L-34 0 L-10 -10 Z", "#FFD66B", 6, them=f'transform="translate({x} {y})"') for x, y in ((610, 1330), (700, 1290), (790, 1340))), 0, 0)
        dan_nhan(c, t, .02, 480, 540, "ĂN CẮP SAO?!", mau=DO, co=112, den=b); dan_nhan(c, t, b, 480, 540, "MUA CHỚ!", mau=XANH, co=130); toi_goc(c, .4); return
    u = t - d; z = kf(t, (d, 1.7), (d + .35, 1.12, ra), (9, 1.22, em)); m = May(c, z, 480 + 60 / z, 1000, 0, lac(t, d + .1, .35, 16))
    with m.lop(.6): full(c, "#0D1533"); dan(c, _anh_shop(), 480, 985, 1.16 + .03 * u); [quang(c, x, y, 170, "#FFC34D", .4 * (.5 + .5 * math.sin(t * 5 + x))) for x, y in ((250, 700), (420, 620), (640, 690), (760, 820), (330, 860), (560, 900))]
    with m.lop(1): dan(c, _khung_nha(), 540, 960)
    with m.lop(1.3): lop_giay(c, "M-300 2300 V1640 Q100 1500 480 1600 T1400 1540 V2300 Z", "#0D1533")
    giay_mau(c, t, d + .1); loe_trang(c, .9 * (1 - u / .3)); dan_nhan(c, t, d + .15, 480, 1400, "ĐÈN LED RỦ RÈM", "Ảnh thật của shop", mau=VANG, chu=MUC, co=104); toi_goc(c, .3)
def M5(c, t):                       # nhìn ảnh thật qua cửa sổ giấy, máy lia dọc màn đèn
    r = luc(0, "rủ") - .1; h = luc(0, "màn") - .1; m = May(c, kf(t, (0, 1.12), (.35, 1.0), (9, 1.05, em)))
    with m.lop(.6): full(c, "#0D1533"); dan(c, _anh_shop(), 480 + kf(t, (0, 230), (r, -60, em), (9, -120, em)), kf(t, (0, 1180), (r, 1080, em), (h, 960, em)), kf(t, (0, 1.9), (r, 1.7, em), (h, 1.12, em))); [quang(c, 130 + (i * 173) % 720, 620 + (i * 97) % 480, 90, "#FFD98A", .5 * max(0, math.sin(t * 5 + i * 1.7))) for i in range(14)]
    with m.lop(1): lop_giay(c, "M-400 -400 H1500 V2500 H-400 Z M70 600 V1420 H890 V600 Q480 520 70 600 Z", "#16224F") if False else sv(c, p_("M-400 -400 H1500 V2500 H-400 Z M70 610 V1430 H890 V610 Q480 520 70 610 Z", "#20306B", 0, them='fill-rule="evenodd"') + p_("M70 610 V1430 H890 V610 Q480 520 70 610 Z", s="#FFD66B", v=14)); [sao(c, x, y, k, 12 * math.sin(t * 2 + x)) for x, y, k in ((90, 1530, .5), (300, 1580, .35), (640, 1560, .45), (880, 1520, .55), (960, 760, .4))]; nv(c, "G", 250, 1900, 620, t, "len_troi", mat="cuoi", ny=-1.4); nv(c, "T", 700, 1900, 640, t, "len_troi", mat="cuoi", ny=-1.4)
    dan_nhan(c, t, luc(0, "đốm") - .1, 480, 510, "ĐỐM NHỎ LI TI", mau="#3A56A8", co=100, den=h); dan_nhan(c, t, h, 480, 510, "THÀNH MÀN SAO!", mau=VANG, chu=MUC, co=94); toi_goc(c, .4)
CM = {1: ("pha", lambda A, B, p: loe(A, B, p, (255, 226, 150)), .06, .3), 2: ("pha", lambda A, B, p: xep_man(A, B, p), .15, .4), 3: None, 5: ("pha", lambda A, B, p: chum_sao(A, B, p), .2, .4), 4: ("doc", 1)}
CHUYEN.clear(); CHUYEN.update({v: CU[k] for k, v in K.items() if k in CU and v}); CHUYEN.update(CM); [CHUYEN.pop(k) for k in list(CHUYEN) if CHUYEN[k] is None]
het([M0, M1, S3, S4, S5, M5, S7, S8, S9])
