TEM = ("ĐÈN SELFIE KẸP", "38", "#D8323F")
NGHI = {(0, 1): .05, (0, "cuoi"): .25, (1, "cuoi"): .8, (3, "cuoi"): .3, (5, "cuoi"): .35}
CHUYEN = {1: '("pha", lambda A, B, p: loe(A, B, p, (0, 0, 0)), .06, .25)', 2: '("pha", lambda A, B, p: khung_truyen(A, B, p), .1, .35)', 3: '("pha", lambda A, B, p: loe(A, B, p), .08, .35)', 5: '("pha", lambda A, B, p: loe(A, B, p, (255, 214, 60)), .08, .3)', 6: '("pha", lambda A, B, p: xe_doi(A, B, p), .05, .4)', 7: '("pha", lambda A, B, p: khung_truyen(A, B, p), .1, .3)', 4: '("chui", 480, 900)'}
DOI = [('o = luc(0, "Mấy") - .1; n = luc(0, "no") - .15', "o = n = 99.0"), ('"ĐEM ĐÈN RA TRƯỚC"', '"ÔNG THIẾU CÁI NÀY!"'), ('"ĐÈN SELFIE KẸP", mau=DO, co=112)', '"ĐÈN SELFIE KẸP", "Kẹp thẳng lên điện thoại", mau=DO, co=112)'), ('dan(c, dong_nho("Ảnh thật của shop", 28), 480, 1475, em((t - n) / .2)) if t > n else None; toi_goc(c, .25)\ndef nen5', 'dan(c, dong_nho("Ảnh thật của shop", 28), 480, 1490, em((t - n) / .2)) if t > n else None; toi_goc(c, .25)\ndef nen5'),
 ('hang(c, "38", 480, 1010, 520, 0)))', 'hang(c, "38", 480, 1060, 600, 0)))'), ('hang(c, "38", 480, 1010, 520, 0, k=1 + .05 * nay((t - n) / .3))', 'hang(c, "38", 480, 1060, 600, 0, k=1 + .05 * nay((t - n) / .3))')]
NHAC = {0: "bua", 5: "vui"}
TIENG = [(0, 0, 0, "chup", 1.0), (0, 0, "mặt", "vut2", .7), (0, 0, "hai", "chum_choe", .8), (0, 0, "phận", "no_tram", .7), (0, 1, "Á", "giat_minh", 1.0), (0, 1, "bên", "vut_hoat_hinh", .8), (0, 1, "gấu", "trong_don", .9), (0, 1, "trúc", "bat_nay", .7),
 (1, 0, "thiếu", "bop", .7), (5, 0, 0, "bong_bong", .8), (5, 0, "no", "len_not", .8), (5, 0, "tô", "phet", .7), (5, 0, "màu", "lap_lanh", .8), (5, 0, "liền", "cuoi_be", .7)]
CODE = r'''
def M0(c, t):                       # một khuôn mặt chẻ đôi: nửa gấu trúc đen trắng, nửa sáng đủ màu dưới cái đèn thật
    a = L0(1, 0) - .05; g = L0(1, "gấu") - .12; X = kf(t, (0, 480), (.35, 400, em), (.75, 600, em), (a - .1, 480, em), (a + .35, 1300, em), (9, 1300)); m = May(c, kf(t, (0, 1.0), (.3, 1.06, em), (a, 1.02, em), (g, 1.04), (g + .15, 1.18), (9, 1.22, em)), 510, 980, 0, rung_(t, (0, .35, 12), (g, .35, 14))); w = 14 * math.sin(t * 7)
    with m.lop(1):
        full(c, "#2BB3A3")
        for i in range(18): an = i * 20 + t * 10; q = skia.Path(); q.addPoly([skia.Point(560, 700)] + [skia.Point(560 + 2300 * math.cos(math.radians(an + d)), 700 + 2300 * math.sin(math.radians(an + d))) for d in (0, 10)], True); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4("#FFD43B")))
        chan_dung(c, 490, 1050 + w * .3, 1.12, t, 0, 0); hang(c, "38", 850, 860, 300, 12 + .4 * w); quang(c, 830, 640, 420, "#FFF9E0", .85)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-900, -900, X, 3000))
        def f(q_):
            full(c, "#4A4A54"); cham(c, hop(-600, -600, 1700, 2600), "#0E0E12", 14, 5.5); tia(c, t, 490, 1050, 640, "#0E0E12", 50); k = nay((t - g) / .3) if t > g else 0
            if k > 0: [sv(c, c_(0, 0, 150, "#1A1A1E", 12) + c_(0, 6, 70, "#5A5A64", 0), 490 + s * 370, 760 - 60 * k, k) for s in (-1, 1)]
            chan_dung(c, 490, 1050 + w * .3, 1.12, t, 1, .5)
        den_trang(c, f); c.restore()
        if X < 1150: c.drawRect(skia.Rect.MakeLTRB(X - 9, -900, X + 9, 3000), skia.Paint(Color4f=_c4("#FFFFFF"))); sv(c, c_(0, 0, 52, "#FFFFFF", 9) + p_("M-12 -20 L-32 0 L-12 20 M12 -20 L32 0 L12 20", s=MUC, v=10), X, 1400)
    if t < a: dan_nhan(c, t, -.3, 480, 480, "1 CÁI MẶT, 2 SỐ PHẬN", mau=DO, co=84, den=a - .02); dan_nhan(c, t, -.3, 210, 640, "KHÔNG ĐÈN", mau="#16161A", co=52, den=a - .02); dan_nhan(c, t, -.3, 680, 640, "CÓ ĐÈN", mau=XANH, co=52, den=a - .02)
    dan_nhan(c, t, a + .1, 480, 480, "SAO LÀ GẤU TRÚC?!", mau="#F7F5EF", chu="#16161A", co=92); toi_goc(c, .25)
def M5(c, t):                       # ô cảm biến ăn no hạt sáng, tô đúng màu
    n = luc(0, "no") - .1; h = luc(0, "đúng") - .1; m = May(c, kf(t, (0, 1.12), (.3, 1.0), (h, 1.02, em), (h + .15, 1.1)), 480 + 0 * t, 1000)
    with m.lop(1):
        full(c, "#5B2A86"); cham(c, hop(-600, -600, 1700, 700), "#8A4FC0", 18, 6); sv(c, r_(20, 710, 920, 640, "#FFD43B", 40, 10))
        for i, (x, y) in enumerate(VI_TRI): k = _01((t - .03 * i) / max(.2, n)); o_doi(c, x, y, .98, t, i, k, MAU_O[i], "doi" if k < .9 else "vui")
        for i in range(26): z = (t * 1.5 + i / 26) % 1; hat_sang(c, VI_TRI[(i * 5) % 12][0] + 30 * math.sin(i), 520 + (VI_TRI[(i * 5) % 12][1] - 560) * z, 18)
    dan_nhan(c, t, .05, 480, 500, "CÓ ĐÈN: ĂN NO", mau=DO, co=100, den=h); dan_nhan(c, t, h, 480, 500, "TÔ ĐÚNG MÀU!", mau=XANH, co=112); dan(c, dong_nho("Hình minh họa trong máy ảnh điện thoại", 28), 480, 1420); toi_goc(c, .25)
'''
