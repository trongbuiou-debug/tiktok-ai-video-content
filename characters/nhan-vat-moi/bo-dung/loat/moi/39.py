TEM = ("TÚI TOTE MIDORI", "39", "#2F6FD0")
NGHI = {(0, 1): .05, (0, "cuoi"): .25, (1, "cuoi"): .8, (3, "cuoi"): .45}
CHUYEN = {1: '("pha", lambda A, B, p: chay_nuoc(A, B, p, "#58C6F2", 1.2, False), .15, .45)', 2: '("pha", bong_len, .12, .35)', 3: '("pha", lambda A, B, p: lat_trang(A, B, p), .05, .3)', 4: '("pha", bong_len, .2, .4)', 5: '("pha", lambda A, B, p: xoay_vong(A, B, p), .15, .35)', 6: '("quet", 1)'}
DOI = [('"ĐỔI TÀU!"', '"ĐỔI TÚI LIỀN!"'), ('mau="#2F6FD0", co=130, den=n)', 'mau=DO, co=112, den=n)'), ('"VẢI TASLAN CHẦN BÔNG", "Túi Midori", mau="#2F6FD0", co=72', '"TÚI MIDORI", "Vải taslan chần bông", mau="#2F6FD0", co=136')]
NHAC = {0: "cang", 1: "vui"}
TIENG = [(0, 0, 0, "giat_minh", 1.0), (0, 0, "tui", "vut_hoat_hinh", .7), (0, 0, "Cái", "chit", .8), (0, 0, "nuốt", "bong_bong", 1.0), (0, 0, ("cuoi", -.1), "bung_tay", .7), (0, 1, 0, "xuoc_dia", .9), (0, 1, "thò", "bop", .7), (0, 1, "tìm", "ben", .7), (0, 1, "khóa", "rong_ga", .8),
 (1, 0, "liền", "trong_don", .7), (1, 0, "Midori", "chum_choe", .9), (1, 0, "nè", "vo_tay", .8)]
CODE = r'''
def M0(c, t):                       # cái túi cũ nuốt Đời, chỉ còn hai cẳng giãy; Nợ khoanh tay đứng coi
    n = L0(0, "nuốt") - .1; b = L0(1, 0) - .06; e = SC_LEN[0]; k_ = L0(1, "khóa") - .05; an = abs(math.sin(t * 13)) * (t < b); sau = 120 * em((t - n) / .4) + 60 * em((t - b) / 1.2)
    m = May(c, kf(t, (0, 1.12), (.2, 1.0), (n, 1.04, em), (n + .15, 1.16), (b - .01, 1.18), (b, 1.0), (9, 1.05, em)), kf(t, (0, 540), (b - .01, 540), (b, 540)), 960, 0, rung_(t, (0, .4, 14), (n + .1, .3, 14))); X = 480 if t < b else 600; K_ = 1.32 if t < b else 1.08
    with m.lop(1):
        full(c, "#FFD98A" if t < b else "#BFE6F2"); nen_mau(c, t, "#FFD98A" if t < b else "#BFE6F2", "#F7A35B" if t < b else "#8FD3E8", .8, X, 1100)
        c.save(); q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(-900, -900, 2000, 1250 - 240 * K_ * (1 - .06 * an))); c.clipPath(q); g = math.sin(t * 19); c.translate(X, 560 + sau + 30 * abs(g)); c.rotate(180 + 9 * g); nv(c, "T", 0, 0, 980 * K_ / 1.32, t, "la_lang", mat="soc", bong=False); c.restore()
        c.save(); c.translate(X, 1250); c.scale(1 + .05 * an, 1 - .06 * an); tui_cu(c, 0, 0, K_, t, rot=2 * math.sin(t * 9), mat=False)
        sv(c, "".join(c_(s * 100, -70, 50, "#FFFFFF", 10) + c_(s * 100 + (8 if t < b else -16), -62, 20, MUC, 0) + p_(f"M{s*100-58*s} {-146} L{s*100+48*s} {-124}", s=MUC, v=15) for s in (-1, 1)) + (p_(f"M-150 {60-20*an:.0f} Q0 {30-30*an:.0f} 150 {60-20*an:.0f} Q130 {200+20*an:.0f} 0 {210+20*an:.0f} Q-130 {200+20*an:.0f} -150 {60-20*an:.0f} Z", "#7A2436", 12) + "".join(p_(f"M{x} {52-22*an:.0f} l26 44 l26 -44 Z", "#FFFFFF", 8) for x in (-110, -54, 2, 58)) if t < b else p_("M-90 90 Q0 150 90 80", s=MUC, v=15)), 0, 0, K_ * .86); c.restore()
        if t > b: nv(c, "G", 200, 1620, 820, t, "om", mat="nghi", nx=1)
        if t < b: [sv(c, p_("M0 0 V-90", s=MUC, v=15), 480 + s * (330 + 30 * i), 760 + 110 * i, 1, s * (40 + 20 * i), bong=False) for s in (-1, 1) for i in (0, 1)]
    dan_nhan(c, t, -.3, 480, 480, "CỨU! TÚI NUỐT TUI!", mau=DO, co=94, den=b); dan_nhan(c, t, b + .05, 480, 480, "AI BIỂU TÌM CHÌA KHÓA", mau="#6B3FA0", co=74); no_sao(c, t, k_, 780, 830, "Ợ!", "#F2662B", 130); toi_goc(c, .25)
'''
