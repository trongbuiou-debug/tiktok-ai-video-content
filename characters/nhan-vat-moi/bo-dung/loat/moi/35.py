TEM = ("ĐÈN LED RỦ RÈM", "shop", "#B8690A")
NGHI = {(0, "cuoi"): .25, (1, 1): .02, (1, "cuoi"): 1.0, (5, "cuoi"): .5}
CHUYEN = {1: '("pha", lambda A, B, p: loe(A, B, p, (255, 226, 150)), .06, .3)', 2: '("pha", lambda A, B, p: xep_man(A, B, p), .15, .4)', 3: 'None', 5: '("pha", lambda A, B, p: chum_sao(A, B, p), .2, .4)', 4: '("doc", 1)'}
DOI = [("ong_nhom(c, .02, 400 * ra((t - z0 - .28) / .27) + 5)", "M0(c, 0.0)"), ('n = luc(0, "Bạn") - .1', 'n = luc(0, "Ai") - .1'), ('"BẠN TREO Ở ĐÂU?"', '"AI BỊ MẤT SAO?"')]
NHAC = {0: "vui", 1: "vui", 5: "vui"}
TIENG = [(0, 0, 0, "bat_nay", .9), (0, 0, "tui", "vai2", .7), (0, 0, "kéo", "vai", .8), (0, 0, "bầu", "vut_hoat_hinh", .9), (0, 0, "sao", "lap_lanh", .9), (0, 0, "sân", "bung_tay2", .8), (0, 0, "nhà", "chum_choe", .8),
 (1, 0, 0, "giat_minh", .8), (1, 0, "sao", "ben", .6), (1, 1, "Mua", "tien", .8), (1, 1, "Đèn", "no_tram", 1.0), (1, 1, "LED", "chum_choe", .8), (1, 1, "nè", "vo_tay", .9), (1, 1, ("cuoi", .4), "lap_lanh", .8),
 (5, 0, 0, "lap_lanh", .7), (5, 0, "đốm", "ding", .7), (5, 0, "li", "len_not", .7), (5, 0, "rủ", "vut_cao", .7), (5, 0, "màn", "chuong_gio", .8), (5, 0, "sao", "dam_dong_o", .7)]
CODE = r'''
@lru_cache(None)
def _anh_shop(): return Lop(_sk(Image.open(f"{VD}/anh/shop.png").convert("RGB").resize((1600, 1600), Image.LANCZOS)), 1000, 1000)
def M0(c, t):                       # hai bàn tay níu bầu trời sao giật xuống, sau lưng là sân nhà sáng rực
    k0 = L0(0, "kéo") - .1; s = L0(0, "xuống") + .1; q = em((t - k0) / (s - k0)); m = May(c, kf(t, (0, 1.12), (k0, 1.16, em), (s, 1.0, em), (9, 1.05, em)), 540, 960, 0, rung_(t, (0, .4, 10), (s, .35, 16))); san_nha(c, m, t, 1)
    with m.lop(1):
        quang(c, 480, 900, 1000, "#FFB52E", .4); rem(c, t, 40, 920, 680, 640, 15, 1, 1, rong=1.15)
        if t > s - .2: nv(c, "G", 480, 1640, 820, t, "len_troi", mat="cuoi", dt="nhun")
        Y0 = 1180 + 26 * math.sin(t * 22) * (t < k0); Y = Y0 + 3600 * q; T_ = Y - 2700
        c.save(); lop_giay(c, f"M-300 {T_} H1400 V{Y} " + " ".join(f"Q{1300-200*i} {Y+110} {1200-200*i} {Y}" for i in range(8)) + " Z", "#1B2A6B"); p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-400, T_, 1500, Y + 20)); c.clipPath(p); rd = random.Random(5)
        for i in range(60): sao(c, 40 + (i * 233) % 1010, Y - 90 - 44 * i - 30 * math.sin(i * 3.1), (.34, .6, .95)[i % 3], 14 * math.sin(t * 3 + i), sang=.8)
        c.restore(); lop_giay(c, f"M-300 {Y-16} " + " ".join(f"Q{-200+200*i} {Y+94} {-100+200*i} {Y-16}" for i in range(8)) + f" V{Y+26} " + " ".join(f"Q{1200-200*i} {Y+136} {1100-200*i} {Y+26}" for i in range(8)) + " Z", "#FFD66B")
        if Y < 2300: [(c.save(), c.translate(x, Y + 40), c.scale(z, 1), tay_minh(c, 0, 0, 2.3, 8, "nam", "G"), c.restore()) for x, z in ((230, 1), (730, -1))]
    dan_nhan(c, t, -.3, 480, 560, "KÉO TRỜI XUỐNG SÂN!", mau=DO, co=86, den=s); dan_nhan(c, t, s + .05, 480, 540, "SÁNG RỰC!", mau=VANG, chu=MUC, co=130); toi_goc(c, .4)
def M1(c, t):                       # Đời hết hồn, rồi ảnh thật choán hết khung
    b = luc(1, 0) - .05; d = luc(1, "Đèn") - .12
    if t < d:
        m = May(c, kf(t, (0, 1.25), (.2, 1.0), (b, 1.03, em), (b + .16, 1.18)), 540, kf(t, (b, 960), (b + .16, 1040))); san_nha(c, m, t, 1)
        with m.lop(1): quang(c, 480, 900, 1000, "#FFB52E", .4); rem(c, t, 40, 920, 680, 560, 15, 1, 1, rong=1.15); nv(c, "T", 250, 1640, 860, t, "la_lang" if t < b else "xoe", mat="soc", nx=1); nv(c, "G", 710, 1640, 820, t, "tay_hong" if t < b else "len_troi", mat="cuoi", nx=-1); sv(c, "".join(p_("M0 -34 L10 -10 L34 0 L10 10 L0 34 L-10 10 L-34 0 L-10 -10 Z", "#FFD66B", 6, them=f'transform="translate({x} {y})"') for x, y in ((610, 1330), (700, 1290), (790, 1340))), 0, 0)
        dan_nhan(c, t, .02, 480, 540, "ĂN CẮP SAO?!", mau=DO, co=112, den=b); dan_nhan(c, t, b, 480, 540, "MUA CHỚ!", mau=XANH, co=130); toi_goc(c, .4); return
    u = t - d; z = kf(t, (d, 1.7), (d + .35, 1.12, ra), (9, 1.22, em)); m = May(c, z, 480 + 60 / z, 1000, 0, lac(t, d + .1, .35, 16))
    with m.lop(.6): full(c, "#0D1533"); dan(c, _anh_shop(), 480, 985, 1.16 + .03 * u); [quang(c, x, y, 170, "#FFC34D", .4 * (.5 + .5 * math.sin(t * 5 + x))) for x, y in ((250, 700), (420, 620), (640, 690), (760, 820), (330, 860), (560, 900))]
    with m.lop(1): dan(c, _khung_nha(), 540, 960)
    with m.lop(1.3): lop_giay(c, "M-300 2300 V1640 Q100 1500 480 1600 T1400 1540 V2300 Z", "#0D1533")
    giay_mau(c, t, d + .1); loe_trang(c, .9 * (1 - u / .3)); dan_nhan(c, t, d + .15, 480, 1400, "ĐÈN LED RỦ RÈM", "Ảnh thật của shop", mau=VANG, chu=MUC, co=104); toi_goc(c, .3)
def M5(c, t):                       # nhìn ảnh thật qua cửa sổ giấy, máy lia dọc màn đèn
    r = luc(0, "rủ") - .1; h = luc(0, "màn") - .1; m = May(c, kf(t, (0, 1.12), (.35, 1.0), (9, 1.05, em)))
    with m.lop(.6): full(c, "#0D1533"); dan(c, _anh_shop(), 480 + kf(t, (0, 230), (r, -60, em), (9, -120, em)), kf(t, (0, 1180), (r, 1080, em), (h, 960, em)), kf(t, (0, 1.9), (r, 1.7, em), (h, 1.12, em))); [quang(c, 130 + (i * 173) % 720, 620 + (i * 97) % 480, 90, "#FFD98A", .5 * max(0, math.sin(t * 5 + i * 1.7))) for i in range(14)]
    with m.lop(1): lop_giay(c, "M-400 -400 H1500 V2500 H-400 Z M70 600 V1420 H890 V600 Q480 520 70 600 Z", "#16224F") if False else sv(c, p_("M-400 -400 H1500 V2500 H-400 Z M70 610 V1430 H890 V610 Q480 520 70 610 Z", "#20306B", 0, them='fill-rule="evenodd"') + p_("M70 610 V1430 H890 V610 Q480 520 70 610 Z", s="#FFD66B", v=14)); [sao(c, x, y, k, 12 * math.sin(t * 2 + x)) for x, y, k in ((90, 1530, .5), (300, 1580, .35), (640, 1560, .45), (880, 1520, .55), (960, 760, .4))]; nv(c, "G", 250, 1900, 620, t, "len_troi", mat="cuoi", ny=-1.4); nv(c, "T", 700, 1900, 640, t, "len_troi", mat="cuoi", ny=-1.4)
    dan_nhan(c, t, luc(0, "đốm") - .1, 480, 510, "ĐỐM NHỎ LI TI", mau="#3A56A8", co=100, den=h); dan_nhan(c, t, h, 480, 510, "THÀNH MÀN SAO!", mau=VANG, chu=MUC, co=94); toi_goc(c, .4)
'''
