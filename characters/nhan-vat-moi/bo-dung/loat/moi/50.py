"""Boxer thun lạnh Kevin Man: "Quần jean trong nồi hấp". Bếp bánh bao nóng rực đổi sang bạc hà mát; vải, đùi gà, bánh bao có mặt mũi, không vẽ người mặc đồ lót."""
import os
NGHI = {(0, 1): .1, (0, 'cuoi'): .2, (1, 'cuoi'): .5, (2, 'cuoi'): .3, (3, 'cuoi'): .4, (4, 'cuoi'): .4, (5, 'cuoi'): .35, (6, 'cuoi'): .35, (7, 'cuoi'): .35, (8, 'cuoi'): .75}
#---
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
