"""Áo phao gile Zutee: "Đi Đà Lạt thành cục nước đá". Đồi thông mù sương, bếp lò trong ngực, múi áo nhốt hơi ấm."""
import os
NGHI = {(0, 'cuoi'): .25, (1, 'cuoi'): .55, (2, 'cuoi'): .35, (3, 'cuoi'): .35, (4, 'cuoi'): .35, (5, 'cuoi'): .35, (6, 'cuoi'): .35, (7, 'cuoi'): .35, (8, 'cuoi'): 1.2}
#---
TEM = ("ÁO PHAO GILE ZUTEE", "46d", "#2F4E80")
CHUYEN.update({1: ("pha", lambda A, B, p: vo_da(A, B, p), .05, .4), 2: ("quet", 1), 3: ("chui", 480, 1000), 4: ("pha", lambda A, B, p: suong(A, B, p), .2, .35), 5: ("doc", -1), 6: ("pha", lambda A, B, p: keo_khoa(A, B, p), .15, .4), 7: ("pha", lambda A, B, p: suong(A, B, p), .2, .35), 8: ("pha", lambda A, B, p: xe_doi(A, B, p), .05, .4)})
def vo_da(A, B, p):                                                   # màn hình vỡ như mặt băng, mảnh rơi xuống
    rd = random.Random(5); o = B.copy(); e = vo(p); W, H = 5, 8; P = {(i, j): (1080 * i / W + (rd.uniform(-70, 70) if 0 < i < W else 0), 1920 * j / H + (rd.uniform(-70, 70) if 0 < j < H else 0)) for i in range(W + 1) for j in range(H + 1)}
    for i in range(W):
        for j in range(H):
            q = [P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]]; m = Image.new("L", A.size, 0); ImageDraw.Draw(m).polygon(q, fill=255); a = A.copy(); ImageDraw.Draw(a).line(q + [q[0]], fill=(235, 250, 255), width=8); dx, dy = int((i - 2) * 130 * e * 2), int(500 * e * (1 + rd.random()) * 2 + (j - 4) * 60 * e); o.paste(a, (dx, dy), m)
    return o
def suong(A, B, p):                                                   # sương mù tràn qua
    im = A if p < .5 else B; k = 1 - abs(2 * p - 1); m = Image.new("L", (135, 240), 0); d = ImageDraw.Draw(m); rd = random.Random(8)
    for i in range(30): x, y, r = -80 + 300 * p + rd.uniform(-60, 135), rd.uniform(0, 240), rd.uniform(26, 54); d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(min(255, v * 1.3 * min(1, k * 1.5) + 255 * max(0, k - .8) * 5))); o = im.copy(); o.paste(Image.new("RGB", im.size, (236, 244, 250)), (0, 0), m.resize(im.size, Image.BILINEAR)); return o
def keo_khoa(A, B, p):                                                # dây kéo mở từ trên xuống, hai bên tách ra
    e = em(p); y = int(2300 * e); o = A.copy(); m = Image.new("L", A.size, 0); d = ImageDraw.Draw(m); w = 1700 * e; d.polygon([(540 - w, -20), (540 + w, -20), (540, max(0, y))], fill=255); o.paste(B, (0, 0), m); d = ImageDraw.Draw(o)
    if p < .97:
        for s in (-1, 1): d.line([(540 + s * w, -20), (540, max(0, y))], fill=(200, 206, 214), width=26)
        d.rounded_rectangle([505, y - 50, 575, y + 40], 16, fill=(240, 200, 70), outline=_hex(MUC)[:3], width=8); d.rounded_rectangle([522, y + 36, 558, y + 150], 14, fill=(240, 200, 70), outline=_hex(MUC)[:3], width=8)
    return o
@lru_cache(None)
def _thong(m1="#3E6F6A", m2="#2F5954"): return lop_svg(r_(122, 470, 36, 110, "#6B4A33", 6) + "".join(p_(f"M140 {y} L{140-w} {y+150} Q140 {y+118} {140+w} {y+150} Z", m1 if i % 2 else m2) for i, (y, w) in enumerate(((330, 128), (220, 104), (110, 80), (10, 56)))), 280, 590)
def da_lat(c, m, t, lanh=1.0, dat=1500):
    with m.lop(.3):
        nen_doc(c, "#A9C3E6" if lanh > .5 else "#FFC9A0", "#E6D9EE" if lanh > .5 else "#FFE9C4", "#F7E6EA", y1=1500); [sv(c, p_(f"M-600 {y} Q-200 {y-190} 200 {y-20} T900 {y-60} T1700 {y} V2400 H-600 Z", mm, 0), bong=False) for y, mm in ((1010, "#B9C6E2"), (1130, "#9DB5D0"))]
    with m.lop(.6): sv(c, p_("M-600 1290 Q-100 1130 420 1260 T1700 1230 V2400 H-600 Z", "#7FA79B", 0), bong=False); [dan(c, _thong(), x, y, k, 1.2 * math.sin(t * 2 + x), neo=(.5, 1)) for x, y, k in ((60, 1330, .72), (250, 1290, .5), (720, 1290, .56), (900, 1330, .8), (1080, 1300, .6))]; [quang(c, (x + t * 40) % 1700 - 300, y, 260, "#FFFFFF", .55, ry=70) for x, y in ((0, 1150), (700, 1230), (1300, 1080))]
    with m.lop(1): sv(c, p_(f"M-600 {dat} Q200 {dat-50} 540 {dat-20} T1700 {dat} V2600 H-600 Z", "#A9CBB0"), bong=False)
def gio_lanh(c, t, n=9, k=1.0): [sv(c, p_("M0 0 H190 Q240 0 236 -34 Q226 -62 200 -46", s="#FFFFFF", v=10), (i * 331 + t * 700 * k) % 1500 - 320, 420 + (i * 173) % 900, .6 + .2 * (i % 3), bong=False) for i in range(n)]
def mac(c, who, x, y, cao, t, dang="", mat="vui", ten="46d", ao=1.0, mo_=0.0, **k):    # nhân vật mặc áo gile thật lên người
    R_ = nv(c, who, x, y, cao, t, dang, mat=mat, **k); w = cao * .375; Y = y - cao * (.375 if who == "T" else .37)
    if ao > 0:
        L = anh_that(ten); r = w / L.w; H_ = cao * .315 / L.h
        if mo_ <= 0: dan(c, L, x, Y, 1, 0, r * ao, H_ * ao)
        else:
            for s in (-1, 1): c.save(); c.translate(x + s * w * .16 * mo_, Y); c.rotate(-s * 5 * mo_); p = skia.Rect.MakeLTRB(-w, -cao, 0, cao) if s < 0 else skia.Rect.MakeLTRB(0, -cao, w, cao); c.clipRect(p); dan(c, L, 0, 0, 1, 0, r, H_); c.restore()
    return R_
DA = "M150 610 L330 545 L640 560 L812 625 L845 1010 L826 1440 L600 1500 L300 1492 L128 1432 L112 980 Z"
def cuc_da(c, x, y, k, t, rot=0.0, a=.30):                            # khối nước đá trong, vẽ đè lên người
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); c.translate(-480, -1020); p = skia.Path(); P = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(150, 600), skia.Point(820, 1480)], [_c4("#DFF6FF", a + .1).toColor(), _c4("#7CC4EC", a).toColor(), _c4("#BDE8FA", a + .1).toColor()]))
    sv(c, f'<path d="{DA}" fill="#9ED8F5" fill-opacity=".16" stroke="{MUC}" stroke-width="11" stroke-linejoin="round"/>', bong=False)
    c.drawPath(skia.Path.Make if False else _duong(DA), P); sv(c, "".join(f'<path d="{d}" fill="#FFFFFF" fill-opacity="{o}"/>' for d, o in (("M190 640 L330 590 L250 1000 L160 1040 Z", .5), ("M640 600 L770 645 L700 860 Z", .34), ("M180 1250 L330 1130 L300 1440 L170 1400 Z", .3), ("M720 1180 L810 1080 L800 1380 L700 1440 Z", .36))) + p_("M330 545 L250 760 L128 990 M640 560 L720 820 L845 1010 M250 760 L720 820", s="#FFFFFF", v=6, them='stroke-opacity=".6"') + "".join(p_(f"M{x} 1478 L{x+18} {1478+h} L{x+40} 1482 Z", "#CDEFFC", 7) for x, h in ((190, 70), (300, 110), (430, 64), (560, 96), (690, 60))), bong=False); c.restore()
@lru_cache(None)
def _duong(d):
    import re as _r; q = [float(v) for v in _r.findall(r"-?\d+", d)]; p = skia.Path(); p.moveTo(q[0], q[1]); [p.lineTo(q[i], q[i + 1]) for i in range(2, len(q), 2)]; p.close(); return p
def M0(c, t):
    n = luc(0, "cục", 0) - .12; g = luc(0, "áo", 0) - .1; m = May(c, kf(t, (0, 1.26), (.55, 1.06, em), (n, 1.06), (n + .16, 1.2), (6, 1.25, em)), 480, kf(t, (0, 900), (.55, 960), (9, 980)), 0, rung_(t, (0, .35, 14), (n, .35, 16))); da_lat(c, m, t)
    with m.lop(1):
        gio_lanh(c, t); r = 1.6 * math.sin(t * 34) * (.4 + .6 * (t % .7 < .3)); c.save(); c.rotate(r, 480, 1500); nv(c, "T", 480, 1470, 860, 0, "om", mat="soc", noi=0, chop=0, bong=False, nx=.4 * math.sin(t * 3)); cuc_da(c, 480, 1040, 1.0, t); c.restore()
        if t > g: X = kf(t, (g, 1200), (g + .3, 850)); nv(c, "G", X, 1720, 640, t, "la_lang", mat="soc", nx=-1.3)
    dan_nhan(c, t, -.3, 480, 480, "ÁO THUN, ĐÀ LẠT", mau="#2F6FC4", co=100, den=n); dan_nhan(c, t, n, 480, 480, "THÀNH CỤC NƯỚC ĐÁ!", mau=DO, co=92); toi_goc(c, .4)
def S1(c, t):
    d = luc(0, "gile") - .15; m = May(c, kf(t, (0, 1.14), (.35, 1), (9, 1.05, em)), 480, 960, 0, rung_(t, (.26, .3, 16)))
    with m.lop(1): nen_doc(c, "#FFD79A", "#F58A5B"); tia_xoay(c, t, "#FFE9C0", 480, 930, 16, 12, .75); quang(c, 480, 930, 580, "#FFFFFF", .7); y = kf(t, (0, -1300), (.26, 34, rot_v), (.43, 0, em)); hang(c, "46c", 640, 880 - y * .6, 560, 8 + math.sin(t * 2)); hang(c, "46d", 420, 960 + y, 690, -3 + 1.4 * math.sin(t * 2.2)); tan_ra(c, t, .26, 480, 930, 18, 440, 780, "#FFFFFF", 22); giay_mau(c, t, .3, 480, 900, 40)
    dan_nhan(c, t, d, 480, 1400, "ÁO GILE ZUTEE", "Cổ cao, form rộng", mau="#2F4E80", co=104); anh_shop(c, t, .5, 1516); lap_lanh(c, t, ((170, 640, 1.1), (850, 640, 1)))
def rot_v(x): return _01(x) ** 2
def S2(c, t):
    h = luc(0, "hai") - .1; th = luc(0, "thọc") - .1; q = ra((t - th) / .3); m = May(c, kf(t, (0, 1.06), (.3, 1), (th, 1.02), (th + .25, 1.12), (9, 1.16, em)), 480, kf(t, (th, 960), (th + .25, 1100)))
    with m.lop(1):
        full(c, "#CFE3F5"); cham_nen(c, "#FFFFFF", 140, 24, t * 16, .7); L = anh_that("46d"); w = 760; hang(c, "46d", 480, 1000, w); H_ = w * L.h / L.w; y0 = 1000 - H_ / 2
        for s in (-1, 1):
            px, py = 480 + s * w * .335, y0 + H_ * .73
            if t > h: sv(c, f'<ellipse cx="0" cy="0" rx="64" ry="138" fill="none" stroke="{VANG}" stroke-width="15"/>', px, py, nay((t - h - .1 * (s > 0)) / .3) * (1 - _01((t - th) / .15)), s * 3, bong=False) if t < th + .15 else None
            if t > th - .1: tay_minh(c, px + s * (330 - 300 * q), py + 40 - 34 * q, 1.75, -s * 82, "nam", "T"); c.save(); c.clipRect(skia.Rect.MakeLTRB(480 - (px - 480) * 1 if False else (480 if s > 0 else px + 12), py - 130, (px - 12 if s > 0 else 480), py + 150)); hang(c, "46d", 480, 1000, w); c.restore()
            if q > .9: [sv(c, p_(f"M0 0 Q{18*math.sin(t*5+i)} -34 0 -66 Q-18 -96 0 -128", s="#FF9C5A", v=11, them='stroke-opacity=".8"'), px - s * 60 + 44 * (i - 1), py - 160 - 20 * ((t * 2 + i * .4) % 1), .8, bong=False) for i in range(3)]
    dan_nhan(c, t, h, 480, 480, "2 TÚI BÊN HÔNG", mau="#2F4E80", co=104, den=th); dan_nhan(c, t, th, 480, 480, "ẤM TAY LIỀN!", mau=DO, co=114); anh_shop(c, t, .3, 1490)
def lua(c, x, y, k, t, i=0, mat="cuoi", rot=0.0): w = 8 * math.sin(t * 9 + i); sv(c, p_(f"M0 60 C-64 56 -66 -10 -34 -40 Q-30 -12 -14 -10 C-26 -60 {w:.0f} -84 {10+w:.0f} -112 C24 -70 70 -46 60 10 C54 48 34 60 0 60 Z", "#FF7A3C", 7) + p_(f"M0 52 C-34 48 -34 10 -10 -8 Q{w/2:.0f} -34 6 -48 C16 -20 38 0 32 24 C28 44 18 52 0 52 Z", "#FFC93C", 0) + g_(mat_vat(mat), "translate(0 12) scale(.5)"), x, y, k, rot, bong=False)
def S3(c, t):
    b = luc(0, "nằm") - .2; g = luc(0, "Giữ") - .1; m = May(c, kf(t, (0, 1.0), (b - .05, 1.02), (b + .25, 1.35), (g, 1.38), (g + .3, 1.02, em), (9, 1.06, em)), 480, kf(t, (0, 960), (b, 960), (b + .25, 1130), (g, 1130), (g + .3, 960)))
    with m.lop(1):
        nen_doc(c, "#2B2550", "#6B3A6E"); quang(c, 480, 1180, 480 + 30 * math.sin(t * 7), "#FF8A3C", .8); nv(c, "T", 480, 1830, 1330, t, "xoe" if t < g else "om", mat="vui" if t < g else "cuoi", ny=1, bong=False); k = nay((t - .35) / .35)
        c.save(); c.translate(480, 1300); c.scale(k, k); sv(c, r_(-210, -170, 420, 350, "#4A4F63", 60) + r_(-160, -112, 320, 230, "#2A1410", 34) + "".join(r_(x, -200, 26, 44, "#7C8398", 8, 5) for x in (-120, -13, 94)) + p_("M-190 200 V236 M190 200 V236", s=MUC, v=26)); c.save(); c.clipRect(skia.Rect.MakeLTRB(-154, -200, 154, 114)); [lua(c, x, 60, 1.15 * (1 + .1 * math.sin(t * 8 + x)), t, i) for i, x in enumerate((-86, 86, 0))]; c.restore(); sv(c, "".join(p_(f"M{x} -108 V116", s="#7C8398", v=9) for x in (-100, 100)), bong=False); c.restore()
        if t > g + .1: q = nay((t - g - .1) / .35); hang(c, "46d", 480, 1400, 640, 0, k=q)
    dan_nhan(c, t, .2, 480, 480, "CÁI BẾP LÒ TRONG NGƯỜI", mau="#E8642C", co=80, den=b); dan_nhan(c, t, b, 480, 480, "NGỰC VỚI BỤNG", mau="#E8642C", co=100, den=g); dan_nhan(c, t, g, 480, 480, "GIỮ ẤM CHỖ NÀY!", mau=DO, co=100); dan(c, dong_nho("Hình minh họa", 26), 480, 1490)
def S4(c, t):
    b = luc(0, "Hơi") - .1; h = luc(0, "hết") - .1; m = May(c, kf(t, (0, 1.12), (.35, 1), (9, 1.05, em)), 480, 980, 0, lac(t, h, .3, 12))
    with m.lop(1):
        full(c, "#BFD9F2"); gio_lanh(c, t, 8, .8); c.drawRect(skia.Rect.MakeLTRB(-600, 1180, 1700, 2600), skia.Paint(Color4f=_c4("#FFB98A")))
        for i in range(-1, 5):
            X = 90 + 260 * i; sv(c, p_(f"M{X-128} 1180 V860 Q{X-128} 720 {X} 720 Q{X+128} 720 {X+128} 860 V1180 Q{X} 1220 {X-128} 1180 Z", "#3A4A6B") + p_(f"M{X-88} 1130 V880 Q{X-88} 768 {X} 768 Q{X+88} 768 {X+88} 880 V1130 Z", "#EAF6FF", 6), bong=False)
            [sv(c, c_(0, 0, 25, "#CDE9FF", 5) + (g_(mat_vat("cuoi" if t < h else "vui"), "scale(.4)") if q in (1, 4) else ""), X + (-46, 0, 46, -30, 26)[q] + 6 * math.sin(t * 3 + q + i), (862, 830, 890, 980, 1050)[q] + 8 * math.sin(t * 4 + q * 2 + i), 1.0, bong=False) for q in range(5)]
        for i in range(4): u = (t * 1.3 + i * .37) % 1; y = 1420 - 210 * math.sin(min(1, u * 1.4) * 1.57) if u < .72 else 1210 + 210 * (u - .72) / .28; y = 1410 if t < b else y; lua(c, 150 + 220 * i, y, .95, t, i, "vui" if t < b else "soc" if u < .72 else "met")
        [sv(c, c_(0, 0, 56, "#7FB6EA") + p_("M-52 -20 Q-80 -60 -40 -70 Q-10 -90 10 -60", "#7FB6EA", 7) + g_(mat_vat("gian"), "scale(.85)"), 200 + 270 * i, 640 + 26 * abs(math.sin(t * 6 + i)), .85, 8 * math.sin(t * 6 + i), bong=False) for i in range(3)]
    dan_nhan(c, t, .15, 480, 480, "NHỐT KHÔNG KHÍ LẠI", mau="#2F4E80", co=88, den=h); dan_nhan(c, t, h, 480, 480, "HẾT ĐƯỜNG TRỐN!", mau=DO, co=100); dan(c, dong_nho("Hình minh họa ruột áo", 26), 480, 1500)
def S5(c, t):
    P = [luc(0, 0) - .05, luc(0, "chạy") - .1, luc(0, "chụp") - .1, luc(0, "gặm") - .1, luc(0, "khỏi") - .1]; i = max(k for k in range(5) if t >= P[k] or k == 0); u = t - P[i]; m = May(c, 1.0 + .1 * (1 - ra(u / .25)), 480, 960); da_lat(c, m, t, 0)
    with m.lop(1):
        k = .9 + .1 * nay(u / .25)
        if i == 0: mac(c, "T", 480, 1500, 900 * k, t, "xoe", "cuoi")
        elif i == 1: [c.drawLine((j * 260 - t * 1400) % 1500 - 300, 1540, (j * 260 - t * 1400) % 1500 - 140, 1540, skia.Paint(StrokeWidth=14, Color4f=_c4("#FFFFFF"))) for j in range(6)]; mac(c, "T", 440, 1420 + 6 * math.sin(t * 30), 780, t, "xoe", "cuoi", nx=1.2, bong=False); dan(c, xe_may(), 500, 1330 + 6 * math.sin(t * 30), 1.15)
        elif i == 2: mac(c, "T", 330, 1500, 800, t, "xoe_phai", "cuoi", nx=1); mac(c, "G", 680, 1500, 700, t, "len_troi", "cuoi", "46c"); loe_trang(c, .8 * tat(t, P[2] + .25, .3)); sv(c, "".join(p_(d, s="#FFFFFF", v=14) for d in ("M80 760 V640 H200", "M880 760 V640 H760", "M80 1440 V1560 H200", "M880 1440 V1560 H760")), bong=False)
        elif i == 3: r_t = mac(c, "T", 480, 1700, 1150, t, "gay_co", "cuoi" if int(t * 6) % 2 else "vui", bong=False); sv(c, p_("M-150 0 Q-150 -44 -90 -48 H110 Q170 -40 170 0 Q170 40 110 48 H-90 Q-150 44 -150 0 Z", "#FFC93C") + "".join(c_(x, y, 13, "#E8A23C", 0) for x in range(-110, 130, 34) for y in (-24, 0, 24)) + "".join(p_(f"M{x} -30 l22 60", s="#7A4B2A", v=8) for x in (-70, 0, 70)) + p_("M168 -14 Q240 -50 262 -10 Q240 40 168 16 Z", "#7CB65A"), 560, 1090 + 8 * math.sin(t * 20), 1.1, -10)
        else: mac(c, "T", 480, 1500, 900 * k, t, "len_troi", "cuoi"); tan_ra(c, t, P[4], 480, 1000, 14, 300, 520, VANG, 16)
    for j, s in enumerate(("HÔNG CÓ TAY ÁO", "CHẠY XE", "CHỤP HÌNH", "GẶM BẮP NƯỚNG", "KHỎI VƯỚNG!")): dan_nhan(c, t, P[j], 480, 480, s, mau=(DO, "#2F6FC4", "#8A6BBE", "#E8842C", XANH)[j], co=108, den=P[j + 1] if j < 4 else 9e9)
def S6(c, t):
    a, b, d = luc(0, "áo") - .15, luc(0, "kéo") - .12, luc(0, "nóng") - .1; m = May(c, kf(t, (0, 1.05), (.3, 1), (b + .1, 1.0), (b + .4, 1.08, em), (d, 1.08), (d + .25, 1.0), (9, 1.03, em)), 480, 960)
    with m.lop(1):
        full(c, ("#E4F0DC", "#DCE8F7", "#FFE3CF")[0 if t < b else 1 if t < d else 2]); soc_nen(c, "#FFFFFF", 110, t * 20, 180, .45)
        if t < b: nv(c, "T", 480, 1470, 880, t, "tay_hong", mat="vui"); tan_ra(c, t, a + .1, 480, 1100, 12, 240, 400, "#FFFFFF", 16)
        elif t < d:
            q = _01((t - b) / .5); mac(c, "T", 480, 1470, 880, t, "om" if q > .9 else "xoe", "cuoi", mo_=1 - q if q < 1 else 0); sv(c, r_(-12, -20, 24, 40, VANG, 6, 5) + r_(-7, 18, 14, 40, VANG, 6, 5), 480, 1270 - 290 * q, 1.1)
        else: mac(c, "T", 480, 1470, 880, t, "xoe", "cuoi", mo_=nay((t - d) / .3)); [sv(c, p_(f"M0 0 Q24 -34 0 -66 Q-24 -96 0 -128", s="#FF8A3C", v=13), 480 + s * 250, 960 - 60 * ((t * 1.6 + s * .3) % 1), 1, bong=False) for s in (-1, 1)]
    buoc(c, t, [(a, "ÁO NỈ Ở TRONG"), (b, "KÉO TỚI CỔ"), (d, "NÓNG THÌ MỞ")], "#2F4E80", y=480, co=92)
def S7(c, t):
    h = luc(0, "hai") - .1; n = luc(0, "Nhớ") - .1; s_ = luc(0, "coi") - .1; m = May(c, kf(t, (0, 1.06), (.3, 1), (9, 1.05, em)), 480, 960)
    if t < s_:
        da_lat(c, m, t)
        with m.lop(1):
            gio_lanh(c, t, 7); mac(c, "T", 480, 1540, 980, t, "xoe" if t < n else "tay_hong", "buon" if t < n else "cuoi")
            if h < t < n:
                for s in (-1, 1): k = nay((t - h - .1) / .3); [sv(c, p_("M-14 0 L0 74 L14 0 Z", "#BFE9FB", 6), 480 + s * (230 + 34 * i), 1236 - 34 * i, k, bong=False) for i in range(4)]; no_sao(c, t, h + .15 + .1 * (s > 0), 480 + s * 290, 1000, "LẠNH!", "#3E9FC4", 84)
            if t > n: [tich_x(c, 480 + s * 300, 1040, 1.2 * nay((t - n - .15) / .3), True) for s in (-1, 1)]
    else:
        with m.lop(1):
            full(c, "#DCE8F7"); cham_nen(c, "#FFFFFF", 140, 24); hang(c, "46d", 480, 860, 430, 0); sz = ("M", "L", "XL", "2XL", "3XL"); [sv(c, r_(-78, -78, 156, 156, "#FFFFFF" if int((t - s_) * 5) % 5 != i else VANG, 30), 140 + 170 * i, 1300, nay((t - s_ - .08 * i) / .25)) or chu(c, q, 140 + 170 * i, 1300, 66, MUC, nay((t - s_ - .08 * i) / .25)) for i, q in enumerate(sz)]
    dan_nhan(c, t, h, 480, 480, "TAY THÌ TỰ LO!", mau="#2F6FC4", co=108, den=n); dan_nhan(c, t, n, 480, 480, "ÁO DÀI TAY Ở TRONG", mau=XANH, co=88, den=s_); dan_nhan(c, t, s_, 480, 480, "COI BẢNG SIZE", mau=DO, co=108)
def S8(c, t):
    g = luc(0, "Gửi") - .1; v = luc(0, "vali") - .15; e = SC_LEN[SC]; z = e - 1.0
    if t >= e - .1: M0(c, 0.0); return
    if t < g:
        m = May(c, kf(t, (0, 1.08), (.3, 1), (9, 1.03, em)), 480, 960)
        with m.lop(1): nen_doc(c, "#FFD79A", "#F58A5B"); tia_xoay(c, t, "#FFE9C0", 480, 930, 16, 12, .75); hang(c, "46c", 640, 880, 470, 8); hang(c, "46d", 400, 930, 570, -3 + 1.4 * math.sin(t * 2.2))
        dan_nhan(c, t, .1, 480, 480, "Ở GIỎ HÀNG", mau=DO, co=104); gio_goc(c, t); return
    m = May(c, kf(t, (g, 1.06), (g + .3, 1), (z, 1), (e, 1.26, em)), 480, kf(t, (z, 960), (e, 900))); da_lat(c, m, t)
    with m.lop(1):
        nv(c, "T", 480, 1470, 860, t, "xoe" if t < z else "om", mat="cuoi" if t < z else "soc", bong=t < z)
        if v < t < z + .1:
            k = nay((t - v) / .3); c.save(); c.translate(480, 1420); c.scale(k, k); sv(c, r_(-330, -30, 660, 230, "#D9743C", 40) + p_("M-300 -30 L-330 -210 H330 L300 -30 Z", "#F29A5B") + p_("M-290 -40 L-312 -190 H312 L290 -40 Z", "#7A3F1E", 6)); [sv(c, p_("M-60 -50 L-110 -20 L-84 22 L-58 8 V80 H58 V8 L84 22 L110 -20 L60 -50 Q0 -16 -60 -50 Z", mm), -210 + 105 * i, -20 - 20 * (i % 2), .95, -12 + 6 * i) for i, mm in enumerate(("#F0525A", "#FFC93C", "#35B5AC", "#8A6BBE", "#FFFFFF"))]; sv(c, r_(-330, 40, 660, 160, "#D9743C", 40) + p_("M-60 100 H60", s=MUC, v=14)); c.restore()
        if t > z: gio_lanh(c, t, 10, 1.4); q = _01((t - z - .3) / .35); cuc_da(c, 480, 1040, .9 + .1 * nay(q), t, 0, .30) if q > 0 else None
    dan_nhan(c, t, g, 480, 480, "ĐỨA SẮP ĐI ĐÀ LẠT", mau="#2F6FC4", co=92, den=v); dan_nhan(c, t, v, 480, 480, "VALI TOÀN ÁO THUN", mau=DO, co=92, den=z + .3); no_sao(c, t, z + .35, 480, 610, "CẠCH!", "#3E9FC4", 130) if t > z + .35 else None; toi_goc(c, .4)
het([M0, S1, S2, S3, S4, S5, S6, S7, S8])
