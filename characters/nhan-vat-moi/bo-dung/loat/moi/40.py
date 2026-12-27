TEM = ("TAI NGHE CHỤP TAI", "40", "#B8690A")
NGHI = {(0, "cuoi"): .15, (1, "cuoi"): 1.1}
CHUYEN = {1: '("quet", -1)', 2: '("pha", song_am, .1, .35)', 3: '("chui", 480, 900)', 4: '("pha", song_am, .1, .4)', 5: '("pha", lambda A, B, p: chay_nuoc(A, B, p, "#F7A8B8", .9), .1, .4)'}
DOI = []
NHAC = {0: "cang", 1: "vui"}; NEN = {0: ("nen_pho", .9)}
TIENG = [(0, 0, 0, "coi", 1.0), (0, 0, "chừng", "giat_minh", .8), (0, 0, "đàn", "trong_don", 1.0), (0, 0, "trâu", "rong_ga", .8), (0, 0, "chạy", "no_may", .8), (0, 0, "lỗ", "bich_nang", .8), (0, 0, "bạn", "bich", .7), (0, 0, "kìa", "vut_hoat_hinh", .7),
 (1, 0, 0, "vut_cao", .8), (1, 0, "cổng", "bich_nang", 1.0), (1, 0, "lại", "bat_nay", .8), (1, 0, "Tai", "no_tram", 1.0), (1, 0, "nghe", "chum_choe", .8), (1, 0, "nè", "vo_tay", .9), (1, 0, ("cuoi", .4), "xoay" if False else "chuong_gio", .7)]
CODE = r'''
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
'''
