"""Mút Mastige: "Đứa nào uống trộm kem nền". Tiệm nước màu kẹo, bắt trộm bằng camera; cục mút khô là khách khát nước, cho uống nước trước thì bớt uống kem."""
import os
NGHI = {(2, 'cuoi'): 0.45, (3, 'cuoi'): 0.5, (4, 'cuoi'): 0.4, (5, 'cuoi'): 0.4, (6, 'cuoi'): 0.5, (7, 1): 0.05, (7, 'cuoi'): 0.4, (8, 'cuoi'): 0.9, (0, 'cuoi'): 0.25, (1, 'cuoi'): 1.0}
exec(open(os.environ.get("DAU_PHIM", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/dau_phim.py"), encoding="utf-8").read())
K = {3: 2, 4: 3, 5: 4, 6: 5, 7: 6, 8: 7, 9: 8}; TEM = ('MÚT MASTIGE', '41', '#D8505F')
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

def rem_keo(A, B, p):                                                 # mái hiên sọc kẹo kéo xuống rồi cuốn lên
    im = (A if p < .5 else B).copy(); q = 1 - abs(2 * p - 1); h = int(2050 * em(min(1, q * 1.15))); d = ImageDraw.Draw(im)
    for i in range(6): x = i * 180; mm = _hex("#FF9EB5" if i % 2 == 0 else "#FFF8EC")[:3]; d.rectangle([x, 0, x + 180, max(0, h - 90)], fill=mm); d.ellipse([x, h - 180, x + 180, h], fill=mm)
    return im
def nhieu_song(A, B, p):                                              # màn hình camera rè rồi bắt được hình
    im = np.asarray((A if p < .45 else B).convert("RGB")).copy(); q = 1 - abs(2 * p - .9) / .9; rs = np.random.RandomState(int(p * 40))
    for y in range(0, 1920, 48): im[y:y + 48] = np.roll(im[y:y + 48], int(rs.randn() * 150 * max(0, q)), 1)
    if q > .45: im = (im * .45 + rs.randint(0, 255, (480, 270, 1), np.uint8).repeat(4, 0).repeat(4, 1) * .55).astype(np.uint8)
    return Image.fromarray(im)
def giot(A, B, p): return chay_nuoc(A, B, p, "#E9B98A", 1.3)
CU = dict({1: ("pha", nhieu_song, .15, .35), 2: ("pha", lambda A, B, p: loe(A, B, p), .06, .3), 3: ("chui", 480, 1130), 4: ("pha", giot, .1, .45), 5: ("pha", rem_keo, .3, .4), 6: ("quet", -1), 7: ("chui", 480, 1000), 8: ("pha", lambda A, B, p: dai_cheo(A, B, p, ("#9AE0D0", "#FFF2B3", "#C9B7F2")), .05, .45), 9: ("pha", rem_keo, .3, .4)})
# ---------- màu kẹo và đồ vật ----------
KEM_N, KEM_D = "#E9B98A", "#C98F5C"
def soc(c, a, b, w=120, x0=-600, y0=-600, y1=2600): full(c, a); [c.drawRect(skia.Rect.MakeLTRB(x, y0, x + w, y1), skia.Paint(Color4f=_c4(b))) for x in range(x0, 1800, 2 * w)]
def hien(c, y=520, w=1100, m1="#FF9EB5", m2="#FFF8EC"):               # mái hiên sọc
    for i in range(9): X = -60 + 135 * i; mm = m1 if i % 2 else m2; sv(c, p_(f"M{X} {y-230} H{X+135} V{y-40} A67 60 0 0 1 {X} {y-40} Z", mm, 9), bong=False)
def quay_(c, y=1360, mau="#9AE0D0"): sv(c, r_(-200, y, 1500, 1200, mau, 0, 11) + r_(-220, y - 40, 1540, 74, "#FFF8EC", 20, 11) + "".join(p_(f"M{x} {y+90} V{y+700}", s="#7CCBB9", v=9) for x in range(-100, 1200, 130)))
def mut(c, x, y, k, t, mat="khat", no=0.0, mau="#EBA393", rot=0.0, chan=True, uot=0.0, rau=False, tay=0):      # cục mút khô; no 0..1: uống no kem tới đâu; uot: uống no nước
    w = 1 + .32 * max(no, uot); c.save(); c.translate(x, y); c.rotate(rot + 1.5 * math.sin(t * 3)); c.scale(k, k); m2 = _tron(mau, KEM_N, no * .75) if uot <= 0 else _tron(mau, "#F08C80", uot)
    if chan: sv(c, "".join(p_(f"M{s*62} 190 V262 h{34*s}", s=MUC, v=26) for s in (-1, 1)))
    if tay: g = 14 * math.sin(t * 10); sv(c, "".join(p_(f"M{s*168*w:.0f} 60 Q{s*250*w:.0f} {60+g} {s*230*w:.0f} {-30+g}", s=MUC, v=24) for s in (-1, 1)))
    c.save(); c.scale(w, 1 + .1 * max(no, uot)); sv(c, p_("M0 -300 C60 -190 210 -90 200 60 C194 170 100 220 0 220 C-100 220 -194 170 -200 60 C-210 -90 -60 -190 0 -300 Z", m2, 12)); rd = random.Random(9)
    for i in range(24): a, r = rd.uniform(0, 6.28), rd.uniform(.35, .92); X, Y = 176 * r * math.cos(a), 30 + 176 * r * math.sin(a) * (1 if math.sin(a) > 0 else 1.25); sv(c, c_(0, 0, rd.uniform(8, 17), _tron("#B86A5C", KEM_D, no) if uot <= 0 else "#7FC8E8", 0, rd.uniform(6, 13)), X, Y, bong=False) if abs(X) > 96 or Y > 120 or Y < -60 else None
    c.restore(); b = ""
    for s in (-1, 1):
        X = s * 58
        if mat == "khat": b += c_(X, -10, 37, "#FFFFFF", 8) + c_(X + 9, 0, 14, MUC, 0) + p_(f"M{X-40*s} -62 L{X+34*s} -48", s=MUC, v=11)
        elif mat == "ranh": b += c_(X, -6, 35, "#FFFFFF", 8) + p_(f"M{X-37} -6 A37 37 0 0 1 {X+37} -6 Z", m2, 8) + c_(X + 10, 8, 12, MUC, 0)
        elif mat == "no": b += p_(f"M{X-32} -4 q32 -40 64 0", s=MUC, v=12)
        elif mat == "so": b += c_(X, -10, 42, "#FFFFFF", 8) + c_(X, -8, 9, MUC, 0)
        else: b += p_(f"M{X-30} -8 q30 24 60 0", s=MUC, v=11) + p_(f"M{X-30} -40 h60", s=MUC, v=7)
    b += {"khat": c_(0, 82, 34, "#7A2436", 9, 40) + p_("M-14 98 Q-18 176 4 178 Q26 172 14 98 Z", "#FF8FA0", 7), "ranh": p_("M-54 66 Q10 100 58 52", s=MUC, v=12), "no": p_("M-52 56 Q0 130 52 56 Z", "#7A2436", 9), "so": c_(0, 84, 22, "#7A2436", 8, 30), "gia": p_("M-30 74 q15 -16 30 0 t30 0", s=MUC, v=10)}[mat]
    if rau: b += p_("M-80 110 Q-70 250 0 300 Q70 250 80 110 Q40 150 0 126 Q-40 150 -80 110 Z", "#FFFFFF", 9)
    sv(c, b, bong=False); c.restore()
def _tron(a, b, k): A, B = _hex(a), _hex(b); return "#%02X%02X%02X" % tuple(int(A[i] + (B[i] - A[i]) * _01(k)) for i in range(3))
def chai_kem(c, x, y, k, muc_=1.0, rot=0): sv(c, r_(-90, -170, 180, 330, "#FFFFFF", 34, 11) + r_(-74, 146 - 296 * muc_, 148, 296 * muc_, KEM_N, 24, 0) + r_(-90, -170, 180, 330, "none", 34, 11) + r_(-54, -262, 108, 96, "#2B2F45", 16, 10) + r_(-60, -60, 120, 92, "#FFF8EC", 12, 7) + p_("M58 -130 V60", s="#FFFFFF", v=12), x, y, k, rot); chu(c, "KEM", x, y - 30 * k, 36 * k, MUC, 1, rot); chu(c, "NỀN", x, y + 6 * k, 36 * k, MUC, 1, rot)
def cuc_kem(c, x, y, k): sv(c, p_("M-150 44 Q-168 6 -108 2 Q-84 -40 -22 -42 Q24 -44 58 -26 Q112 -22 120 8 Q170 12 148 44 Q0 74 -150 44 Z", KEM_N, 11) + p_("M-70 -4 Q-34 -24 14 -20", s="#FFE3C4", v=13) + c_(82, 14, 9, "#FFE3C4", 0), x, y, k)
@lru_cache(None)
def _mat_g(mat):
    def f(q):
        q.translate(540, 640); q.scale(3.0, 3.0); p = khop.tu_the(mat=mat); cx, cy = khop.MAT_TAM["G"]; q.translate(-cx, -cy); khop.dau(q, "G", p, khop.Bien())
    return ve_lop(("matg", mat), 1080, 1280, f, 1)
def mat_can(c, x, y, k, mat="vui", loang=0.0, deu=0.0):               # mặt Nợ cận; loang: nền loang lổ; deu: nền mỏng đều
    c.save(); c.translate(x, y); c.scale(k, k); dan(c, _mat_g(mat), 0, 0)
    if loang > 0:
        for i, (X, Y, r) in enumerate(((-205, 120, 66), (-120, 215, 46), (120, 190, 74), (215, 90, 54), (20, 250, 40), (-10, -95, 44), (170, 10, 26))):
            q = skia.Path(); P = [(X + r * (1 + .28 * math.sin(a * 5 + i)) * math.cos(a), Y + .8 * r * (1 + .28 * math.cos(a * 4 + i * 2)) * math.sin(a)) for a in np.arange(0, 6.28, .2)]; q.addPoly([skia.Point(*z) for z in P], True); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4("#D99A66", .92 * loang))); c.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color4f=_c4("#A96F40", .8 * loang)))
    if deu > 0: [quang(c, X, Y, 150, "#FFF1DE", .6 * deu) for X, Y in ((-180, 120), (170, 90))]
    c.restore()

def S0(c, t):                       # áp sát ống hút hút cạn chai kem, lùi ra: Nợ nổi điên giữa tiệm
    a = luc(0, "trộm", K.get(0, 0)) - .15; z = kf(t, (0, 2.5), (a, 2.3, em), (a + .3, 1.0), (9, 1.06, em)); m = May(c, z, kf(t, (0, 330), (a, 330), (a + .3, 540)), kf(t, (0, 1090), (a, 1090), (a + .3, 960)), 0, lac(t, a + .3, .3, 12)); mu = max(.04, .5 - .45 * t / a) if t < a else .04
    with m.lop(1):
        soc(c, "#FFE3EA", "#FFD3DE"); hien(c, 640); quay_(c, 1440); c.save(); chai_kem(c, 330, 1210, 1.25, mu); sv(c, p_("M20 130 L90 -330 L210 -370", s=MUC, v=34) + p_("M20 130 L90 -330 L210 -370", s="#FFFFFF", v=20) + p_("M20 130 L90 -330 L210 -370", s=DO, v=20, them='stroke-dasharray="24 24"'), 366, 1190, 1, bong=False); c.restore()
        nv(c, "G", 730, 1720, 860, t, "la_lang", mat="gian", nx=-1) if t > a - .05 else None; quay2 = r_(-200, 1480, 1500, 1000, "#9AE0D0", 0, 0); sv(c, r_(-220, 1430, 1540, 80, "#FFF8EC", 20, 11) + quay2, bong=False)
        if t < a: [c.drawCircle(376 + 70 * u + 6 * math.sin(i), 1290 - 460 * u, 9, skia.Paint(AntiAlias=True, Color4f=_c4(KEM_D))) for i in range(6) for u in [(t * 2.2 + i / 6) % 1]]
    dan_nhan(c, t, .03, 520, 520, "RỘT RỘT RỘT", mau="#C98F5C", co=92, den=a); dan_nhan(c, t, a + .1, 480, 500, "ĐỨA NÀO UỐNG TRỘM?", mau=DO, co=84); toi_goc(c, .2)
def S1(c, t):                       # màn hình camera: nặn cục bự, mút chấm, lên mặt chút xíu
    n, s_, l = luc(0, "nặn") - .1, luc(0, "mà") - .15, luc(0, "lên") - .1; m = May(c, kf(t, (0, 1.1), (.3, 1.0), (9, 1.05)))
    with m.lop(1):
        full(c, "#2B2F45"); sv(c, r_(20, 470, 920, 960, "#CFEFE2", 30, 14)); c.save(); c.clipRect(skia.Rect.MakeLTRB(28, 478, 932, 1422)); full(c, "#CFEFE2"); [c.drawRect(skia.Rect.MakeXYWH(0, y, 1100, 5), skia.Paint(Color4f=_c4("#5B8A7A", .22))) for y in range(470, 1430, 16)]
        sv(c, r_(-100, 1220, 1300, 500, "#B9DDCB", 0, 9), bong=False)
        if t < s_:
            k = ra((t - n) / .4); chai_kem(c, 480, 860 + 20 * math.sin(t * 14) * (t > n), 1.15, .7, 180 if False else 0); sv(c, p_("M-150 40 Q0 90 150 40 L120 90 H-120 Z", "#FFFFFF", 10), 480, 1230, 1.4); cuc_kem(c, 480, 1230, 1.3 * k) if k > .02 else None; mut(c, 830, 1150, .55, t, "ranh", 0)
        else:
            u = t - s_; e = em(u / .5); mat_can(c, 330, 960, .62, "nghi"); no = em(u / .8); x = 900 - 300 * abs(math.sin(u * 5)) * (t < l + .4); mut(c, x, 1090, .6, t, "no", no, chan=False)
            if t > l: [sv(c, c_(0, 0, 11, KEM_N, 6), X, Y, nay((t - l) / .3)) for X, Y in ((220, 1040), (243, 1062), (415, 1036))]; vong_song(c, t, l + .1, 235, 1050, 70, DO)
        c.restore(); sv(c, c_(80, 535, 19, DO, 7), bong=False) if t % .8 < .5 else None; chu(c, "REC", 160, 535, 50, MUC); chu(c, "CAM 01   06:42 SÁNG", 640, 1380, 44, MUC)
    dan_nhan(c, t, n, 480, 640, "NẶN RA: MỘT CỤC", mau="#C98F5C", co=78, den=s_); dan_nhan(c, t, l, 480, 640, "LÊN MẶT: CHÚT XÍU", mau=DO, co=76); toi_goc(c, .3)
def S2(c, t):                       # xếp hàng nhận dạng: cọ, bông phấn, cục mút khô; đèn rọi trúng
    a = luc(0, "nó") - .1; b = luc(0, "Cục") - .1; m = May(c, kf(t, (0, 1.0), (b, 1.02, em), (b + .18, 1.5), (9, 1.58, em)), kf(t, (b, 540), (b + .18, 540)), kf(t, (b, 960), (b + .18, 1080)), 0, lac(t, b, .3, 12))
    with m.lop(1):
        full(c, "#D9D0F2"); [(sv(c, p_(f"M-600 {y} H1700", s="#B7A9E3", v=8), bong=False), chu(c, f"{h} cm", 90, y - 34, 40, "#8A78C9")) for y, h in ((740, 12), (900, 9), (1060, 6), (1220, 3))]; sv(c, r_(-600, 1400, 2300, 900, "#B7A9E3", 0, 10), bong=False)
        sv(c, r_(-26, -60, 52, 260, "#8A5E3B", 20, 10) + r_(-44, -130, 88, 90, "#C9D3DC", 10, 10) + p_("M-60 -124 Q-90 -300 0 -340 Q90 -300 60 -124 Z", "#F7C9D3", 10) + "".join(c_(s * 22, -220, 13, "#FFFFFF", 6) + c_(s * 22, -218, 5, MUC, 0) for s in (-1, 1)) + c_(0, -180, 9, MUC, 0), 150, 1250, .95); sv(c, c_(0, 0, 130, "#FFF2B3", 11) + c_(0, 0, 100, "#FFE58A", 0) + p_("M-60 -110 Q0 -160 60 -110", s="#F2A7B8", v=30) + "".join(c_(s * 40, -10, 17, "#FFFFFF", 7) + c_(s * 40, -8, 7, MUC, 0) for s in (-1, 1)) + p_("M-22 48 Q0 34 22 48", s=MUC, v=9), 820, 1290, .95)
        if t > a: toi(c, .5, "#2B1B4D"); q = skia.Path(); q.addPoly([skia.Point(400, 300), skia.Point(560, 300), skia.Point(790, 1450), skia.Point(170, 1450)], True); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4("#FFF6D0", .75)))
        mut(c, 480, 1190, .85, t, "ranh" if t < a else "so", .8); sv(c, r_(-150, -46, 300, 92, "#FFFFFF", 14, 9), 480, 1360, .86); chu(c, "SỐ 02", 480, 1360, 62, MUC)
        nv(c, "T", 800, 1720, 600, t, "chi_trai", mat="gian", nx=-1) if a - .1 < t < b else None
    dan_nhan(c, t, a, 480, 500, "LÀ NÓ!", mau=DO, co=140, den=b); dan_nhan(c, t, b, 480, 500, "CỤC MÚT KHÔ", mau=DO, co=118); toi_goc(c, .3)
LO = None
def _lo():
    global LO
    if LO is None: rd = random.Random(12); LO = [(60 + 118 * (i % 8) + rd.uniform(-20, 20) + 40 * ((i // 8) % 2), 850 + 104 * (i // 8) + rd.uniform(-14, 14), rd.uniform(34, 50)) for i in range(48)]
    return LO
def bung(c, t, kem=0.0, nuoc=0.0, mau="#F2B3A5"):                     # mặt cắt trong bụng mút: lỗ, kem hoặc nước chảy vô từ trên
    full(c, "#FFF2B3"); sv(c, r_(-300, 780, 1700, 1500, mau, 0, 13), bong=False); L = _lo()
    for i, (x, y, r) in enumerate(L):
        if i % 8 < 7: X2, Y2, _ = L[i + 1]; sv(c, p_(f"M{x:.0f} {y:.0f} L{X2:.0f} {Y2:.0f}", s="#C97F70", v=26), bong=False)
        if i + 8 < len(L) and i % 2 == 0: X2, Y2, _ = L[i + 8]; sv(c, p_(f"M{x:.0f} {y:.0f} L{X2:.0f} {Y2:.0f}", s="#C97F70", v=24), bong=False)
    for i, (x, y, r) in enumerate(L):
        d = (y - 830) / 560; k = _01((kem * 1.5 - d) * 3); n = _01((nuoc * 1.5 - d) * 3); c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color4f=_c4(MUC))); c.drawCircle(x, y, r - 7, skia.Paint(AntiAlias=True, Color4f=_c4("#9A5548")))
        if n > 0: c.save(); q = skia.Path(); q.addCircle(x, y, r - 7); c.clipPath(q, True); c.drawRect(skia.Rect.MakeLTRB(x - r, y + r - 2 * r * n + 4 * math.sin(t * 6 + i), x + r, y + r), skia.Paint(Color4f=_c4("#7FD0F0"))); c.restore(); c.drawCircle(x - r * .3, y - r * .3, r * .16, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", n)))
        if k > 0: c.save(); q = skia.Path(); q.addCircle(x, y, r - 7); c.clipPath(q, True); c.drawRect(skia.Rect.MakeLTRB(x - r, y + r - 2 * r * k + 4 * math.sin(t * 6 + i), x + r, y + r), skia.Paint(Color4f=_c4(KEM_N))); c.restore()
def S3(c, t):                       # chui vô bụng: toàn lỗ, há miệng, gặp kem là hút cái rột
    k_, g, h = luc(0, "Khô") - .1, luc(0, "gặp") - .15, luc(0, "hút") - .1; q = _01((t - h) / .9); m = May(c, kf(t, (0, 1.15), (.4, 1.0), (h, 1.03, em), (h + .3, 1.1), (9, 1.12)), 480, 1000, 0, lac(t, h + .1, .7, 9))
    with m.lop(1):
        bung(c, t, q)
        if t < h: [sv(c, p_("M-14 0 Q0 -10 14 0 Q0 26 -14 0 Z", "#7A2436", 0), x, y + 8, 1 + .3 * math.sin(t * 9 + i), bong=False) for i, (x, y, r) in enumerate(_lo()) if i % 3 == 0 and t > k_]
        if t > g: Y = 640 + 30 * math.sin(t * 5) if t < h else 640 + 160 * q; cuc_kem(c, 480, Y + 60, 1.8 * (1 - .95 * q)) if q < .97 else None
        if h < t < h + 1: [sv(c, p_("M0 -40 V40 M-22 16 L0 44 L22 16", s=KEM_D, v=17), 150 + 165 * i, 840 + 70 * ((t * 3 + i * .3) % 1), 1, bong=False) for i in range(5)]
    dan_nhan(c, t, .1, 480, 490, "TRONG BỤNG TOÀN LỖ", mau="#C97F70", co=80, den=k_); dan_nhan(c, t, k_, 480, 490, "KHÁT QUÁ!", mau="#F2A02B", co=128, den=h); dan_nhan(c, t, h, 480, 490, "RỘT!!!", mau=DO, co=150); dan(c, dong_nho("Hình minh họa ruột miếng mút", 28), 480, 1460); toi_goc(c, .25)
def S4(c, t):                       # cục mút phưỡn bụng ợ; mặt Nợ loang lổ cạnh bức tường tróc
    l = luc(0, "còn") - .1; g = luc(0, "tường") - .15; m = May(c, kf(t, (0, 1.12), (.3, 1.0), (l - .01, 1.03), (l, 1.2), (l + .3, 1.0), (g, 1.0)), 540, 960)
    with m.lop(1):
        if t < l:
            soc(c, "#C9F0E6", "#B5E6DA"); sv(c, p_("M-360 60 Q-330 -190 0 -190 Q330 -190 360 60 V200 H-360 Z", "#FF9EB5", 13) + r_(-400, 0, 130, 230, "#FFB8C8", 50, 12) + r_(270, 0, 130, 230, "#FFB8C8", 50, 12), 480, 1330); mut(c, 480, 1190, 1.05, t, "no", 1, chan=False, tay=1); no_sao(c, t, luc(0, "nê") - .1, 750, 760, "ỢỢỢ!", "#C98F5C", 140)
        elif t < g: soc(c, "#C9B7F2", "#BDA8EC"); mat_can(c, 480, 1010, 1.05, "buon", ra((t - l) / .3))
        else:
            soc(c, "#C9B7F2", "#BDA8EC"); u = ra((t - g) / .3); mat_can(c, 480 - 250 * u, 1040, 1.05 - .42 * u, "buon", 1); c.save(); c.translate(1100 * (1 - u), 0); sv(c, r_(500, 660, 430, 740, "#F2D9A0", 10, 13)); rd = random.Random(2)
            for i, (X, Y, s) in enumerate(((610, 800, 90), (820, 900, 70), (680, 1080, 110), (850, 1230, 80), (580, 1290, 60))): P = " L".join(f"{X + s*(1+.3*math.sin(a*5+i))*math.cos(a):.0f} {Y + s*.8*(1+.3*math.cos(a*4+i))*math.sin(a):.0f}" for a in np.arange(0, 6.28, .4)); sv(c, p_("M" + P + " Z", "#B98A5E", 8) + p_(f"M{X-20} {Y-s*.7} l30 40 l-16 34", s="#8A5E3B", v=6), bong=False)
            [sv(c, p_("M-16 -10 L14 -16 L20 10 L-8 18 Z", "#F2D9A0", 7), 560 + 80 * i, 900 + 560 * ((t * .8 + i * .27) % 1), 1, t * 200 + i * 50) for i in range(5)]; c.restore(); chu(c, "=", 484, 1040, 150, MUC, u)
    dan_nhan(c, t, .1, 480, 500, "NÓ NO NÊ", mau="#C98F5C", co=120, den=l); dan_nhan(c, t, l, 480, 490, "MẶT LOANG LỔ", mau=DO, co=112, den=g); dan_nhan(c, t, g, 480, 490, "TƯỜNG TRÓC SƠN", mau=DO, co=100); toi_goc(c, .25)
def S5(c, t):                       # quầy nước: mời ly nước; hiên kéo lên, mút thật ra mắt cạnh hộp
    w = luc(0, "mời") - .1; n = 99.0; m = May(c, kf(t, (0, 1.08), (.3, 1.0), (9, 1.05, em)), 540, 960, 0, lac(t, n + .2, .3, 12))
    with m.lop(1):
        if t < n:
            soc(c, "#FFF2B3", "#FFEB99"); hien(c, 640, m1="#9AE0D0"); u = ra((t - w) / .35); mut(c, 290, 1210, .82, t, "khat" if t < w + .7 else "no", 0, chan=False, uot=_01((t - w - .5) / .6)); nv(c, "G", 770, 1760, 780, t, "chi_trai", mat="vui", nx=-1); quay_(c, 1430, "#FF9EB5"); X = 640 - 110 * u; lv = 1 - .85 * _01((t - w - .4) / .7); sv(c, p_("M-70 -130 H70 L54 110 H-54 Z", "#FFFFFF", 11) + p_(f"M{-66+14*(1-lv):.0f} {-100+200*(1-lv):.0f} H{66-14*(1-lv):.0f} L50 100 H-50 Z", "#7FD0F0", 0) + p_("M-70 -130 H70 L54 110 H-54 Z", "none", 11) + p_("M10 60 L-40 -230 L-130 -250", s=MUC, v=26) + p_("M10 60 L-40 -230 L-130 -250", s="#FFFFFF", v=13), X, 1290, 1)
        else:
            full(c, "#C9F0E6"); [sv(c, c_(0, 0, 60, "#FFFFFF", 0), 100 + 190 * (i % 6) - 95 * ((i // 6) % 2), 480 + 190 * (i // 6), 1, bong=False) for i in range(42)]; quang(c, 480, 960, 560, "#FFFFFF", .9); q = nay((t - n) / .4, 1.2); hang(c, "41b", 700, 1000 + 1100 * (1 - q), 400, 5); hang(c, "41", 290, 1050 - 1200 * (1 - ra((t - n - .1) / .25)), 390, -6 + 3 * math.sin(t * 2.4)); giay_mau(c, t, n + .25)
    dan_nhan(c, t, .1, 480, 510, "TRƯỚC KHI XÀI", mau="#C98F5C", co=70, den=w); dan_nhan(c, t, w, 480, 510, "MỜI UỐNG NƯỚC!", mau="#3E9FC4", co=100, den=n); dan_nhan(c, t, n + .2, 480, 490, "MÚT MASTIGE", mau=DO, co=120); dan(c, dong_nho("Ảnh thật của shop", 28), 480, 1450, em((t - n) / .2)) if t > n else None; toi_goc(c, .2)
def S6(c, t):                       # ba bước với cục mút thật: nhúng, bóp, chấm; gạch bỏ quẹt
    b, d, q_ = luc(0, "Bóp") - .12, luc(0, "Rồi") - .1, luc(0, "đừng") - .12; m = May(c, 1 + .012 * t)
    with m.lop(1):
        if t < b:
            soc(c, "#BFE6F7", "#AEDCF2"); u = em((t - .1) / .4); no = em((t - luc(0, "nở") + .3) / .5); hang(c, "41", 480, 700 + 330 * u, 330 * (1 + .35 * no), 0); sv(c, p_("M-360 -100 H360 Q340 230 160 250 H-160 Q-340 230 -360 -100 Z", "#FFFFFF", 14) + p_("M-340 -60 H340 Q320 200 150 226 H-150 Q-320 200 -340 -60 Z", "#7FD0F0", 0) + p_("M-300 -20 q60 -30 120 0 t120 0 t120 0 t120 0", s="#FFFFFF", v=11), 480, 1260); sv(c, "".join(c_(x, -80 - 60 * ((t * 1.4 + i * .3) % 1), 17, "#DDF4FC", 7) for i, x in enumerate((-220, -80, 90, 230))), 480, 1240, bong=False)
        elif t < d:
            u = t - b; s = abs(math.sin(u * 6)); soc(c, "#FFE3EA", "#FFD3DE"); hang(c, "41", 480, 960, 420, 0, sx=1 - .34 * s, sy=1 + .06 * s); [tay_minh(c, 480 + z * (250 - 66 * s), 1010, 1.7, z * -78 + 0, "nam", "G") for z in (-1, 1)] if False else None
            for z in (-1, 1): c.save(); c.translate(480 + z * (330 - 74 * s), 990); c.scale(-z, 1); sv(c, p_("M-420 -70 Q-240 -90 -120 -100 Q-20 -120 40 -70 Q76 -40 40 -20 Q86 0 46 26 Q80 50 36 66 Q56 92 6 96 Q-100 110 -200 86 L-420 92 Z", "#FFD9BE", 11) + r_(-520, -100, 170, 220, "#F7A3B5", 30, 11)); c.restore()
            [sv(c, p_("M0 -34 C22 0 26 14 0 26 C-26 14 -22 0 0 -34 Z", "#7FD0F0", 8), 480 + 90 * math.sin(i * 2.4), 1240 + 240 * ((t * 1.8 + i / 6) % 1), 1.1) for i in range(6)]
        elif t < q_:
            u = t - d; k = abs(math.sin(u * 7)); soc(c, "#FFF2B3", "#FFEB99"); mat_can(c, 400, 1030, .95, "cuoi", 0, _01(u)); hang(c, "41", 720 - 60 * k, 1120 + 10 * k, 230, 24, sx=1 - .1 * k); [vong_song(c, t, d + .22 + .449 * i, 600, 1130, 90, "#F2A7B8", 11, .4) for i in range(5)]
        else:
            u = t - q_; full(c, "#F7A3A3"); mat_can(c, 400, 1030, .95, "gian", 0); x = 640 - 340 * em(u / .5); sv(c, p_(f"M640 1180 Q500 1230 {x:.0f} 1160", s="#D99A66", v=80), bong=False); hang(c, "41", x, 1140, 230, 50); tich_x(c, 770, 790, 2.0 * nay((u - .15) / .3), False)
    for t0, t1, s, mm in ((.05, b, "1. NHÚNG CHO NỞ", "#3E9FC4"), (b, d, "2. BÓP RÁO", "#EF6C93"), (d, q_, "3. CHẤM CHẤM", XANH), (q_, 9, "ĐỪNG QUẸT", DO)): dan_nhan(c, t, t0, 480, 490, s, mau=mm, co=104, den=t1)
    toi_goc(c, .2)
def S7(c, t):                       # bụng đầy nước, kem nằm lại trên mặt; mặt láng đều
    h, l = luc(0, "hút") - .1, luc(0, "lớp") - .1; m = May(c, kf(t, (0, 1.1), (.3, 1.0), (l - .01, 1.03), (l, 1.1), (l + .3, 1.0)))
    with m.lop(1):
        if t < l:
            bung(c, t, .16 * _01((t - h) / .5), _01(t / .7), "#F7A79C")
            if t > h: e = em((t - h) / .5); sv(c, p_(f"M{480-430*e:.0f} 772 Q480 {700-20*math.sin(t*5):.0f} {480+430*e:.0f} 772 Q480 806 {480-430*e:.0f} 772 Z", KEM_N, 11))
            else: cuc_kem(c, 480, 700, 1.2)
        else: soc(c, "#FFE3EA", "#FFD3DE"); mat_can(c, 480, 1030, 1.05, "cuoi", 0, 1); lap_lanh(c, t, ((200, 760, .9), (800, 820, 1.1), (760, 1230, .8), (180, 1200, 1.0))); hang(c, "41", 830, 1290, 200, 14)
    dan_nhan(c, t, .1, 480, 490, "BỤNG NO NƯỚC", mau="#3E9FC4", co=108, den=h); dan_nhan(c, t, h, 480, 490, "HÚT ÍT KEM LẠI", mau="#C98F5C", co=104, den=l); dan_nhan(c, t, l, 480, 490, "MỎNG MÀ ĐỀU", mau=XANH, co=112); toi_goc(c, .2)
def S8(c, t):                       # hộp thật khoanh chữ, rồi giặt, phơi, lịch ba tháng
    b = luc(1, 0) - .06; p1 = luc(1, "Phơi") - .1; p2 = luc(1, "xài") - .1; m = May(c, kf(t, (0, 1.0), (b, 1.04, em), (b + .01, 1.0)))
    with m.lop(1):
        if t < b: soc(c, "#C9B7F2", "#BDA8EC"); hang(c, "41b", 330, 1010, 500, -3); q = nay((t - .3) / .3); sv(c, f'<ellipse rx="150" ry="104" fill="none" stroke="{DO}" stroke-width="17"/>', 490, 1370, q, bong=False) if t > .3 else None; nv(c, "T", 780, 1600, 700, t, "chi_trai", mat="cuoi", nx=-1)
        elif t < p1:
            u = t - b; soc(c, "#BFE6F7", "#AEDCF2"); g = math.sin(u * 14); sv(c, r_(-80, -420, 160, 110, "#C9D3DC", 24, 12) + p_("M0 -310 V300", s="#7FD0F0", v=64), 480, 760); hang(c, "41", 480 + 20 * g, 1080, 440, 8 * g); rd = random.Random(5); [c.drawCircle(480 + rd.uniform(-300, 300) + 12 * g, 1080 + rd.uniform(-60, 330), rd.uniform(26, 70), skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .92))) for _ in range(20)]
        elif t < p2:
            soc(c, "#FFF2B3", "#FFEB99"); w = 12 * math.sin(t * 4); sv(c, c_(780, 740, 84, "#FFC93C", 11) + "".join(p_("M780 620 V584", s="#F2A02B", v=17, them=f'transform="rotate({a} 780 740)"') for a in range(0, 360, 45)) + p_("M-60 830 Q480 900 1140 820", s=MUC, v=14)); c.save(); c.translate(430, 866); c.rotate(w * .7); hang(c, "41", 0, 290, 400, 0); sv(c, r_(-22, -34, 44, 100, "#EF6C93", 10, 9)); c.restore(); [sv(c, p_("M-70 0 Q-30 -34 10 0 T90 0", s="#FFFFFF", v=14), 120 + (t * 260 + 330 * i) % 1000, 1330 - 90 * i, 1, bong=False) for i in range(3)]
        else:
            u = t - p2; full(c, "#9AE0D0"); sv(c, r_(-270, -300, 540, 620, "#FFFFFF", 36, 13) + p_("M-270 -170 V-264 Q-270 -300 -234 -300 H234 Q270 -300 270 -264 V-170 Z", DO, 13) + "".join(r_(x, -340, 32, 90, "#C9D3DC", 14, 9) for x in (-150, 118)), 480, 1030); n = min(3, 1 + int(u / .34)); chu(c, "XÀI ĐƯỢC", 480, 800, 80, "#FFFFFF"); chu(c, "THÁNG", 480, 1270, 92, MUC); chu(c, str(n), 480, 1060, 300, MUC, 1 + .15 * tat(u % .34, 0, .2) * (n < 3)); hang(c, "41", 820, 1300, 230, 12) if n < 3 else tich_x(c, 760, 1300, 1.7 * nay((u - .68) / .3), False)
    dan_nhan(c, t, .1, 480, 490, "KHÁNG KHUẨN: KHỎI GIẶT?", mau="#6B3FA0", co=68, den=b); dan_nhan(c, t, b, 480, 490, "VẪN GIẶT!", mau=DO, co=130, den=p1); dan_nhan(c, t, p1, 480, 490, "PHƠI CHỖ THOÁNG", mau="#F2A02B", co=96, den=p2); dan_nhan(c, t, p2, 480, 490, "CỠ 3 THÁNG THÌ THAY", mau="#17857B", co=80); toi_goc(c, .2)
def S9(c, t):                       # mút thật, rồi sinh nhật cục mút già; áp sát lại ống hút
    n = luc(0, "Cục") - .1; e = SC_LEN[K.get(9, 0)]; z0 = e - .45; q = em((t - z0) / .45)
    if t > z0 + .2: M0(c, 0.0); full(c, "#FFF8EC", 1 - _01((t - z0 - .2) / .2)); quang_cao(c); return
    m = May(c, kf(t, (0, 1.06), (.4, 1.0), (n, 1.0), (9, 1.05)))
    with m.lop(1):
        if t < n: full(c, "#FF9EB5"); [sv(c, c_(0, 0, 60, "#FFB8C8", 0), 100 + 190 * (i % 6) - 95 * ((i // 6) % 2), 480 + 190 * (i // 6), 1, bong=False) for i in range(42)]; hang(c, "41b", 690, 980, 380, 5); hang(c, "41", 300, 1030, 400, -6 + 3 * math.sin(t * 2.4))
        else:
            soc(c, "#C9B7F2", "#BDA8EC"); hien(c, 640, m1="#FFF2B3"); mut(c, 480, 990, 1.0, t, "gia", .5, "#C9A08F", chan=False, rau=True); sv(c, r_(-270, -90, 540, 190, "#FFFFFF", 30, 13) + p_("M-270 -50 Q-225 20 -180 -50 Q-135 20 -90 -50 Q-45 20 0 -50 Q45 20 90 -50 Q135 20 180 -50 Q225 20 270 -50 V-66 Q270 -90 246 -90 H-246 Q-270 -90 -270 -66 Z", "#FF9EB5", 11), 480, 1370)
            f = 1 + .15 * math.sin(t * 14); [(sv(c, r_(-15, -120, 30, 130, mm, 6, 9), x, 1290), sv(c, p_("M0 0 C-26 -20 -16 -50 0 -76 C16 -50 26 -20 0 0 Z", "#FFC93C", 7), x, 1166, f)) for x, mm in ((330, "#9AE0D0"), (630, "#9AE0D0"))]; dan(c, chu_to("?", DO, 190, 16), 800, 960, nay((t - luc(0, "mấy") + .1) / .3))
    keu_mua(c, t, luc(0, "giỏ") - .1, 430, 1400) if t < n else None; dan_nhan(c, t, n, 480, 490, "MÚT BẠN MẤY TUỔI?", mau="#6B3FA0", co=88); quang_cao(c); toi_goc(c, .2)
# ---------- cảnh mới của bản 'c' ----------
def M0(c, t):                       # cục mút bị rọi đèn, ống hút còn trong miệng, chai kem cạn; đèn xanh đỏ quay
    a = L0(0, "Cục") - .1; u_ = L0(0, "uống") - .1; k_ = L0(0, "của") - .15; m = May(c, kf(t, (0, 1.3), (a, 1.22, em), (a + .22, 1.0), (k_, 1.03, em), (9, 1.06, em)), kf(t, (0, 520), (a + .22, 540)), kf(t, (0, 1060), (a, 1060), (a + .22, 960)), 0, rung_(t, (0, .4, 14), (k_ + .05, .35, 14))); s = math.sin(t * 13) > 0
    with m.lop(1):
        full(c, "#3A2350"); q = skia.Path(); q.addPoly([skia.Point(-900, -900), skia.Point(540, -900), skia.Point(400, 3000), skia.Point(-900, 3000)], True); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4("#E8323F" if s else "#5A1F3A"))); q = skia.Path(); q.addPoly([skia.Point(540, -900), skia.Point(2200, -900), skia.Point(2200, 3000), skia.Point(400, 3000)], True); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4("#24325F" if s else "#2F6FE8")))
        q = skia.Path(); q.addPoly([skia.Point(440, 100), skia.Point(560, 100), skia.Point(960, 1560), skia.Point(40, 1560)], True); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4("#FFF6D0", .82))); sv(c, r_(-600, 1520, 2300, 900, "#4A3570", 0, 11), bong=False)
        lv = max(.03, .75 - .7 * _01(t / max(.3, L0(0, "hết")))); chai_kem(c, 190, 1360, 1.0, lv); no = _01(t / 2.2); mut(c, 560, 1180, 1.32, t, "so", no, tay=1); d = "M205 1470 L232 1130 Q246 1040 306 1126 Q350 1240 530 1292"; sv(c, p_(d, s=MUC, v=38) + p_(d, s="#FFFFFF", v=24) + p_(d, s=DO, v=24, them=f'stroke-dasharray="26 26" stroke-dashoffset="{-t*240:.0f}"'), bong=False)
        nv(c, "G", 800, 1760, 720, t, "chi_trai", mat="gian", nx=-1) if t > k_ else None
    loe_trang(c, .75 * (1 - _01(t / .16)) if t > .001 else 0); dan_nhan(c, t, -.3, 480, 480, "BẮT QUẢ TANG!", mau=DO, co=124, den=u_); dan_nhan(c, t, u_, 480, 480, "UỐNG TRỘM KEM NỀN", mau=VANG, chu=MUC, co=84); toi_goc(c, .3)
def M1(c, t):                       # cục mút cũ ôm thùng đồ nghỉ việc; mút thật với hộp thật đập vô giữa
    n = luc(0, "Đổi") - .1
    if t < n:
        m = May(c, kf(t, (0, 1.1), (.25, 1.0), (n, 1.04, em)))
        with m.lop(1): soc(c, "#C9B7F2", "#BDA8EC"); hien(c, 640, m1="#9AE0D0"); X = 420 + 330 * em(t / max(.4, n)); mut(c, X, 1240 - 14 * abs(math.sin(t * 12)), 1.1, t, "gia", .9); sv(c, r_(-150, -80, 300, 190, "#D9A46A", 10, 12) + p_("M-150 -80 L-190 -130 M150 -80 L190 -130 M0 -80 V110", s=MUC, v=11), X, 1420); chu(c, "NGHỈ VIỆC", X, 1450, 54, MUC); nv(c, "G", 160, 1640, 720, t, "chi_phai", mat="gian", nx=1)
        dan_nhan(c, t, .02, 480, 480, "CHO NGHỈ VIỆC!", mau="#6B3FA0", co=112); toi_goc(c, .2); return
    u = t - n; m = May(c, kf(t, (n, 1.45), (n + .22, 1.0, ra), (9, 1.08, em)), 540, 960, 0, lac(t, n + .14, .4, 18))
    with m.lop(1): full(c, "#C9F0E6"); [sv(c, c_(0, 0, 60, "#FFFFFF", 0), 100 + 190 * (i % 6) - 95 * ((i // 6) % 2), 480 + 190 * (i // 6), 1, bong=False) for i in range(42)]; quang(c, 480, 960, 600, "#FFFFFF", .95); hang(c, "41b", 690, 940 + 900 * (1 - ra((u - .15) / .25)), 440, 6); hang(c, "41", 290, 980, 470 * (1 + .4 * (1 - ra(u / .18))), -8 + 4 * math.sin(t * 2.6)); lap_lanh(c, t, ((120, 640, 1.2), (470, 700, 1.0), (440, 1300, 1.1), (880, 600, 1.0))); giay_mau(c, t, n + .12)
    loe_trang(c, .85 * (1 - u / .22)); dan_nhan(c, t, n + .15, 480, 1420, "MÚT MASTIGE", "Ảnh thật của shop", mau=DO, co=136); toi_goc(c, .2)
CM = {1: ("pha", lambda A, B, p: loe(A, B, p), .06, .3), 2: ("chui", 290, 1000), 3: ("pha", giot, .1, .45), 4: ("pha", rem_keo, .3, .4), 5: ("quet", -1), 6: ("chui", 480, 1000)}
CHUYEN.clear(); CHUYEN.update({v: CU[k] for k, v in K.items() if k in CU and v}); CHUYEN.update(CM); [CHUYEN.pop(k) for k in list(CHUYEN) if CHUYEN[k] is None]
het([M0, M1, S3, S4, S5, S6, S7, S8, S9])
