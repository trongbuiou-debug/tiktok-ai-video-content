"""Ốp vân da: "Cái áo mưa cháo lòng". Tạp chí thời trang, mảng màu phẳng chọi nhau, sàn diễn. Ốp trong ố vàng là áo mưa cũ, ốp vân da là áo khoác mới."""
import os
NGHI = {(4, 1): 0.05, (4, 'cuoi'): 0.3, (5, 'cuoi'): 0.4, (2, 'cuoi'): 0.4, (3, 'cuoi'): 0.4, (6, 1): 0.02, (6, 'cuoi'): 0.4, (7, 1): 0.05, (7, 'cuoi'): 0.6, (8, 'cuoi'): 0.7, (0, 'cuoi'): 0.2, (1, 'cuoi'): 0.7}
exec(open(os.environ.get("DAU_PHIM", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/dau_phim.py"), encoding="utf-8").read())
K = {5: 2, 6: 3, 1: 4, 2: 5, 7: 6, 8: 7, 9: 8}; TEM = ('ỐP VÂN DA', '37a', '#6B3FA0')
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

CU = dict({1: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#FFFFFF", .8), .2, .3), 2: ("chui", 480, 900), 3: ("pha", lambda A, B, p: day_mang(A, B, p, 1), .05, .3), 4: ("pha", lambda A, B, p: cua_cuon(A, B, p, True), .05, .45), 5: ("pha", lambda A, B, p: o_mau(A, B, p), .1, .35), 6: ("tron", 540, 950, "#2B1B4D"), 7: ("pha", lambda A, B, p: day_mang(A, B, p, 0), .05, .3), 8: ("doc", -1), 9: ("pha", lambda A, B, p: lat_trang(A, B, p), .05, .45)})
def day_mang(A, B, p, dung):                                          # cảnh sau đẩy cảnh trước đi, như trượt bìa báo
    e = em(p); o = Image.new("RGB", A.size)
    if dung: d = int(1920 * e); o.paste(A, (0, -d)); o.paste(B, (0, 1920 - d))
    else: d = int(1080 * e); o.paste(A, (-d, 0)); o.paste(B, (1080 - d, 0))
    return o
def o_mau(A, B, p):                                                   # các ô màu lật mở lần lượt
    o = A.copy(); M = ("#F2662B", "#6B3FA0", "#F7C531", "#1B9C8F", "#EF6C93", "#2F6FD0")
    for j in range(4):
        for i in range(3):
            u = _01(p * 2.2 - .22 * (i + j) * .7); x, y = i * 360, j * 480
            if u > 0: h = int(480 * min(1, u * 2)); o.paste(_hex(M[(i + 2 * j) % 6])[:3], (x, y, x + 360, y + h))
            if u > .5: h = int(480 * (u - .5) * 2); o.paste(B.crop((x, y, x + 360, y + h)), (x, y)) if h else None
    return o
# ---------- đồ vật ----------
def tron_hex(a, b, k): A, B = _hex(a), _hex(b); return "#%02X%02X%02X" % tuple(int(A[i] + (B[i] - A[i]) * _01(k)) for i in range(3))
def op_trong(c, x, y, k, t, vang=1.0, mat="met", rot=0.0, bot=0, chan=False, noi=0.0, rau=False):
    """Điện thoại mặc ốp trong. vang 0..1: độ ố. Gốc ở giữa thân, cao 640."""
    v = tron_hex("#EAF4F8", "#D9B544", vang); r = tron_hex("#B9CCD6", "#9C7420", vang); b = r_(-150, -320, 300, 640, v, 58, 10) + r_(-128, -298, 256, 596, tron_hex("#D7E3EA", "#E6CB6E", vang), 42, 0)
    b += r_(-130, -300, 260, 600, "none", 44, 0).replace('fill="none"', f'fill="none" stroke="{r}" stroke-width="12" opacity=".75"')
    b += r_(-120, -290, 150, 160, tron_hex("#C2CDD6", "#CBB25A", vang), 40, 7) + "".join(c_(px, py, 28, "#22252E", 6) + c_(px - 8, py - 8, 8, "#7C8AA8", 0) for px, py in ((-82, -250), (-10, -250), (-82, -174)))
    if vang > .3: b += "".join(f'<ellipse cx="{a}" cy="{q}" rx="{w}" ry="{h}" fill="#8A5E14" opacity="{.34*vang:.2f}"/>' for a, q, w, h in ((96, -270, 30, 40), (-116, 250, 34, 56), (108, 210, 24, 80), (20, 292, 80, 16), (60, -60, 26, 18), (-90, 60, 16, 26))) + "".join(c_(a, q, w, "#FFF3C4", 3) for a, q, w in ((84, -180, 9), (110, -90, 6), (-104, 170, 8), (70, 240, 10), (-60, 270, 6)))
    b += p_("M112 -250 V120", s="#FFFFFF", v=11, them='opacity=".75"')
    for s in (-1, 1):
        X = s * 52
        b += (p_(f"M{X-30} 20 q30 24 60 0", s=MUC, v=10) + p_(f"M{X-30*s} -6 L{X+28*s} 8", s=MUC, v=8)) if mat == "met" else (c_(X, 10, 27, "#FFFFFF", 6) + c_(X + 7, 14, 11, MUC, 0) + p_(f"M{X-34*s} -36 L{X+26*s} -26", s=MUC, v=9))
    b += p_(f"M-26 {92} Q0 {66-14*noi} 26 {92} Q0 {104+30*noi} -26 92 Z", "#7A2436" if noi > .1 else "none", 8)
    if rau: b += p_("M-70 110 Q-60 250 0 300 Q60 250 70 110 Q30 150 0 128 Q-30 150 -70 110 Z", "#F4F1E8") + p_(f"M190 300 L176 -10 Q170 -70 120 -56", s=MUC, v=28) + p_("M190 300 L176 -10 Q170 -70 120 -56", s="#A9713C", v=16)
    if chan: g = math.sin(t * 9); b = "".join(p_(f"M{s*70} 310 L{s*70+20*g*s:.0f} 410 l{34} 0", s=MUC, v=30) + p_(f"M{s*70} 310 L{s*70+20*g*s:.0f} 410 l{34} 0", s=v, v=16) for s in (-1, 1)) + b
    sv(c, b, x, y, k, rot + 1.5 * math.sin(t * 2.2))
    rd = random.Random(4); [c.drawCircle(x + rd.uniform(-190, 190) * k, y + rd.uniform(-330, 330) * k + 6 * math.sin(t * 6 + i), rd.uniform(20, 54) * k, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .93))) for i in range(int(bot))]
@lru_cache(None)
def op_da(ten):                                                       # ốp thật xoay đứng lại, cắt gọn mép
    im = Image.open(f"{VD}/anh/{ten}.png").convert("RGBA").rotate(28, Image.BICUBIC, True); im = im.crop(im.getbbox()); return lam_lop(im, 1, 0, k=1)
def mau_di(c, ten, x, y, cao, t, di=1.0, quay=1.0, tay=True, giay=DO):         # người mẫu: ốp thật có tay chân, bước chéo trên sàn
    L = op_da(ten); r = cao * .72 / L.h; W = L.w * r; g = math.sin(t * 7.2) * di; n = 10 * abs(math.cos(t * 7.2)) * di; h = cao * .30; c.save(); c.translate(x, y - n); c.rotate(3 * g); c.scale(quay, 1); d = ""
    for s in (-1, 1): X0, X1 = s * W * .18, s * W * .18 - 46 * g * (1 if s > 0 else -1) * .8; yy = -26 * max(0, g * s) * di; d += p_(f"M{X0:.0f} {-h-20:.0f} Q{X0+s*10:.0f} {-h*.5:.0f} {X1:.0f} {yy-18:.0f}", s=MUC, v=30) + p_(f"M{X0:.0f} {-h-20:.0f} Q{X0+s*10:.0f} {-h*.5:.0f} {X1:.0f} {yy-18:.0f}", s="#FFD9BE", v=17) + p_(f"M{X1-24:.0f} {yy-30:.0f} H{X1+16:.0f} L{X1+52:.0f} {yy+6:.0f} H{X1-6:.0f} L{X1-14:.0f} {yy-6:.0f} V{yy+12:.0f} H{X1-24:.0f} Z", giay, 6)
    if tay:
        Y = -h - cao * .72 * .46
        d += "".join(p_(f"M{s*W*.44:.0f} {Y:.0f} L{s*(W*.5+64):.0f} {Y+66:.0f} L{s*(W*.46):.0f} {Y+128:.0f}", s=MUC, v=28) + p_(f"M{s*W*.44:.0f} {Y:.0f} L{s*(W*.5+64):.0f} {Y+66:.0f} L{s*(W*.46):.0f} {Y+128:.0f}", s="#FFD9BE", v=15) for s in (-1, 1))
    sv(c, d); dan(c, L, 0, -h, r, neo=(.5, 1)); c.restore()
def mang(c, *cc):                                                    # các mảng màu phẳng: (màu, các điểm)
    for m, P in cc: q = skia.Path(); q.addPoly([skia.Point(*a) for a in P], True); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4(m)))
def chu_bia(c, s, y, mau, co=300, x=480, mo=1.0, rot=0): dan(c, _chu_tron(s, co, mau), x, y, 1, rot, mo=mo)

def S0(c, t):                       # áp sát cái ốp ố vàng, lùi ra thấy điện thoại mặc áo mưa nhàu, Nợ sốc
    a = luc(0, "mà", K.get(0, 0)) - .1; b = luc(0, "áo", K.get(0, 0)) - .1; z = kf(t, (0, 3.1), (a, 2.9, em), (a + .32, 1.0), (b, 1.02, em), (b + .2, 1.1), (9, 1.14, em)); m = May(c, z, kf(t, (0, 380), (a, 380), (a + .32, 540), (b, 540), (b + .2, 500)), kf(t, (0, 905), (a, 905), (a + .32, 960)))
    with m.lop(1):
        full(c, "#F3EFE6"); mang(c, ("#EF4B6C", [(-900, -900), (520, -900), (300, 2900), (-900, 2900)]), ("#1F2A5C", [(520, -900), (2200, -900), (2200, 1210), (424, 1210)])); chu_bia(c, "BÌA", 640, "#F76C89", 330, 190); op_trong(c, 380, 960, 1.0, t, 1, "met" if t < b else "so", -5)
        nv(c, "G", 770, 1560, 780, t, "chi_trai", mat="soc" if t > a else "nghi", nx=-1)
    dan_nhan(c, t, b, 480, 500, "ÁO MƯA CHÁO LÒNG", "Tuổi áo: hai năm", mau=VANG, chu=MUC, co=84); toi_goc(c, .25)
def S1(c, t):                       # Đời chà ào ào, bọt bay, cái ốp vẫn vàng
    b = luc(1, 0) - .06; ch = luc(0, "chà") - .1; g = math.sin(t * 22) * (t > ch) * (t < b + .3); m = May(c, kf(t, (0, 1.12), (.3, 1.0), (b, 1.03, em), (b + .2, 1.14)), kf(t, (b, 540), (b + .2, 600)), 960)
    with m.lop(1):
        full(c, "#7ED0E6"); mang(c, ("#FFD43B", [(-900, 1240), (2000, 1100), (2000, 3000), (-900, 3000)]), ("#5DB9D3", [(600, -900), (2200, -900), (2200, 1110), (760, 1172)]))
        nv(c, "T", 300, 1600, 820, t, "chi_phai", mat="cuoi" if t < b else "nghi", nx=1); nv(c, "G", 850, 1600, 640, t, "tay_hong", mat="nghi", nx=-1) if t > b - .15 else None
        sv(c, p_("M-260 0 H260 L210 220 H-210 Z", "#F25C7A") + p_("M-280 0 H280", s=MUC, v=30) + p_("M-280 0 H280", s="#FF8FA6", v=16), 520, 1400); op_trong(c, 520, 1190, .72, t, 1, "so", 6 + 3 * g, bot=9 if t > ch else 3)
        sv(c, r_(-110, -34, 220, 56, "#FF7A3D", 24) + "".join(p_(f"M{q} 24 V60", s="#FFFFFF", v=11) for q in range(-90, 100, 22)), 500 + 90 * g, 1120, .95, 4 * g) if ch < t < b + .3 else None
        rd = random.Random(2); [c.drawCircle(520 + 380 * math.cos(i * 2.1) * u, 1150 - 420 * u * abs(math.sin(i * 1.3)) + 300 * u * u, 26 * (1 - u) + 6, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .9))) for i in range(16) for u in [((t - ch) * 1.7 + i / 16) % 1]] if ch < t < b + .3 else None
    dan_nhan(c, t, ch, 480, 500, "CHÀ! CHÀ! CHÀ!", mau="#2F6FD0", co=100, den=b); dan_nhan(c, t, b, 480, 500, "MỎI TAY THÔI", mau=DO, co=100); toi_goc(c, .25)
def S2(c, t):                       # cái ốp có râu, rồi mặt cắt lớp nhựa: hạt nhựa vàng dần từ trong ra
    g = luc(0, "già") - .12; n = luc(0, "Nhựa") - .1; t1, t2, t3 = luc(0, "nắng") - .1, luc(0, "nóng") - .1, luc(0, "mồ") - .1; o = luc(0, "ố") - .1; m = May(c, kf(t, (0, 1.06), (g, 1.0, em), (g + .16, 1.18), (n - .02, 1.2), (n, 1.06), (9, 1.0, em)), 480 if t < n else 540, 960)
    with m.lop(1):
        if t < n:
            full(c, "#5B2A86"); mang(c, ("#F9A03F", [(-900, 1330), (2000, 1230), (2000, 3000), (-900, 3000)])); op_trong(c, 480, 1010, 1.12, t, 1, "met", -4 * (t > g), chan=True, rau=t > g)
        else:
            q = _01((t - t1) / (o + .9 - t1)); full(c, "#FBE9D0"); mang(c, ("#F7C9A9", [(-900, -900), (2000, -900), (2000, 740), (-900, 790)]))
            sv(c, r_(60, 760, 840, 560, "#DDEFF5", 40) + r_(60, 760, 840, 560, "none", 40)); c.save(); c.clipRect(skia.Rect.MakeLTRB(68, 768, 892, 1312)); quang(c, 480, 1040, 60 + 620 * q, "#D9A92C", .95 * min(1, q * 2)); quang(c, 480, 1040, 30 + 480 * q, "#C98B14", .8 * min(1, q * 2)); rd = random.Random(5); pts = [(110 + 106 * (i % 8) + rd.uniform(-14, 14), 830 + 102 * (i // 8) + rd.uniform(-14, 14)) for i in range(40)]
            for i, (x, y) in enumerate(pts):
                d = math.hypot(x - 480, y - 1040) / 520; k = _01((q * 1.25 - d) * 4); w = 5 * math.sin(t * (4 + 14 * (t > t2)) + i * 2.3)
                if i % 8 < 7 and not (k > .5 and i % 3 == 0): sv(c, p_(f"M{x} {y} L{pts[i+1][0]} {pts[i+1][1]}", s="#6B7A8A", v=9), bong=False)
                c.drawCircle(x + w, y + w * .6, 27, skia.Paint(AntiAlias=True, Color4f=_c4(MUC))); c.drawCircle(x + w, y + w * .6, 21, skia.Paint(AntiAlias=True, Color4f=_c4(tron_hex("#FFFFFF", "#E0A012", k))))
            c.restore()
            for t0, x, kieu in ((t1, 180, 0), (t2, 480, 1), (t3, 780, 2)):
                if t > t0:
                    k = nay((t - t0) / .3); 
                    if kieu == 0: sv(c, "".join(p_("M0 -84 V-112", s="#F9A03F", v=16, them=f'transform="rotate({a})"') for a in range(0, 360, 45)) + c_(0, 0, 62, "#FFD43B"), x, 610, .8 * k, t * 40)
                    if kieu == 1: sv(c, p_("M0 80 C-70 60 -66 -10 -20 -50 C-24 -10 4 -10 6 -100 C70 -50 80 50 0 80 Z", "#F2662B") + p_("M0 66 C-30 50 -20 20 4 0 C30 24 28 56 0 66 Z", "#FFD43B", 0), x, 610, .95 * k * (1 + .05 * math.sin(t * 20)))
                    if kieu == 2: sv(c, p_("M0 -90 C50 -20 62 10 62 34 A62 62 0 0 1 -62 34 C-62 10 -50 -20 0 -90 Z", "#58C6F2") + p_("M-30 30 q4 26 26 30", s="#FFFFFF", v=9), x, 610, .85 * k)
                    [sv(c, p_("M0 -20 V20 M-14 4 L0 22 L14 4", s=DO, v=12), x, 735 + 22 * ((t * 2 + j) % 1), 1, bong=False) for j in (0,)]
            dan(c, dong_nho("Hình minh họa: ruột miếng nhựa", 28), 480, 1370)
    dan_nhan(c, t, g, 480, 500, "KHÔNG DƠ, NÓ GIÀ!", mau=DO, co=92, den=n); [dan_nhan(c, t, t0, x, 490, s, mau=mm, co=54) for t0, x, s, mm in ((t1, 180, "NẮNG", "#E0902A"), (t2, 480, "NÓNG", DO), (t3, 780, "MỒ HÔI", "#2F6FD0"))]; dan_nhan(c, t, o, 480, 1240, "Ố TỪ TRONG RA", mau="#8A5E14", co=84); toi_goc(c, .2)
def S3(c, t):                       # ba ô: giặt 1 lần, 10 lần, 100 lần, vẫn vàng y chang
    a = luc(0, "giặt") - .15; b = luc(0, "hông") - .1; m = May(c, 1 + .012 * t, 540, 960, 0, lac(t, b, .3, 9))
    with m.lop(1):
        full(c, "#1B9C8F")
        if t < a: chu_bia(c, "VÀNG", 700, "#17857B", 400); op_trong(c, 480, 1040, 1.05, t, 1, "met", 4)
        else:
            for i, (mm, s) in enumerate((("#EF6C93", "1 LẦN"), ("#2F6FD0", "10 LẦN"), ("#F2662B", "100 LẦN"))):
                k = ra((t - a - .16 * i) / .25); X = 20 + 310 * i; q = skia.Path(); c.save(); c.translate(0, 1300 * (1 - k)); c.drawRect(skia.Rect.MakeXYWH(X, 600, 300, 830), skia.Paint(Color4f=_c4(mm))); chu(c, "GIẶT", X + 150, 680, 62, "#FFFFFF"); chu(c, s, X + 150, 756, 74 - 8 * (i == 2), "#FFFFFF"); op_trong(c, X + 150, 1120, .74, t + i, 1, "met" if i < 2 else "so", 0, bot=(3, 6, 9)[i] * (t < b)); c.restore()
    dan_nhan(c, t, .1, 480, 500, "VÀNG RỒI LÀ VÀNG LUÔN", mau=VANG, chu=MUC, co=72, den=b); dan_nhan(c, t, b, 480, 500, "KHÔNG TRẮNG LẠI", mau=DO, co=92); toi_goc(c, .25)
def san_dien(c, t, sang=1.0):
    full(c, "#1B1033"); mang(c, ("#F7C531", [(330, 1150), (630, 1150), (1120, 2200), (-160, 2200)]), ("#FFE07A", [(360, 1150), (600, 1150), (990, 2200), (-30, 2200)]), ("#EF4B6C", [(-900, 560), (2000, 560), (2000, 1150), (-900, 1150)]))
    for s in (-1, 1):
        for i in range(5): X = 480 + s * (250 + 105 * i); Y = 1230 + 130 * i; k = .6 + .17 * i; sv(c, p_("M-90 160 Q-90 40 0 40 Q90 40 90 160 Z", "#2B1B4D", 6) + c_(0, -10, 58, "#3A2766", 6), X, Y, k, 4 * math.sin(t * 5 + i), bong=False)
    [chum(c, 480 + s * 420, 380, 90 + s * 26 + 8 * math.sin(t * 2.4 + s), 26, 1300, "#FFF6D0", .35 * sang) for s in (-1, 1)]
def S4(c, t):                       # sàn diễn, ốp vàng sải bước tới, hai con ốp cũ há hốc
    o = luc(0, "ốp") - .15; u = em(t / (o + .2)); m = May(c, kf(t, (0, 1.0), (o, 1.04, em), (o + .2, 1.12), (9, 1.16, em)), 540, kf(t, (o, 960), (o + .2, 990)), 0, lac(t, o + .15, .3, 9))
    with m.lop(1):
        san_dien(c, t); chu_bia(c, "VÂN DA", 700, "#FF7E98", 260); mau_di(c, "37b", 480 + 250 * (1 - u) * 0 + 170, 1290, 330 + 80 * u, t + .3, 1, giay="#2F6FD0"); mau_di(c, "37c", 440, 1240 + 230 * u, 420 + 420 * u, t, 1 if t < o + .2 else .25)
        rd = random.Random(int(t * 9)); [quang(c, rd.uniform(40, 920), rd.uniform(1180, 1500), 90, "#FFFFFF", .9) for _ in range(2)] if t > .4 else None
    dan_nhan(c, t, .08, 480, 500, "THAY ĐỒ!", mau=DO, co=130, den=luc(0, "Mời")); dan_nhan(c, t, o, 480, 500, "ỐP VÂN DA", "Bộ sưu tập mới", mau=TIM, co=112); dan(c, dong_nho("Ảnh thật của shop", 28), 480, 1440, em((t - o) / .2)); toi_goc(c, .5)
O_MAU = (("37a", "Cam", "#2E8FB8", 0, 440, "CAM CHÁY"), ("37c", "vàng", "#6B3FA0", 540, 440, "VÀNG BƠ"), ("37d", "hồng", "#1B7F5C", 0, 960, "HỒNG KEM"), ("37e", "xanh", "#F2662B", 540, 960, "XANH BIỂN"))
def S5(c, t):                       # bốn ô màu bật lên theo nhịp đọc, rồi ốp vàng choán cả khung
    n = luc(0, "Nhuộm") - .12; m = May(c, 1 + .01 * t)
    with m.lop(1):
        if t < n:
            full(c, "#F3EFE6")
            for i, (ten, tu, mm, x, y, s) in enumerate(O_MAU):
                t0 = max(.0, luc(0, tu) - .12); k = ra((t - t0) / .22) if i else 1
                if t < t0 and i: continue
                c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y - (440 if y == 440 else 0), 540 * (k if i % 2 == 0 else 1), 520 + (440 if y == 440 else 960))); full(c, mm); L = anh_that(ten); r = 470 / L.w; by = y + 520 if i < 2 else 1500
                if i >= 2: c.save(); c.clipRect(skia.Rect.MakeLTRB(-10, y, 1200, 1500))
                dan(c, L, x + (0 if i != 1 else 40) + 235, by + 600 * (1 - nay((t - t0) / .32, 1.2)) + (0 if i >= 2 else 40), r * (.92 if i == 1 else 1), neo=(.5, 1), bong=0) if False else c.drawImageRect(L.im, skia.Rect.MakeXYWH(x + (40 if i == 1 else -22), by - L.h * r * (.86 if i < 2 else .82) + 640 * (1 - ra((t - t0) / .3)), 470, L.h * r), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True))
                if i >= 2: c.restore(); c.drawRect(skia.Rect.MakeLTRB(x, 1500, x + 540, 2400), skia.Paint(Color4f=_c4(tron_hex(mm, "#000000", .25))))
                c.restore(); dan_nhan(c, t, t0 + .05, x + (270 if i % 2 == 0 else 200), 900 if i < 2 else 1430, s, mau="#FFFFFF", chu=MUC, co=48)
        else:
            u = t - n; full(c, "#6B3FA0"); mang(c, ("#EF6C93", [(-900, 1180), (2000, 960), (2000, 3000), (-900, 3000)])); chu_bia(c, "MÀU ĐẶC", 690, "#7F52B5", 220); mau_di(c, "37c", 480, 1500, 880 * (.8 + .2 * nay(u / .3)), t, .3); q = luc(0, "trong") - n - .1
            if u > q: op_trong(c, 170, 1330, .5, t, 1, "so", -8, chan=True)
    dan_nhan(c, t, n + .05, 480, 500, "MÀU ĐẶC, KHỎI LO ĐỤC", mau="#F7C531", chu=MUC, co=74); toi_goc(c, .2)
@lru_cache(None)
def _van():                                                          # phóng to vùng da thật trên ảnh
    im = Image.open(f"{VD}/anh/37c.png").convert("RGB"); a = im.crop((330, 620, 690, 980)).resize((900, 900), Image.LANCZOS); m = Image.new("L", (900, 900), 0); ImageDraw.Draw(m).ellipse((4, 4, 896, 896), fill=255); a = a.convert("RGBA"); a.putalpha(m); return Lop(_sk(a), 900, 900)
def S6(c, t):                       # kính lúp soi vân sần, rồi so với mặt láng
    v = luc(0, "vân") - .1; l = luc(0, "láng") - .15; m = May(c, 1 + .015 * t)
    with m.lop(1):
        full(c, "#F7C531"); mang(c, ("#2B1B4D", [(-900, 1240), (2000, 1400), (2000, 3000), (-900, 3000)])); hang(c, "37c", 440, 1010, 800, 0); q = ra((t - .1) / .4); x, y = kf(t, (0, 1000), (.45, 590, ra), (9, 560, em)), kf(t, (0, 1400), (.45, 1160, ra), (9, 1130, em)); r = .6 * (1 + .1 * em((t - v) / .3)); dan(c, _van(), x, y, r); sv(c, c_(0, 0, 334, "none", 0) + f'<circle r="338" fill="none" stroke="{MUC}" stroke-width="46"/><circle r="338" fill="none" stroke="#EF4B6C" stroke-width="28"/>' + p_("M240 240 L430 430", s=MUC, v=78) + p_("M240 240 L430 430", s="#EF4B6C", v=56), x, y, r / .74)
        if t > l: k = nay((t - l) / .3); c.save(); c.translate(230, 1370); c.scale(k, k); sv(c, r_(-170, -90, 340, 180, "#DFF2FA", 40) + p_("M-120 -50 L-40 50 M-60 -60 L30 60", s="#FFFFFF", v=18) + p_("M-110 60 L110 -60", s=DO, v=22)); chu(c, "LÁNG O", 0, 0, 58); c.restore()
    dan_nhan(c, t, v, 480, 500, "VÂN SẦN NHƯ DA", mau=DO, co=100); toi_goc(c, .25)
def S7(c, t):                       # Đời ướm đại, Nợ chỉ chỗ coi tên máy, rồi lệch lỗ camera
    b = luc(1, 0) - .06; s1 = luc(1, "Vô") - .1; ten = luc(1, "tên") - .1; l = luc(1, "Lệch") - .1; cam = luc(1, "lỗ") - .1; m = May(c, kf(t, (0, 1.08), (.3, 1.0), (s1, 1.0), (l - .01, 1.03, em), (l, 1.0), (cam, 1.02, em), (cam + .2, 1.16)), 540, kf(t, (cam, 960), (cam + .2, 860)), 0, lac(t, l + .2, .3, 12))
    with m.lop(1):
        if t < s1:
            full(c, "#EF6C93"); mang(c, ("#2F6FD0", [(560, -900), (2200, -900), (2200, 3000), (420, 3000)])); nv(c, "T", 300, 1560, 800, t, "om", mat="cuoi" if t < b else "soc", nx=1); hang(c, "37b", 300, 1180, 330, -20); nv(c, "G", 760, 1560, 760, t, "chi_trai" if t > b else "tay_hong", mat="gian" if t > b else "nghi", nx=-1)
        elif t < l:
            full(c, "#2F6FD0"); mang(c, ("#F7C531", [(-900, 1330), (2000, 1130), (2000, 3000), (-900, 3000)])); H = ("Cài đặt", "Cài đặt chung", "Giới thiệu", "Tên kiểu máy"); sv(c, r_(190, 560, 580, 1000, "#22252E", 80, 10) + r_(220, 590, 520, 940, "#F2F2F7", 58, 0) + r_(400, 610, 160, 34, "#22252E", 17, 0)); 
            for i, s in enumerate(H): k = ra((t - s1 - .12 - .3 * i) / .25); hot = i == 3 and t > ten; (sv(c, r_(250, 690 + 150 * i, 460, 122, VANG if hot else "#FFFFFF", 26, 7 if hot else 3), bong=hot), chu(c, s, 440 if i < 3 else 480, 751 + 150 * i, 50, MUC), sv(c, p_("M660 730 l22 22 l-22 22".replace("730", str(729 + 150 * i)), s="#9AA3B2", v=9), bong=False) if i < 3 else None) if k > .3 else None
            nv(c, "G", 850, 1660, 480, t, "chi_trai", mat="vui", nx=-1); dan(c, dong_nho("Tên mục trên iPhone, máy khác có thể khác chữ", 26), 480, 1480)
        else:
            full(c, "#F2662B"); mang(c, ("#1B9C8F", [(-900, 1360), (2000, 1200), (2000, 3000), (-900, 3000)])); d = 86 * ra((t - l) / .2); sv(c, r_(-250, -500, 500, 1000, "#EDEFF3", 90, 10) + "".join(c_(px, py, 58, "#22252E", 8) + c_(px - 16, py - 16, 16, "#7C8AA8", 0) for px, py in ((-140, -390), (10, -390), (-140, -240))), 470, 1050)
            sv(c, p_("M-250 -410 A90 90 0 0 1 -160 -500 H160 A90 90 0 0 1 250 -410 V410 A90 90 0 0 1 160 500 H-160 A90 90 0 0 1 -250 410 Z M-150 -470 A70 70 0 0 0 -220 -400 V-240 A70 70 0 0 0 -150 -170 H20 A70 70 0 0 0 90 -240 V-400 A70 70 0 0 0 20 -470 Z", "#EF6C93", 10, them='fill-rule="evenodd"'), 470 + d, 1050 + d * 1.25, 1, 5 * d / 86); tich_x(c, 760, 760, 1.5 * nay((t - cam) / .3), False) if t > cam else None
    dan_nhan(c, t, .1, 480, 490, "SIZE NÀO CŨNG ĐƯỢC?", mau="#1B9C8F", co=80, den=b); dan_nhan(c, t, b, 480, 490, "HÔNG!", mau=DO, co=150, den=s1); dan_nhan(c, t, ten, 480, 490, "COI ĐÚNG TÊN MÁY", mau=DO, co=88, den=l); dan_nhan(c, t, cam, 480, 490, "LỆCH LỖ CAMERA", mau=DO, co=96); toi_goc(c, .2)
def S8(c, t):                       # ban công lầu ba, ốp mặc áo khoác định nhảy, Nợ kéo lại
    b = luc(1, 0) - .06; du = luc(1, "dù") - .15; m = May(c, kf(t, (0, 1.2), (.35, 1.0), (b, 1.02, em), (b + .2, 1.12), (9, 1.16, em)), kf(t, (b, 540), (b + .2, 500)), 960)
    with m.lop(1):
        full(c, "#9BD8F0"); mang(c, ("#EF6C93", [(-900, -900), (330, -900), (330, 3000), (-900, 3000)]), ("#D9587F", [(250, -900), (330, -900), (330, 3000), (250, 3000)]), ("#7FBF6A", [(330, 1840), (2200, 1840), (2200, 3000), (330, 3000)]))
        for i in range(3): y = 1330 + 330 * i; mang(c, ("#FFF6E4", [(30, y - 250), (220, y - 250), (220, y), (30, y)])); chu(c, f"LẦU {3-i}", 125, y - 125, 46, "#D9587F")
        sv(c, r_(-40, 1330, 560, 40, "#F7C531", 8) + "".join(p_(f"M{q} 1330 V1200", s=MUC, v=13) for q in range(20, 520, 62)) + p_("M-40 1200 H516", s=MUC, v=24)); r = 9 * math.sin(t * 6) if t < b else -14; c.save(); c.translate(420, 1200); c.rotate(r); mau_di(c, "37b", 0, 0, 560, t, .4 if t < b else 0, giay="#2F6FD0"); c.restore()
        nv(c, "G", 160, 1330, 560, t, "chi_phai", mat="gian", nx=1) if t > b else None; nv(c, "T", 850, 1850, 560, t, "len_troi", mat="cuoi" if t < b else "soc", nx=-1)
        if t > du: k = nay((t - du) / .3); sv(c, p_("M-200 0 A200 170 0 0 1 200 0 Q150 -40 100 0 Q50 -40 0 0 Q-50 -40 -100 0 Q-150 -40 -200 0 Z", "#6B3FA0") + p_("M0 0 V170 q0 44 40 40 q30 -6 26 -36", s=MUC, v=16) + p_("M-190 150 L190 -190", s=DO, v=34), 690, 860, .95 * k)
    dan_nhan(c, t, .1, 480, 490, "NHẢY LẦU 3 ĐƯỢC HÔNG?", mau="#2F6FD0", co=74, den=b); dan_nhan(c, t, b + .1, 480, 490, "ĐỠ TRẦY THÔI ÔNG", mau=DO, co=92); toi_goc(c, .25)
def S9(c, t):                       # bìa tạp chí, rồi chia đôi khung hỏi trong hay cháo lòng, rồi áp sát lại cái ốp ố
    h = gio(K.get(9, 0), 0, "Ốp", 2) - .1; ch = luc(0, "cháo") - .1; e = SC_LEN[K.get(9, 0)]; z0 = e - .4; q = vo((t - z0) / .4)
    if q > .5: M0(c, 0.0); return
    if t < h:
        m = May(c, kf(t, (0, 1.06), (9, 1.0, em)))
        with m.lop(1): full(c, "#F2662B"); mang(c, ("#F7C531", [(620, -900), (2200, -900), (2200, 3000), (300, 3000)])); chu_bia(c, "ÁO MỚI", 560, "#FFFFFF", 230); mau_di(c, "37b", 700, 1500, 760, t + .4, .3, giay="#2F6FD0"); mau_di(c, "37c", 350, 1540, 960, t, .3)
        keu_mua(c, t, luc(0, "giỏ") - .1, 430, 1400)
    else:
        m = May(c, 1 + 1.6 * q * 2, 540 + 140 * q * 2, 960)
        with m.lop(1): full(c, "#BFE6F2"); mang(c, ("#EF4B6C", [(480, -900), (2200, -900), (2200, 3000), (480, 3000)])); op_trong(c, 240, 1030, .92, t, 0, "so", -3); op_trong(c, 720, 1030, .92 * (1 + .08 * tat(t, ch, .3)), t + 1, 1, "met", 3)
        if q < .1: dan_nhan(c, t, h, 240, 560, "CÒN TRONG?", mau="#2F6FD0", co=60); dan_nhan(c, t, ch, 720, 560, "CHÁO LÒNG?", mau=VANG, chu=MUC, co=60)
    quang_cao(c); toi_goc(c, .2)
# ---------- cảnh mới của bản 'c' ----------
def M0(c, t):                       # tay cầm máy lật cái rẹt: lưng ốp vàng khè la làng
    a = L0(0, "lên") - .12; b = L0(0, "Ốp") - .12; v = L0(0, "vàng") - .1; u = em((t - a) / .28); m = May(c, kf(t, (0, 1.0), (a, 1.04, em), (a + .28, 1.12), (b, 1.0, em), (v, 1.03, em), (v + .16, 1.28), (9, 1.33, em)), kf(t, (b, 540), (v, 540), (v + .16, 500)), kf(t, (v, 960), (v + .16, 960)), 0, rung_(t, (a + .28, .35, 16), (v + .1, .3, 10)))
    with m.lop(1):
        full(c, "#FFD43B" if u < .5 else "#EF4B6C"); mang(c, ("#1F2A5C", [(-900, 1330), (2000, 1130), (2000, 3000), (-900, 3000)]))
        for i in range(12): g = i * 30 + t * 14; q = skia.Path(); q.addPoly([skia.Point(480, 980)] + [skia.Point(480 + 1900 * math.cos(math.radians(g + d)), 980 + 1900 * math.sin(math.radians(g + d))) for d in (0, 14)], True); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .22)))
        c.save(); c.translate(480, 1000 + 8 * math.sin(t * 9)); c.rotate(-6 + 12 * math.sin(math.pi * u)); c.scale(max(.03, abs(math.cos(math.pi * u))), 1)
        if u < .5:
            sv(c, r_(-215, -460, 430, 920, "#22252E", 82, 13) + r_(-190, -434, 380, 868, "#58C6F2", 60, 0) + r_(-60, -414, 120, 34, "#22252E", 17, 0)); chu(c, "LƯNG TUI", 0, -150, 76, "#FFFFFF"); chu(c, "MÀU GÌ?", 0, -60, 84, "#FFFFFF"); sv(c, "".join(c_(s * 70, 90, 46, "#FFFFFF", 9) + c_(s * 70 + 8, 98, 18, MUC, 0) for s in (-1, 1)) + p_("M-50 200 Q0 170 50 200", s=MUC, v=14))
        else: op_trong(c, 0, 0, 1.44, t, 1, "so", 0, noi=.5 + .5 * math.sin(t * 24) if t > b else 0)
        c.restore(); tay_minh(c, 730, 1450, 2.2, -30, "nam", "T")
        if t > v: [sv(c, p_("M0 0 q-24 -34 0 -68 t0 -68", s="#8A9A1E", v=17), x + 10 * math.sin(t * 5 + x), 720 + 40 * math.sin(t * 3 + x), 1.1) for x in (110, 860)]
    dan_nhan(c, t, -.3, 480, 500, "LẬT ĐIỆN THOẠI LÊN!", mau=DO, co=92, den=b); dan_nhan(c, t, b, 480, 500, "ỐP VÀNG KHÈ VẦY HÔNG?", mau=VANG, chu=MUC, co=76); toi_goc(c, .25)
def M1(c, t):                       # quăng ốp cũ vô thùng, ốp thật đập vô giữa sàn diễn
    n = luc(0, "Thay") - .12; q_ = luc(0, "áo") - .1
    if t < n:
        m = May(c, kf(t, (0, 1.12), (.25, 1.0), (n, 1.05, em))); u = _01((t - q_) / max(.3, n - q_ - .08))
        with m.lop(1):
            full(c, "#7ED0E6"); mang(c, ("#FFD43B", [(-900, 1430), (2000, 1330), (2000, 3000), (-900, 3000)])); nv(c, "G", 270, 1620, 880, t, "len_phai", mat="gian", nx=1); x, y = 380 + 390 * u, 820 - 420 * math.sin(math.pi * min(1, u * 1.02)) * .8 + 440 * u * u
            op_trong(c, x, y, .62 * (1 - .15 * u), t, 1, "so", 400 * u, noi=.7); sv(c, p_("M-150 -170 H150 L118 200 H-118 Z", "#8A95A3", 13) + p_("M-172 -180 H172", s=MUC, v=40) + p_("M-172 -180 H172", s="#C9D3DC", v=22) + "".join(p_(f"M{z} -120 L{z*.8:.0f} 160", s="#6B7488", v=10) for z in (-80, 0, 80)), 780, 1440)
        dan_nhan(c, t, .05, 480, 500, "ÁO MƯA CHÁO LÒNG", mau=VANG, chu=MUC, co=92); toi_goc(c, .25); return
    u = t - n; m = May(c, kf(t, (n, 1.5), (n + .2, 1.0, ra), (9, 1.08, em)), 540, 960, 0, lac(t, n + .12, .4, 20))
    with m.lop(1):
        san_dien(c, t); [chum(c, 480 + s * 430, 330, 90 + s * 24 + 8 * math.sin(t * 3 + s), 30, 1400, "#FFF6D0", .5) for s in (-1, 1)]; quang(c, 480, 960, 620, "#FFF6D0", .75)
        hang(c, "37b", 480 - 330 * ra((u - .35) / .3), 1010, 560, -16) if u > .35 else None; hang(c, "37c", 480 + 330 * ra((u - .35) / .3), 1010, 560, 14) if u > .35 else None
        hang(c, "37a", 480, 960, 800 * (1 + .5 * (1 - ra(u / .18))), 3 * math.sin(t * 2.2)); rd = random.Random(int(t * 9)); [quang(c, rd.uniform(40, 920), rd.uniform(1180, 1500), 100, "#FFFFFF", .9) for _ in range(2)]; giay_mau(c, t, n + .12)
    loe_trang(c, .85 * (1 - u / .22)); dan_nhan(c, t, n + .15, 480, 1420, "ỐP VÂN DA", "Ảnh thật của shop", mau=TIM, co=140); toi_goc(c, .4)
CM = {1: ("quet", -1), 2: ("pha", lambda A, B, p: o_mau(A, B, p), .1, .35), 3: ("tron", 540, 950, "#2B1B4D"), 4: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#FFFFFF", .8), .2, .3), 5: ("chui", 480, 900), 6: ("pha", lambda A, B, p: day_mang(A, B, p, 0), .05, .3)}
CHUYEN.clear(); CHUYEN.update({v: CU[k] for k, v in K.items() if k in CU and v}); CHUYEN.update(CM); [CHUYEN.pop(k) for k in list(CHUYEN) if CHUYEN[k] is None]
het([M0, M1, S5, S6, S1, S2, S7, S8, S9])
