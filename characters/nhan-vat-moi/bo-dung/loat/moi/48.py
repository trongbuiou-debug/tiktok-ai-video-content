"""Bàn chải Papoo: "Cái răng tuột quần". Nướu là cái quần hồng của răng, chà mạnh thì quần tụt, lộ hai chân răng. Thế giới trong miệng, hồng san hô và bạc hà."""
import os
NGHI = {(0, 'cuoi'): .3, (1, 'cuoi'): .5, (2, 'cuoi'): .35, (3, 'cuoi'): .3, (4, 'cuoi'): .55, (5, 'cuoi'): .35, (6, 'cuoi'): .35, (7, 'cuoi'): .35, (8, 1): .1, (8, 'cuoi'): .7}
#---
TEM = ("BÀN CHẢI PAPOO", "48b", "#1E2F6E")
CHUYEN.update({1: ("pha", lambda A, B, p: bot_tran(A, B, p), .2, .35), 2: ("chui", 640, 900), 3: ("pha", lambda A, B, p: dai_cheo(A, B, p, ("#F27A92", "#FFFFFF", "#6FD0C0")), .1, .4), 4: ("pha", lambda A, B, p: cua_cuon(A, B, p), .05, .4), 5: ("quet", 1), 6: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#8FD3F2"), .2, .4), 7: ("doc", 1), 8: ("pha", lambda A, B, p: bot_tran(A, B, p), .2, .35)})
def bot_tran(A, B, p):                                                # bọt kem đánh răng phủ kín rồi tan
    im = (A if p < .5 else B).copy(); rd = random.Random(4); d = ImageDraw.Draw(im); k = 1 - abs(2 * p - 1)
    for i in range(90): x, y = rd.uniform(-60, 1140), rd.uniform(-60, 1980); r = rd.uniform(90, 190) * max(0, min(1, k * 1.7 - .5 * rd.random())); r > 4 and d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=(205, 236, 244), width=6)
    if k > .93: im.paste((255, 255, 255), (0, 0, *im.size))
    return im
HN, HD = "#F58AA0", "#D9607A"
def mieng_nen(c, t): nen_doc(c, "#B8304A", "#E0566E", "#F27A8C"); sv(c, p_("M-600 1500 Q480 1330 1700 1500 V2600 H-600 Z", "#F58AA0", 9), bong=False); [sv(c, p_("M0 0 Q18 -26 36 0", s="#D9607A", v=8), (i * 217) % 1150 - 40, 1580 + (i * 97) % 300, 1, bong=False) for i in range(16)]
def rang(c, x, y, k, t, tut=0.0, mat="soc", nx=0.0, che=True, sach=1.0, run=0.0):       # răng đứng ở (x, y chân); tut 0..1: quần nướu tụt
    c.save(); c.translate(x + run * 7 * math.sin(t * 40), y); c.scale(k, k); q = 250 * tut
    sv(c, p_("M-196 -330 L-150 -30 Q-146 10 -104 10 Q-62 10 -58 -30 L-30 -210 Q0 -250 30 -210 L58 -30 Q62 10 104 10 Q146 10 150 -30 L196 -330 Z", "#F2DFA6"), bong=False)       # chân răng vàng
    sv(c, p_("M-206 -300 Q-268 -470 -232 -640 Q-206 -760 -96 -742 Q-30 -730 0 -706 Q30 -730 96 -742 Q206 -760 232 -640 Q268 -470 206 -300 Q110 -262 0 -270 Q-110 -262 -206 -300 Z", "#FFFFFF" if sach > .5 else "#F6EFC9") + p_("M-190 -620 Q-190 -690 -120 -700", s="#DCEBF5", v=18))
    sv(c, g_(mat_vat(mat, nx=nx, noi=0), "translate(0 -500) scale(1.9)"), bong=False); [sv(c, c_(s * 150, -430, 30, "#FFB3C0", 0, 18), bong=False) for s in (-1, 1)]
    # quần nướu: cạp ở y=-330+q
    w0, w1 = 222 - 40 * tut, 176; Y = -330 + q; H = -10 - Y; g = 30 * tut
    sv(c, p_(f"M{-w0} {Y} Q0 {Y+34} {w0} {Y} L{w1} {30} Q{120} {52} {60} {34} L{24} {30-H*.42:.0f} Q0 {14-H*.5:.0f} -24 {30-H*.42:.0f} L-60 34 Q-120 52 {-w1} 30 Z", HN) + p_(f"M{-w0} {Y} Q0 {Y+34} {w0} {Y} L{w0-5} {Y+42} Q0 {Y+78} {-w0+5} {Y+42} Z", HD, 7) + "".join(p_(f"M{-150+i*62} {Y+80+(i%2)*14:.0f} q24 {14+g:.0f} 50 0", s=HD, v=7) for i in range(5) if H > 120), bong=False)
    if tut > .3 and che: sv(c, p_(f"M-214 -390 Q-320 {-330+20*math.sin(t*12):.0f} -120 {Y+10:.0f}", s=MUC, v=34) + p_(f"M-214 -390 Q-320 {-330+20*math.sin(t*12):.0f} -120 {Y+10:.0f}", s="#FFFFFF", v=20) + p_(f"M214 -390 Q320 {-330-20*math.sin(t*12):.0f} 120 {Y+10:.0f}", s=MUC, v=34) + p_(f"M214 -390 Q320 {-330-20*math.sin(t*12):.0f} 120 {Y+10:.0f}", s="#FFFFFF", v=20) + c_(-120, Y + 14, 24, "#FFFFFF", 7) + c_(120, Y + 14, 24, "#FFFFFF", 7), bong=False)
    c.restore()
def cay(c, x, y, k=1.0, rot=0.0, mau="#EDB4B9", sang="#FBDDE0", cung=False):   # bàn chải vẽ: đầu lông hướng xuống tại (x, y), cán chạy sang phải
    l = "".join(p_(f"M{-118+i*17} 0 L{-122+i*17+(i%3-1)*(9 if cung else 3)} {96 if i%2 else 82}", s=("#3A2A3E", "#D93A5E", "#8A93A8")[i % 3] if not cung else ("#7A5A3A", "#A9813F", "#5A4030")[i % 3], v=15) for i in range(15))
    sv(c, g_(l + r_(-136, -46, 270, 56, "#F4F7FB", 26) + p_("M130 -20 C210 -20 250 -44 330 -46", s=MUC, v=46) + p_("M130 -20 C210 -20 250 -44 330 -46", s="#F4F7FB", v=30) + r_(316, -86, 620, 84, mau, 42) + p_("M350 -64 H890", s=sang, v=14), "translate(0 -96)"), x, y, k, rot)
def M0(c, t):
    n = luc(0, "cái", 0) - .12; T_ = _01((t + .35) / max(.5, n)) ; tu = .30 + .55 * em((t - n) / .25) + .05 * math.sin(t * 20) * (t < n); m = May(c, kf(t, (0, 1.22), (.5, 1.02, em), (n, 1.03), (n + .16, 1.18), (6, 1.24, em)), 480, kf(t, (0, 960), (n, 1000), (n + .16, 1080)), 0, rung_(t, (0, .4, 14), (n, .4, 18)))
    with m.lop(.8): mieng_nen(c, t); [rang(c, x, 1420, .72, t, 0, "soc", nx=s) for x, s in ((20, 1), (940, -1))]
    with m.lop(1):
        rang(c, 480, 1470, 1.18, t, tu, "soc", nx=.5 * math.sin(t * 6), run=1)
        X = 470 + 210 * math.sin(t * 21) if t < n + .1 else kf(t, (n + .1, 470), (n + .4, 1500)); cay(c, X, 820 + 0 * t, 1.25, -8, "#7C8398", "#B8BFCE", True); [c.drawCircle(480 + 330 * math.cos(i * 1.9 + t * 3), 860 + 150 * math.sin(i * 2.7 + t * 4), 22 + 13 * (i % 3), skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .92))) for i in range(12)] if t < n + .15 else None
    dan_nhan(c, t, -.3, 480, 480, "NHẸ TAY THÔI!!!", mau=DO, co=112, den=n); dan_nhan(c, t, n, 480, 480, "RĂNG TUỘT QUẦN!", mau=DO, co=104); toi_goc(c, .4)
def S1(c, t):
    d = luc(0, "bàn") - .12; m = May(c, kf(t, (0, 1.14), (.35, 1), (9, 1.05, em)), 480, 960, 0, rung_(t, (.28, .3, 16)))
    with m.lop(1): nen_doc(c, "#E3FBF5", "#7FDCCB"); tia_xoay(c, t, "#FFFFFF", 480, 930, 16, 12, .65); quang(c, 480, 930, 580, "#FFFFFF", .9); y = kf(t, (0, -1300), (.28, 34, rot_v), (.45, 0, em)); hang(c, "48v", 340, 930 + y, 420, -4 + 1.4 * math.sin(t * 2.2)); hang(c, "48b", 710, 830 - y * .7, 370, 6 + 2 * math.sin(t * 2), k=nay((t + .1) / .5)); tan_ra(c, t, .28, 480, 930, 18, 440, 780, "#FFFFFF", 22); giay_mau(c, t, .3, 480, 900, 40)
    dan_nhan(c, t, d, 480, 1400, "BÀN CHẢI PAPOO", "Lông mềm, vỉ 3 cây", mau="#1E2F6E", co=100); anh_shop(c, t, .5, 1516); lap_lanh(c, t, ((180, 620, 1.1), (860, 1120, 1)))
def rot_v(x): return _01(x) ** 2
def S2(c, t):
    b = luc(0, "ôm") - .15; k_ = luc(0, "len") - .1; m = May(c, kf(t, (0, 1.12), (.35, 1), (b - .05, 1.03, em), (b + .2, 1.0), (k_, 1.02), (k_ + .3, 1.16), (9, 1.2, em)), 480, 1000)
    with m.lop(1):
        nen_doc(c, "#D6F6EE", "#9FE3D5")
        if t < b:
            hang(c, "48b", 480, 1000, 760, -4 + 3 * math.sin(t * 2.2)); [dan(c, nhan(f"{i+1}", "", (DO, "#1E2F6E", "#3E9FC4")[i], "#FFFFFF", 84, 0), (420, 640, 790)[i], (980, 860, 1090)[i], nay((t - .35 - .22 * i) / .25)) for i in range(3)]
        else:
            [sv(c, p_("M-150 260 V-60 Q-150 -170 -50 -160 Q0 -150 50 -160 Q150 -170 150 -60 V260 Z", "#FFFFFF") + p_("M-110 -50 Q-106 -110 -60 -114", s="#DCEBF5", v=15) + g_(mat_vat("cuoi"), "translate(0 40) scale(1.1)"), 170 + 310 * i, 1240, 1, bong=False) for i in range(3)]; c.drawRect(skia.Rect.MakeLTRB(-600, 1470, 1700, 2600), skia.Paint(Color4f=_c4(HN))); c.drawRect(skia.Rect.MakeLTRB(-600, 1466, 1700, 1478), skia.Paint(Color4f=_c4(MUC)))
            X = 60 * math.sin(t * 6); y0 = 830
            for i in range(27): x = 70 + 34 * i; r = min(abs(x + X - 325), abs(x + X - 635)); L = 250 + 130 * max(0, 1 - r / 60) * em((t - k_ + .2) / .3) - 26 * (i % 2); sv(c, p_(f"M{x} {y0} q{14*math.sin(i)+10*math.sin(t*6):.0f} {L/2:.0f} {X*.4:.0f} {L:.0f}", s=("#3A2A3E", "#D93A5E", "#8A93A8")[i % 3], v=17), X * .6, 0, bong=False)
            sv(c, r_(-20, 700, 1000, 150, "#F4F7FB", 60) + p_("M40 740 H900", s="#FFFFFF", v=18), X * .6, 0)
            if t > k_ + .1: [vong_song(c, t, k_ + .1, x, 1130, 90, DO, 14, .7) for x in (325, 635)]
    dan_nhan(c, t, .15, 480, 480, "3 TẦNG LÔNG MỀM", mau="#1E2F6E", co=100, den=b); dan_nhan(c, t, b, 480, 480, "ÔM THÂN RĂNG", mau="#1E9A85", co=108, den=k_); dan_nhan(c, t, k_, 480, 480, "LEN VÔ KẼ!", mau=DO, co=120); anh_shop(c, t, .3, 1500) if t < b else dan(c, dong_nho("Hình minh họa", 26), 480, 1500)
def S3(c, t):
    m = May(c, kf(t, (0, 1.2), (.3, 1.04), (9, 1.1, em)), 480, 1000, 0, (6 * math.sin(t * 43), 5 * math.cos(t * 51)))
    with m.lop(1):
        full(c, "#8FD3F2"); soc_nen(c, "#A9DFF7", 90, t * 200, 300); dau_to(c, "T", 480, 1010, 2.9, t, "soc", 4 * math.sin(t * 20), nx=0); X = 120 * math.sin(t * 24); [c.drawCircle(480 + 170 * math.cos(i * 2.2) + X * .3, 1130 + 60 * math.sin(i * 1.7), 40 + 16 * (i % 3), skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .96))) for i in range(9)]; cay(c, 480 + X, 1180, .95, 0, "#7C8398", "#B8BFCE", True); tay_minh(c, 1010 + X, 1090, 2.0, -40, "nam", "T")
    dan_nhan(c, t, .1, 480, 480, "CHÀ MẠNH MỚI SẠCH?", mau="#2F6FC4", co=90)
def S4(c, t):
    b, d, e = luc(0, "Chà") - .1, luc(0, "tụt") - .15, luc(0, "uống") - .15; o = luc(0, "ê") - .1; tu = .0 + .25 * em((t - b) / (d - b)) * (t > b) + .7 * em((t - d) / .4); m = May(c, kf(t, (0, 1.1), (.35, 1), (d, 1.0), (d + .2, 1.12), (e, 1.12), (e + .25, 1.0), (o, 1.0), (o + .15, 1.2), (9, 1.24)), 480, kf(t, (d, 960), (d + .2, 1120), (e, 1120), (e + .25, 960)), 0, rung_(t, (d, .3, 14), (o, .6, 20)))
    with m.lop(1):
        if t < o: mieng_nen(c, t)
        else: full(c, "#22264B" if int(t * 14) % 2 else "#3E9FC4"); tia_toc(c, t, 1.0, 480, 1000, "#FFFFFF", 480)
        rang(c, 480, 1470, 1.05, t, tu, "cuoi" if t < b else "soc" if t > d else "buon", run=1 if t > o else 0, che=t < e)
        if t < b: tan_ra(c, t, luc(0, "quần") - .1, 480, 1290, 12, 260, 380, "#FFFFFF", 16); mui_ten(c, 860, 1080, 720, 1230, VANG, 24)
        if b < t < e: cay(c, 480 + 190 * math.sin(t * 22), 960, 1.05, -8, "#7C8398", "#B8BFCE", True)
        if t > d + .3 and t < o: [sv(c, p_("M0 0 L-44 -44 M-44 -8 V-44 H-8", s=VANG, v=15), 480 + s * 210, 1400, nay((t - d - .3) / .25), 0 if s > 0 else 90, bong=False) for s in (-1, 1)]
        if t > e:
            q = em((t - e) / .35); [sv(c, r_(-52, -52, 104, 104, "#CDEFFC", 22) + p_("M-26 -22 L4 -30", s="#FFFFFF", v=12), 480 + (i - 1) * 190 + 14 * math.sin(t * 5 + i), kf(t, (e, 380), (e + .5, 1500 - 120 * (i % 2), rot_v)), .9, 40 * i + t * 60) for i in range(3)]
            if t > o: [sv(c, p_("M0 0 L46 -90 L6 -84 L40 -190 L-46 -66 L-6 -72 Z", VANG), 480 + s * dx, dy, 1.3 + .2 * math.sin(t * 30), s * 24, bong=False) for s in (-1, 1) for dx, dy in ((330, 900), (300, 1300))]
    dan_nhan(c, t, .2, 480, 480, "NƯỚU = QUẦN CỦA RĂNG", mau=HD, co=82, den=b); dan_nhan(c, t, b, 480, 480, "CHÀ MẠNH HOÀI...", mau="#5A6478", co=98, den=d); dan_nhan(c, t, d, 480, 480, "LỘ CHÂN RĂNG!", mau=DO, co=108, den=o); dan_nhan(c, t, o, 480, 480, "Ê TỚI ÓC!!!", mau=DO, co=130); dan(c, dong_nho("Hình minh họa", 26), 480, 1510)
def S5(c, t):
    a, b, d = luc(0, "nghiêng") - .12, luc(0, "đưa") - .12, luc(0, "đủ") - .12; m = May(c, kf(t, (0, 1.06), (.3, 1), (9, 1.03, em)), 480, 960); i = 0 if t < b else 1 if t < d else 2
    with m.lop(1):
        full(c, ("#D6F6EE", "#FFE9EE", "#FFF3C9")[i]); cham_nen(c, ("#BFECE1", "#FFD6DF", "#FFE7A0")[i], 130, 24)
        if i < 2:
            rang(c, 330, 1470, 1.0, t, 0, "cuoi", nx=1); g = kf(t, (a, -4), (a + .4, -45, em)) if i == 0 else -45; dx = 0 if i == 0 else 22 * math.sin(t * 13); c.save(); c.translate(600 + dx * .7, 1130 + dx * .7); c.rotate(g + 90 if False else g); c.translate(0, 0); cay(c, 0, 0, .72, 0); c.restore()
            if i == 0 and t > a + .3: q = nay((t - a - .3) / .3); sv(c, p_("M0 0 H250", s=MUC, v=8, them='stroke-dasharray="20 14"') + p_("M170 0 A170 170 0 0 0 120 -120", s=DO, v=16), 590, 1150, q, bong=False); chu(c, "45°", 850, 1090, 96, DO, q)
            if i == 1: sv(c, p_("M-110 0 H110 M-76 -34 L-112 0 L-76 34 M76 -34 L112 0 L76 34", s=DO, v=20), 640, 1330, nay((t - b) / .3), 45 if False else 0)
        else:
            u = t - d; k = nay(u / .3); sv(c, r_(-34, -400, 68, 70, "#C9D0D8", 12) + c_(0, 0, 330, "#FFFFFF", 12) + c_(0, 0, 282, "#E9FBF7", 6) + "".join(p_(f"M0 -262 V-230", s=MUC, v=10, them=f'transform="rotate({30*j})"') for j in range(12)) + p_("M0 0 V-190", s=DO, v=20, them=f'transform="rotate({360*_01(u/1.0):.0f})"') + c_(0, 0, 24, DO, 0), 480, 1040, k); chu(c, "2 PHÚT", 480, 1170, 92, MUC, k)
    buoc(c, t, [(a, "NGHIÊNG 45°"), (b, "ĐƯA NHẸ, NGẮN"), (d, "ĐỦ 2 PHÚT")], "#1E9A85", y=480, co=96); dan(c, dong_nho("Theo hướng dẫn của Hội Nha khoa Mỹ (ADA)", 24), 480, 1450)
def S6(c, t):
    b = luc(0, "Ba") - .12; m = May(c, kf(t, (0, 1.08), (.3, 1), (b, 1.02), (b + .2, 1.0), (9, 1.04, em)), 480, 960)
    with m.lop(1):
        if t < b:
            nen_doc(c, "#D9F1FA", "#A9DDF0"); [c.drawRect(skia.Rect.MakeXYWH(x, y, 5, 200), skia.Paint(Color4f=_c4("#FFFFFF", .6))) for x in range(0, 1080, 180) for y in range(400, 1300, 200)]; ban_go(c, 1370, "#F4F7FB", "#C9D8E4"); y = kf(t, (.1, -500), (.4, 0, rot_v)); c.save(); c.translate(530, 1290 + y); c.rotate(-84); cay(c, -560, 0, .92, 0) if False else None; c.restore(); c.save(); c.translate(500, 690 + y); c.rotate(82); cay(c, 0, 0, .86, 0); c.restore()
            sv(c, p_("M-170 -330 H170 L140 0 Q0 26 -140 0 Z", "#BFE8F5", 9, them='fill-opacity=".72"') + p_("M-120 -280 L-100 -60", s="#FFFFFF", v=16), 480, 1390); [sv(c, p_("M0 0 C-14 20 -18 32 0 36 C18 32 14 20 0 0 Z", "#5FB8E0", 5), 440 + 40 * i, 780 + 420 * ((t * .9 + i * .33) % 1), 1, bong=False) for i in range(3)]
        else:
            full(c, "#FFE3E8"); cham_nen(c, "#FFCFD8", 130, 24); u = t - b; n = min(4, 1 + int(u / .28)); sv(c, r_(-250, -300, 500, 560, "#FFFFFF", 40) + p_("M-250 -190 V-260 Q-250 -300 -210 -300 H210 Q250 -300 250 -260 V-190 Z", HD) + "".join(r_(x, -340, 34, 80, "#C9D0D8", 14) for x in (-140, 106)), 300, 1000, .95 * nay(u / .3)); chu(c, str(n) if n < 3 else "3-4", 300, 980, 240 if n < 3 else 190, MUC, 1 + .15 * tat(u % .28, 0, .2)); chu(c, "THÁNG", 300, 1150, 84, MUC)
            q = em((u - 1.0) / .35); c.save(); c.translate(760 + 500 * q, 700); c.rotate(96 + 30 * q); cay(c, 0, 0, .7, 0, "#7C8398", "#B8BFCE", True); c.restore(); c.save(); c.translate(760 - 0 * q, 700 - 900 * (1 - q)); c.rotate(96); cay(c, 0, 0, .7, 0); c.restore()
    dan_nhan(c, t, .15, 480, 480, "DỰNG ĐỨNG CHO RÁO", mau="#2F8FC4", co=88, den=b); dan_nhan(c, t, b, 480, 480, "3-4 THÁNG THAY 1 LẦN", mau=DO, co=84)
def S7(c, t):
    b = luc(0, "hông") - .15; d = luc(0, "Đi") - .12; tu = .8 - .35 * abs(math.sin(t * 4)) * (b < t < d); m = May(c, kf(t, (0, 1.08), (.3, 1), (d, 1.02), (d + .22, 1.1), (9, 1.14, em)), 480, 980, 0, lac(t, d, .25, 10))
    with m.lop(1):
        if t < d: mieng_nen(c, t); rang(c, 480, 1470, 1.0, t, tu, "buon" if t < b else "gian", che=True); tich_x(c, 780, 760, 1.7 * nay((t - b - .1) / .3), False) if t > b + .1 else None; [sv(c, p_("M0 0 C-14 20 -18 32 0 36 C18 32 14 20 0 0 Z", "#8FD3F2", 5), 480 + s * 270, 800 + 60 * ((t * 2 + (s > 0) * .5) % 1), 1.1, bong=False) for s in (-1, 1)]
        else:
            nen_doc(c, "#E3FBF5", "#8FDCCB"); sv(c, r_(-300, -120, 600, 240, "#FFFFFF", 30) + r_(-262, -76, 150, 150, XANH, 24) + p_("M-187 -50 V46 M-235 -2 H-139", s="#FFFFFF", v=24), 480, 740, nay((t - d) / .3)); chu(c, "NHA SĨ", 565, 742, 104, MUC, nay((t - d) / .3)); rang(c, 270, 1500, .62, t, .55, "vui", nx=1); nv(c, "G", 680, 1640, 780, t, "chi_trai", mat="cuoi", nx=-1); sv(c, c_(0, 0, 46, "#E9F3FF", 8) + c_(0, 0, 17, "#8FD3E8", 5) + p_("M-140 -8 Q0 -40 140 -8", s=MUC, v=12), 672, 920, 1, 0, bong=False)
    dan_nhan(c, t, .1, 480, 480, "NƯỚU LỠ TỤT RỒI?", mau="#5A6478", co=94, den=b); dan_nhan(c, t, b, 480, 480, "HÔNG KÉO LÊN ĐƯỢC", mau=DO, co=90, den=d); dan_nhan(c, t, d, 480, 480, "ĐI NHA SĨ NHA!", mau=XANH, co=106)
def S8(c, t):
    k = luc(1, 0) - .05; e = SC_LEN[SC]; n = luc(0, "ba") - .1; h = luc(1, "hồng") - .1
    if t >= e - .1: M0(c, 0.0); return
    if t < k:
        m = May(c, kf(t, (0, 1.08), (.3, 1), (9, 1.03, em)), 480, 960)
        with m.lop(1): nen_doc(c, "#E3FBF5", "#7FDCCB"); tia_xoay(c, t, "#FFFFFF", 480, 930, 16, 12, .65); hang(c, "48v", 330, 930, 330, -4 + 1.4 * math.sin(t * 2.2)); [dan(c, nhan(s, "", mm, "#FFFFFF", 66, -3), 710, 720 + 160 * i, nay((t - n - .15 * i) / .28)) for i, (s, mm) in enumerate((("ĐEN", "#2B2F45"), ("BẠC", "#8A93A8"), ("HỒNG", "#E08A9A"))) if t > n + .15 * i]
        dan_nhan(c, t, .1, 480, 480, "Ở GIỎ HÀNG", mau=DO, co=104); gio_goc(c, t); return
    u = t - k; m = May(c, kf(t, (k, 1.08), (k + .3, 1), (h, 1.0), (h + .2, 1.1), (e, 1.16, em)), 480, 980, 0, lac(t, h + .3, .4, 12)); 
    with m.lop(1):
        full(c, "#FFE3E8"); soc_nen(c, "#FFD3DB", 100, 0, 200); nv(c, "T", 270, 1660, 850, t, "gay_co", mat="nghi" if t < h + .3 else "soc", nx=1); nv(c, "G", 720, 1660, 760, t, "tay_hong", mat="nghi" if t < h else "gian", nx=-1.2); c.save(); c.translate(470, 830 + 8 * math.sin(t * 6)); c.rotate(96); cay(c, 0, 0, .52, 0); c.restore()
        if t > h + .3: no_sao(c, t, h + .3, 710, 760, "CỦA TUI!!!", DO, 160)
    dan_nhan(c, t, k + .1, 480, 480, "CÂY HỒNG CỦA AI?", mau="#E08A9A", co=100, den=9e9)
het([M0, S1, S2, S3, S4, S5, S6, S7, S8])
