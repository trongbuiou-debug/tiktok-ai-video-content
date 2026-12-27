TEM = ("SỮA RỬA MẶT CERAVE", "42", "#2E7A4B")
NGHI = {(0, "cuoi"): .2, (1, "cuoi"): .75, (4, "cuoi"): .35}
CHUYEN = {1: '("pha", khoi_may, .16, .35)', 2: '("pha", in_go, .12, .35)', 3: '("pha", lambda A, B, p: chay_nuoc(A, B, p, "#8FC3D6", 1), .1, .35)', 4: '("quet", 1)', 5: '("pha", lambda A, B, p: xe_doi(A, B, p), .05, .35)', 6: '("chui", 480, 900)'}
DOI = [('"ĐỔI ĐỘI KHÁC!"', '"ĐỔI LIỀN!"'), ('"TRỜI ƠI!"', '"CHÀ MẠNH TAY..."'), ('mau=CHAM, co=130, den=b)', 'mau=CHAM, co=104, den=b)'), ('"SỮA RỬA MẶT CERAVE", mau=LUC, co=78', '"SỮA RỬA MẶT CERAVE", mau=LUC, co=84')]
NHAC = {0: "bua"}
TIENG = [(0, 0, 0, "coi", 1.0), (0, 0, "tay", "giat_minh", .8), (0, 0, "nghe", "chit", .8), (0, 0, "kít", "chit", 1.0), (0, 0, ("kít", .3), "chit", .9), (0, 0, "da", "gion", 1.0), (0, 0, "kêu", "bich_nang", .9), (0, 0, "cứu", "rac", .9), (0, 0, "đó", "ben", .7), (1, 0, "liền", "trong_don", .7)]
CODE = r'''
def M0(c, t):                       # bàn tay chà má kít kít, má nứt lộ gạch, mấy cục gạch la cứu
    r = L0(0, "Rửa") - .1; k1 = L0(0, "kít") - .12; b = L0(0, "da") - .1; z = kf(t, (0, 1.5), (r, 1.42, em), (r + .2, 1.12), (b, 1.15, em), (b + .16, 1.42), (9, 1.5, em)); m = May(c, z, kf(t, (0, 470), (r, 470), (r + .2, 530), (b, 530), (b + .16, 480)), kf(t, (0, 1090), (r, 1080), (r + .2, 980), (b, 980), (b + .16, 1090)), 0, rung_(t, (0, .4, 14), (b + .05, .7, 16)))
    with m.lop(1):
        giay(c, SON if t < r else HOE); [sv(c, p_("M0 0 L2400 -130 V130 Z", "#E8836B" if t < r else "#F6DFA0", 0), 480, 1040, 1, 30 * i + 8 * t, bong=False) for i in range(12)]
        mat_can(c, 480, 1040, 1.06, "soc" if t < r or t > b else "nghi", .55 + .5 * ra((t - b) / .25), t, 1.0 if t > b or t < .4 else .3)
        if t < b + .1: g = 50 * math.sin(t * 19) * (t > r); [(c.save(), c.translate(x + g * z_, 1290), c.scale(z_, 1), tay_minh(c, 0, 0, 1.75, 12, "xoe", "G"), c.restore()) for x, z_ in ((190, 1), (790, -1))]
        if t > b: [sv(c, p_("M-22 -14 L18 -20 L24 12 L-10 20 Z", "#D0573A", 7), 150 + 110 * i, 1210 + 900 * max(0, t - b - .06 * i) ** 2, 1.3, t * 200 + i * 40) for i in range(7)]
        if t > b: [dan(c, chu_to("CỨU!", "#FFFFFF", 92, 14), x, y - 16 * abs(math.sin(t * 9 + i)), nay((t - b - .12 * i) / .2), a_) for i, (x, y, a_) in enumerate(((300, 1480, -12), (680, 1460, 10)))]
    if k1 < t < b: [dan(c, chu_to("KÍT!", SON, 160, 16), x, y, nay((t - t0) / .15) * (1 + .06 * math.sin(t * 30)), a_) for t0, x, y, a_ in ((k1, 240, 760, -10), (k1 + .25, 730, 780, 12)) if t > t0]
    dan_nhan(c, t, -.3, 480, 480, "DỪNG TAY!", mau=CHAM, co=150, den=r); dan_nhan(c, t, r, 480, 480, "NGHE KÍT KÍT HẢ?", mau=CHAM, co=100, den=b); dan_nhan(c, t, b, 480, 480, "DA ĐANG KÊU CỨU!", mau=SON, co=98); in_(c)
'''
