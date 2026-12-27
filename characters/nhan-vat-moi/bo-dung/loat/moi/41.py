TEM = ("MÚT MASTIGE", "41", "#D8505F")
NGHI = {(0, "cuoi"): .25, (1, "cuoi"): 1.0, (4, "cuoi"): .4}
CHUYEN = {1: '("pha", lambda A, B, p: loe(A, B, p), .06, .3)', 2: '("chui", 290, 1000)', 3: '("pha", giot, .1, .45)', 4: '("pha", rem_keo, .3, .4)', 5: '("quet", -1)', 6: '("chui", 480, 1000)'}
DOI = [('n = luc(0, "Mút") - .15; m = May(c, kf(t, (0, 1.08), (.3, 1.0), (n, 1.04, em), (n + .2, 1.1), (9, 1.0, em))', 'n = 99.0; m = May(c, kf(t, (0, 1.08), (.3, 1.0), (9, 1.05, em))'), ('"MUỐN NÓ BỚT UỐNG KEM"', '"TRƯỚC KHI XÀI"')]
NHAC = {0: "cang", 1: "vui"}; NEN = {}
TIENG = [(0, 0, 0, "coi", 1.0), (0, 0, "quả", "chup", .9), (0, 0, "tang", "trong_don", .9), (0, 0, "Cục", "giat_minh", .8), (0, 0, "uống", "bong_bong", 1.0), (0, 0, "hết", "bong_bong", .8), (0, 0, "kem", "phet", .7), (0, 0, "tui", "bich_nang", .8),
 (1, 0, 0, "vut2", .7), (1, 0, "nghỉ", "bich", .8), (1, 0, "việc", "tho_dai", .7), (1, 0, "Đổi", "no_tram", 1.0), (1, 0, "mút", "chum_choe", .8), (1, 0, "nè", "vo_tay", .9), (1, 0, ("cuoi", .4), "lap_lanh", .8)]
CODE = r'''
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
'''
