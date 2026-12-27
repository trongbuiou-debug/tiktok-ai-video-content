TEM = ("PIN DỰ PHÒNG GUTEK", "36a", "#8A3B1E")
NGHI = {(0, "cuoi"): .2, (1, "cuoi"): .2, (2, "cuoi"): .7, (4, "cuoi"): .4}
CHUYEN = {1: '("quet", 1)', 2: '("pha", lambda A, B, p: loe(A, B, p, (255, 214, 140)), .06, .28)', 3: '("pha", lambda A, B, p: xoay_vong(A, B, p), .15, .3)', 4: '("pha", lambda A, B, p: bui_mu(A, B, p), .2, .35)', 5: '("quet", -1)', 6: '("chui", 480, 900)'}
DOI = [("    if q > .02:\n        m = May(c, 1 + 2.3 * q", "    if q > .5: M0(c, 0.0); return\n    if q > .02:\n        m = May(c, 1 + 2.3 * q"),
 ('dan_nhan(c, t, n, 480, 500, "30.000 mAh"', 'dan_nhan(c, t, .1, 480, 500, "PIN GUTEK", mau=DO, co=136, den=n); dan_nhan(c, t, n, 480, 505, "30.000 mAh", "Pin dự phòng Gutek"'),
 ('ten_loai(c, t, .3, "TẬP TÍNH: BÁM Ổ", "Không dám rời đi", y=560, den=b)', 'ten_loai(c, t, .3, "HỒI CHƯA CÓ PIN", "Cả bầy bám cái ổ", y=560, den=b)')]
NHAC = {0: "cang", 4: "vui"}; NEN = {0: ("nen_de", .7)}
TIENG = [(0, 0, 0, "hit_ha", 1.0), (0, 0, "một", "no_tram", .9), (0, 0, "trăm", "chit", .7), (0, 0, "Kền", "vut_hoat_hinh", .9), (0, 0, "tới", "rong_ga", .8), (0, 0, "kìa", "giat_minh", .7),
 (4, 0, 0, "vut_ngan", .7), (4, 0, "cáp", "bop", .8), (4, 0, "sẵn", "bop2", .8), (4, 0, "mình", "tach", .8), (4, 0, "khỏi", "len_not", .7), (4, 0, "dây", "dung_roi", .8), (4, 0, "hết", "vo_tay", .7)]
CODE = r'''
def ken(c, x, y, k, t, lat=1, i=0, khan=True):                          # kền kền đeo yếm, chực sẵn
    g = math.sin(t * 5 + i * 1.7); c.save(); c.translate(x, y); c.scale(k * lat, k)
    b = p_("M-40 0 V-60 M40 0 V-60", s=MUC, v=26) + p_("M-40 0 V-60 M40 0 V-60", s="#E8A23C", v=13) + p_("M-72 4 H-10 M10 4 H72", s=MUC, v=20)
    b += p_(f"M-150 -330 Q-230 -200 -170 -60 Q-90 -20 0 -40 Q90 -20 170 -60 Q230 -200 150 -330 Q0 -400 -150 -330 Z", "#3B2B33", 12) + p_("M-150 -300 Q-190 -180 -140 -90 M150 -300 Q190 -180 140 -90 M-96 -300 Q-120 -190 -90 -90 M96 -300 Q120 -190 90 -90", s="#5B4550", v=10)
    b += "".join(c_(q, -352 + 10 * (abs(q) / 40), 40, "#F7EFE2", 9) for q in (-110, -60, 0, 60, 110))
    h = p_("M-34 -360 Q-60 -470 30 -520 M30 -360 Q20 -440 80 -500", s=MUC, v=16) + p_("M-34 -340 Q-70 -480 20 -540 Q90 -520 80 -470 Q30 -440 40 -340 Z", "#E89A92", 11)
    h += p_("M-30 -590 Q0 -690 96 -660 Q170 -640 160 -560 Q150 -490 60 -490 Q-40 -500 -30 -590 Z", "#F2ABA2", 12) + p_(f"M140 -626 Q250 -640 268 -540 Q262 -500 244 -492 Q236 -540 150 -546 Z", "#FFC93C", 11) + p_("M152 -574 Q206 -586 252 -556", s=MUC, v=8) + c_(82, -596, 32, "#FFFFFF", 8) + c_(94, -590, 12, MUC, 0) + p_("M40 -640 L118 -616", s=MUC, v=14) + p_("M-10 -668 q-20 -40 0 -60 M20 -684 q0 -40 26 -52", s=MUC, v=9)
    b += g_(h, f"rotate({4*g:.1f} 0 -360)")
    if khan: b += p_("M-70 -330 Q0 -290 76 -330 L96 -150 Q0 -110 -90 -150 Z", "#FFFFFF", 10) + p_("M-54 -270 H60 M-62 -220 H70 M-68 -170 H78", s=DO, v=9)
    sv(c, b); c.restore()
def M0(c, t):                       # con điện thoại hấp hối, kền kền đeo yếm đứng sát sau lưng, rồi cả đám đáp xuống
    p = L0(0, "một") - .3; k_ = L0(0, "Kền") - .12; m = May(c, kf(t, (0, 1.75), (k_ - .02, 1.6, em), (k_ + .25, 1.0), (9, 1.05, em)), kf(t, (0, 560), (k_, 560), (k_ + .25, 540)), kf(t, (0, 1090), (k_, 1080), (k_ + .25, 960)), 0, lac(t, k_ + .2, .4, 14)); dong_co(c, m, t)
    with m.lop(1):
        sv(c, p_("M60 1560 L240 1500 L330 1580 L560 1520 L700 1600 L960 1540 M330 1580 L290 1700 L420 1800 M700 1600 L740 1740 M560 1520 L600 1450", s="#A85A2A", v=9), bong=False)
        if t > k_ + .05:
            for i, (X, s, z) in enumerate(((120, .92, 1), (860, .98, -1))): y = 1540 - 900 * (1 - ra((t - k_ - .08 * i) / .3)); ken(c, X, y, s, t, z, i + 1)
        ken(c, 640, 1490, 1.02, t, -1, 0); bong_san(c, 430, 1530, 190, 26); thu_dt(c, 430, 1530, 1.35, t, 1, "met" if t < k_ else "so", nhin=1)
    if t < k_: dan(c, chu_to("1%", DO, 330, 22), 690, 1370, .9 + .05 * math.sin(t * 12), -6)
    dan_nhan(c, t, k_ + .1, 480, 500, "KỀN KỀN TỚI RỒI!", mau=DO, co=98); hat_phim(c, t); toi_goc(c, .7)
def M4(c, t):                       # con voi hồng xòe bốn sợi cáp có sẵn, bốn con điện thoại uống no
    a = luc(0, "cáp") - .1; h = luc(0, "khỏi") - .1; m = May(c, kf(t, (0, 1.12), (.3, 1.0), (9, 1.05, em))); dong_co(c, m, t); P = ((130, 1090, 1), (830, 1090, -1), (170, 1560, 1), (790, 1560, -1))
    with m.lop(1):
        bong_san(c, 480, 1470, 360, 44); pin_voi(c, 480, 1480, 940, "36b", 1.5 * math.sin(t * 4), 1, .4, t)
        for i, (X, Y, s) in enumerate(P):
            q = ra((t - a - .1 * i) / .35); X0 = 363 + 78 * i; no = _01((t - a - .5 - .1 * i) / 1.2); thu_dt(c, X, Y, .74, t, int(3 + 97 * no), "met" if no < .2 else "cuoi", .3 * (no > .2), MAU_DT[i], pha=i, luoi=False)
            if q > 0: tx, ty = X + s * 70, Y - 190; x1, y1 = X0 + (tx - X0) * q, 640 + (ty - 640) * q; d = f"M{X0} 640 Q{X0 - s*190*q:.0f} {560:.0f} {x1:.0f} {y1:.0f}"; sv(c, p_(d, s=MUC, v=36) + p_(d, s="#F0B8C2", v=24) + g_(r_(-26, -10, 52, 58, "#F0B8C2", 10) + r_(-15, 48, 30, 26, "#C9D0D8", 4, 5), f"translate({x1:.0f} {y1:.0f})"))
    dan_nhan(c, t, .08, 480, 500, "4 SỢI CÁP GẮN SẴN", mau=DO, co=84, den=h); dan_nhan(c, t, h, 480, 500, "KHỎI MƯỢN DÂY!", mau=XANH, co=104); hat_phim(c, t); toi_goc(c, .5)
'''
