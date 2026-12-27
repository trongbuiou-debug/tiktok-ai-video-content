TEM = ("ỐP VÂN DA", "37a", "#6B3FA0")
NGHI = {(0, "cuoi"): .2, (1, "cuoi"): .7}
CHUYEN = {1: '("quet", -1)', 2: '("pha", lambda A, B, p: o_mau(A, B, p), .1, .35)', 3: '("tron", 540, 950, "#2B1B4D")', 4: '("pha", lambda A, B, p: chay_nuoc(A, B, p, "#FFFFFF", .8), .2, .3)', 5: '("chui", 480, 900)', 6: '("pha", lambda A, B, p: day_mang(A, B, p, 0), .05, .3)'}
DOI = [("    if q > .5: S0(c, 0.0); return", "    if q > .5: M0(c, 0.0); return")]
NHAC = {0: "bua", 1: "vui"}
TIENG = [(0, 0, 0, "coi", .9), (0, 0, "lên", "vut_hoat_hinh", .9), (0, 0, "coi", "bich", .8), (0, 0, "Ốp", "giat_minh", .8), (0, 0, "vàng", "ben", .9), (0, 0, "khè", "chit", .7), (0, 0, "hông", "cuoi_khuc_khich", .6),
 (1, 0, 0, "vut2", .8), (1, 0, "áo", "nem", .8), (1, 0, "lòng", "bich", .8), (1, 0, "Thay", "no_tram", 1.0), (1, 0, "ốp", "chum_choe", .8), (1, 0, "vân", "chup", .8), (1, 0, "nè", "vo_tay", .9)]
CODE = r'''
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
'''
