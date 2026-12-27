"""Cờ vua nam châm: bốn nước thua là rửa chén, lật bàn mà quân không rớt."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .1, (0, "cuoi"): .1, (2, 1): .2, (2, "cuoi"): .15, (4, 1): .3, (4, "cuoi"): .2, (7, 1): .35, (7, "cuoi"): .6, (8, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("chui", 480, 1180), 4: ("quet", 1), 5: ("quet", -1), 8: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
O = 100
@lru_cache(None)
def mat_ban():
    b = r_(6, 6, 908, 908, "#2B2F45", 26, 10) + r_(50, 50, 820, 820, "#FFF6E4", 6, 5) + "".join(r_(60 + O * i, 60 + O * j, O, O, "#7FB08A" if (i + j) % 2 else "#F4EBD3", 0, 0) for i in range(8) for j in range(8)); return lop_svg(b, 920, 920)
@lru_cache(None)
def quan(k_, trang):
    from PIL import ImageFont
    k = 3; a = Image.new("RGBA", (130 * k, 130 * k), (0, 0, 0, 0)); d = ImageDraw.Draw(a); f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 100 * k); s = dict(K="♚", Q="♛", R="♜", B="♝", N="♞", P="♟")[k_]
    d.text((65 * k, 65 * k), s, font=f, fill=_hex("#FFFFFF" if trang else "#3B4163"), stroke_width=5 * k, stroke_fill=_hex(MUC), anchor="mm"); return lam_lop(a, .9, .6, k=k)
def o_(v): f, r = "abcdefgh".index(v[0]), int(v[1]); return (f - 3.5) * O, (4.5 - r) * O
def ban_co(c, x, y, k, the, rot=0.0, them=None):                   # the: {ô: "wQ"}, quân đi thì truyền toạ độ (dx, dy)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); dan(c, mat_ban(), 0, 0)
    if them: them(c)
    for v, q in the.items():
        px, py = v if isinstance(v, tuple) else o_(v); dan(c, quan(q[1], q[0] == "w"), px, py, 1.0)
    c.restore()
def di(a, b, u): (x0, y0), (x1, y1) = o_(a), o_(b); return (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - 26 * math.sin(math.pi * u))
NENQ = {**{f + "2": "wP" for f in "abcdfgh"}, "a1": "wR", "b1": "wN", "c1": "wB", "e1": "wK", "g1": "wN", "h1": "wR", "e4": "wP", **{f + "7": "bP" for f in "abcdfgh"}, "e5": "bP", "a8": "bR", "c8": "bB", "d8": "bQ", "e8": "bK", "f8": "bB", "h8": "bR", "c6": "bN"}
def to_o(c, v, mau, mo=150): x, y = o_(v); c.drawRect(skia.Rect.MakeXYWH(x - O / 2, y - O / 2, O, O), skia.Paint(Color=skia.Color(*_hex(mau)[:3], int(mo))))
def tia_o(c, a, b, mau, u=1.0):
    (x0, y0), (x1, y1) = o_(a), o_(b); 
    if u > .05: mui_ten(c, x0, y0, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, mau, 17)
@lru_cache(None)
def dia_ban(): return lop_svg(c_(150, 40, 140, "#FFFFFF", 7, 32) + c_(150, 36, 92, "#E4EDF2", 4, 18) + p_("M60 44 q30 14 60 6", s="#C98B57", v=8), 300, 80)
def chong_chen(c, x, y, n, t, k=1.0): [dan(c, dia_ban(), x + 9 * math.sin(i * 2.1) + (2 + i * .9) * math.sin(t * 3), y - 34 * k * i, k) for i in range(n)]
@lru_cache(None)
def noi_(): return lop_svg(p_("M20 80 H-6 M320 80 H346", v=26) + p_("M24 60 H316 L306 226 Q302 256 270 256 H70 Q38 256 34 226 Z", "#8C93A8") + p_("M60 90 L66 216", s="#D3D8E4", v=13) + c_(170, 60, 150, "#6B7188", 7, 30) + p_("M96 150 q30 30 60 6 M190 190 q30 20 56 -4", s="#5A4636", v=11), 350, 270)

def S0(c, t):      # kèo rửa chén
    s1 = luc(1, 0) - .05; b = luc(0, "rửa"); m = May(c, kf(t, (0, 1.12), (b, 1.16, em), (s1, 1.18, em), (s1 + .2, 1.24), (9, 1.3, em)), kf(t, (0, 480), (s1, 480), (s1 + .2, 640)), kf(t, (0, 980), (s1, 980), (s1 + .2, 930))); nen(c, m, "caphe", 1500, 8)
    with m.lop(1):
        nv(c, "T", 790, 1840, 1230, t, "tay_hong", mat="nghi" if t < s1 else "cuoi", nx=-1.2, ny=.6 if t < s1 else 0, quay=-.4, dau=0 if t < s1 else -5, bong=False)
        nv(c, "G", 250, 1760, 1080, t, "chi_phai", mat="nghi" if t < s1 else "nghi", nx=1.2, quay=.4, bong=False); ban_go(c, 1480)
        hang(c, "co", 470, 1510, 560, 1.5 * math.sin(t * 2)); chong_chen(c, 850, 1590, 5, t, .7)
    dan_nhan(c, t, -.1, 470, 530, "THUA LÀ RỬA CHÉN!", "4 NƯỚC NỮA", mau=DO, co=80, den=s1); dan_nhan(c, t, luc(1, "mười"), 480, 540, "10 NĂM ĐÁNH CỜ", mau="#5C6BC0", co=92); toi_goc(c, .6)

def S1(c, t):      # hậu ra, tượng ra, cùng ngó f7
    h, b, f = luc(0, "Hậu"), luc(0, "tượng"), luc(0, "cùng"); m = May(c, kf(t, (0, 1.15), (.25, 1.0), (f, 1.02, em), (f + .18, 1.24), (9, 1.3, em)), kf(t, (0, 480), (f, 480), (f + .18, 520)), kf(t, (0, 1010), (f, 1010), (f + .18, 860)))
    with m.lop(.8): nen_mau(c, t, "#E3F5E8", "#7CC49A", 0, 480, 900)
    with m.lop(1):
        uh, ub = em((t - h - .1) / .4), em((t - b - .05) / .35); T_ = dict(NENQ); T_[di("d1", "h5", uh)] = "wQ"; T_[di("f1", "c4", ub)] = "wB"
        def them(c):
            to_o(c, "h5", VANG, 170 * uh); to_o(c, "c4", VANG, 170 * ub)
            if t > f: to_o(c, "f7", DO, 150 + 80 * math.sin(t * 14))
        ban_co(c, 480, 1030, .94, T_, 0, them)
        if t > f - .05: c.save(); c.translate(480, 1030); c.scale(.94, .94); u = ra((t - f + .05) / .3); tia_o(c, "h5", "f7", DO, u * .86); tia_o(c, "c4", "f7", DO, u * .9); c.restore(); X, Y = o_("f7"); vong_song(c, t, f + .2, 480 + X * .94, 1030 + Y * .94, 80, DO, 20, .7)
    dan_nhan(c, t, h + .1, 480, 500, "HẬU RA ĐÂY", mau="#5C6BC0", co=100, den=b); dan_nhan(c, t, b, 480, 500, "TƯỢNG RA ĐÂY", mau="#5C6BC0", co=100, den=f); dan_nhan(c, t, f, 480, 500, "CÙNG NGÓ MỘT Ô!", mau=DO, co=88); toi_goc(c, .3)

def S2(c, t):      # chiếu hết
    s1 = luc(1, 0) - .05; r = luc(0, "Rửa") - .06
    if t < r:
        a = .22; m = May(c, kf(t, (0, 1.2), (a, 1.3), (r, 1.4, em)), 560, 740, 0, lac(t, a, .4, 22))
        with m.lop(.8): nen_mau(c, t, "#FFE3E0", "#F2766B", 1, 480, 700)
        with m.lop(1): u = vo(t / a); T_ = {k: v for k, v in NENQ.items() if k != "f7" or t < a}; T_["c4"] = "wB"; T_["f6"] = "bN"; T_[di("h5", "f7", min(1, u))] = "wQ"; ban_co(c, 480, 1030, .94, T_, 0, lambda c: (to_o(c, "e8", DO, 200), to_o(c, "f7", VANG, 200)))
        no_sao(c, t, a, 300, 1010, "CỘP!", r=120, mau=VANG); dan_nhan(c, t, .1, 480, 530, "CHIẾU HẾT!", mau=DO, co=128)
    else:
        u = t - r; m = May(c, kf(t, (r, 1.15), (r + .2, 1.0), (s1, 1.03, em), (s1 + .18, 1.22), (9, 1.28, em)), kf(t, (r, 540), (s1, 540), (s1 + .18, 640)), kf(t, (r, 960), (s1, 960), (s1 + .18, 900))); nen(c, m, "caphe", 1500, 8)
        with m.lop(1):
            nv(c, "T", 740, 1900, 1280, t, "la_lang" if t > s1 else "tay_hong", ("tay_hong", s1), mat="soc", nx=-.8, ny=1, bong=False); nv(c, "G", 260, 1880, 1040, t, "len_troi", mat="cuoi", dt="nhun", bong=False); ban_go(c, 1540); q, z = rot_nay(u, .1, -900, .3); chong_chen(c, 700, 1560 + q, 9, t, .85); hang(c, "co", 260, 1590, 420)
        dan_nhan(c, t, r + .05, 420, 540, "RỬA CHÉN ĐI ÔNG!", mau=XANH, co=80, den=s1); dan_nhan(c, t, luc(1, "bốn"), 480, 540, "MỚI CÓ 4 NƯỚC?!", mau="#5C6BC0", co=88)
    toi_goc(c, .4)

def S3(c, t):      # cách đỡ: g6
    g = luc(0, "đẩy") + .15; k = luc(0, "chặn"); m = May(c, kf(t, (0, 1.12), (.25, 1.0), (g, 1.03, em), (g + .2, 1.26), (k + .6, 1.3, em), (k + .9, 1.05, em), (9, 1.08, em)), kf(t, (0, 480), (g, 480), (g + .2, 600), (k + .6, 600), (k + .9, 480)), kf(t, (0, 1010), (g, 1010), (g + .2, 860), (k + .6, 860), (k + .9, 1000)))
    with m.lop(.8): nen_mau(c, t, "#FFF3C9", "#FFD27A", 0, 480, 900)
    with m.lop(1):
        u = em((t - g) / .3); T_ = {q: v for q, v in NENQ.items() if q != "g7"}; T_["h5"] = "wQ"; T_["c4"] = "wB"; T_[di("g7", "g6", u)] = "bP"
        ban_co(c, 480, 1030, .94, T_, 0, lambda c: (to_o(c, "f7", DO, 150), to_o(c, "g6", XANH, 200 * u), to_o(c, "h5", VANG, 150)))
        c.save(); c.translate(480, 1030); c.scale(.94, .94); tia_o(c, "h5", "f7", DO, .86 if t < g + .15 else .4)
        if t > k: X, Y = o_("g6"); dan(c, dau_tich(), X + 34, Y - 34, .8 * nay((t - k) / .25, 2.8))
        c.restore(); tay_minh(c, 480 + o_("g6")[0] * .94 + 30, 1030 + (o_("g7")[1] * (1 - u) + o_("g6")[1] * u) * .94 + 60, 1.7, -20, "chi", "G") if t < k else None
    dan_nhan(c, t, .1, 480, 500, "MUỐN ĐỠ HẢ?", mau="#5C6BC0", co=100, den=luc(0, "đẩy")); dan_nhan(c, t, luc(0, "đẩy"), 480, 500, "TỐT CỘT G LÊN 1 Ô", mau=XANH, co=84, den=k); dan_nhan(c, t, k, 480, 500, "CHẶN HẬU LÀ THOÁT", mau=XANH, co=80); toi_goc(c, .3)

def S4(c, t):      # lật bàn ăn gian mà quân không rớt
    s1 = luc(1, 0) - .1; l = luc(0, "Rớt") - .15; n = luc(1, "nam") - .1; m = May(c, kf(t, (0, 1.05), (.2, 1.0), (s1, 1.03, em), (n, 1.05, em), (n + .16, 1.24), (9, 1.3, em)), kf(t, (0, 540), (n, 540), (n + .16, 480)), kf(t, (0, 960), (n, 960), (n + .16, 1080)), 0, lac(t, l + .3, .4, 20)); nen(c, m, "caphe", 1500, 8)
    with m.lop(1):
        nv(c, "T", 700, 1830, 1260, t, "len_phai" if t < s1 + .4 else "tay_hong", ("len_phai", s1 + .4), mat="cuoi" if t < s1 + .3 else "soc", nx=-1, ny=.6, dau=5 * math.sin(t * 7) * (t < s1), bong=False)
        if t > s1 - .02: h = nay((t - s1) / .28, 1.3); nv(c, "G", 220 - 460 * (1 - h), 1830, 1120, t, "chi_phai", mat="gian", nx=1.2, ny=.8, quay=.4, bong=False)
        ban_go(c, 1520); f = _01((t - l) / .35); y = 1500 - 480 * math.sin(math.pi * f) - 130 * f; rot = 180 * f if f < 1 else 180 + 16 * math.sin(t * 26) * (t > s1) * (t < n + .8); hang(c, "co", 460, y, 560, rot)
        if f >= 1: sv(c, p_("M-250 0 q-30 26 0 52 M250 0 q30 26 0 52", s="#FFFFFF", v=11), 460, y - 30)
        if t > n: [dan(c, sao4(), 460 + x, y + z, .9 + .3 * math.sin(t * 8 + x)) for x, z in ((-190, -60), (0, 70), (200, 20), (90, -110))]
    no_sao(c, t, l + .3, 200, 760, "LẬT!", r=125, mau=VANG, den=s1); dan_nhan(c, t, luc(0, "huề"), 480, 540, "HUỀ NHA!", mau="#F08A3C", co=112, den=s1); dan_nhan(c, t, n, 480, 540, "CỜ NAM CHÂM MÀ!", mau=DO, co=88); toi_goc(c, .6)

def S5(c, t):
    g = luc(0, "gập") - .1; b = luc(0, "bỏ") - .06
    if t < b: 
        def ve(c, y, q): u = em((t - g) / .35); hang(c, "co", 490, 950 + y, 660 * (1 - .28 * u), 2 * math.sin(t * 2), sx=1 - q * .3 - .42 * u, sy=1 + q)
        canh_buc(c, t, ve, 9e9, "#E3F5E8", "#7CC49A", buc("#2F8F6B", "#1C6249", 300)); dan_nhan(c, t, .35, 480, 540, "QUÂN BÁM DÍNH BÀN", mau="#5C6BC0", co=82, den=g); dan_nhan(c, t, g, 480, 540, "GẬP LẠI", mau=XANH, co=124)
    else:
        u = t - b; m = May(c, kf(u, (0, 1.15), (.2, 1.0), (9, 1.05, em)), 480, 1000)
        with m.lop(.45): nen_mau(c, t, "#E3F5E8", "#7CC49A", .7, 480, 900)
        with m.lop(1):
            q = em((u - .12) / .35); sv(c, r_(-1100, -260, 2200, 1500, "#5B82B8", 0) + p_("M-1100 -240 H1100", s=VANG, v=6, them='stroke-dasharray="26 16"'), 480, 1300, bong=False); hang(c, "co", 480, 860 + 330 * q, 470, -90 + 6 * math.sin(t * 3), sx=.62)
            sv(c, p_("M-230 -110 H230 L214 230 Q0 330 -214 230 Z", "#6F97CC") + p_("M-210 -80 H210 L196 212 Q0 304 -196 212 Z", s=VANG, v=6, them='stroke-dasharray="22 14"'), 480, 1310)
        dan_nhan(c, u, .06, 480, 540, "BỎ VÔ TÚI", mau=XANH, co=112)
    toi_goc(c, .4)

def S6(c, t):
    q_ = luc(0, "quân") - .05; e = luc(0, "để") - .05; m = May(c, kf(t, (0, 1.12), (.22, 1.0), (q_, 1.03, em), (q_ + .18, 1.42), (e, 1.46, em), (e + .2, 1.0), (9, 1.05, em)), kf(t, (0, 480), (q_, 480), (q_ + .18, 420), (e, 420), (e + .2, 540)), kf(t, (0, 980), (q_, 980), (q_ + .18, 960), (e, 960), (e + .2, 960)))
    if t < e:
        with m.lop(.45): nen_mau(c, t, "#FFF6E4", "#F3D9A8", 0, 480, 900)
        with m.lop(1): hang(c, "co", 480, 950, 760); w = 330 * nay((t - .3) / .3, 1.1); sv(c, p_(f"M{-w:.0f} 0 H{w:.0f} M{-w:.0f} -30 V30 M{w:.0f} -30 V30", s=DO, v=14), 480, 1290); dan(c, chu_to("13 CM", VANG, 120), 480, 1370, nay((t - .4) / .25, 2)) if t < q_ else None
        dan_nhan(c, t, .08, 480, 540, "BÀN 13 PHÂN", mau="#5C6BC0", co=108, den=q_); dan_nhan(c, t, q_, 480, 540, "QUÂN NHỎ XÍU", mau="#F08A3C", co=104)
    else:
        nen(c, m, "phong", 1500, 8)
        with m.lop(1):
            nv(c, "G", 360, 1990, 1250, t, "len_phai", mat="nghi", nx=.6, bong=False); sv(c, r_(-190, 0, 380, 36, "#C98B57", 8) + p_("M-150 36 V90 M150 36 V90", s="#A96F40", v=16), 720, 830); hang(c, "co", 720, 770, 280)
        dan_nhan(c, t, e + .05, 480, 540, "ĐỂ XA EM BÉ", mau=DO, co=110)
    toi_goc(c, .4)

def S7(c, t):      # ván nữa, thua thêm cái nồi
    s1 = luc(1, 0) - .1; n = luc(1, "Lấy"); m = May(c, kf(t, (0, 1.1), (.2, 1.0), (s1, 1.03, em), (s1 + .16, 1.3), (n - .05, 1.33, em), (n + .15, 1.0), (9, 1.05, em)), kf(t, (0, 540), (s1, 540), (s1 + .16, 380), (n - .05, 380), (n + .15, 540)), kf(t, (0, 960), (s1, 960), (s1 + .16, 1080), (n - .05, 1080), (n + .15, 960)), 0, lac(t, s1 + .05, .3, 14)); nen(c, m, "caphe", 1500, 8)
    with m.lop(1):
        J = nv(c, "T", 730, 1870, 1270, t, "len_troi" if t < s1 else "tay_hong", ("len_troi", s1), mat="cuoi" if t < s1 else "met", nx=-1, dt="nhun" if t < s1 else "dung", bong=False)
        nv(c, "G", 250, 1850, 1080, t, "tay_hong" if t < s1 else "chi_phai", ("tay_hong", s1), mat="nghi", nx=1.2, quay=.3, bong=False); ban_go(c, 1540); hang(c, "co", 330, 1580, 440); X, Y = J["dau"]
        if t < s1: dan(c, noi_(), 760, 1540, .8, neo=(.5, .9))
        elif t > n: q, z = rot_nay(t, n + .05, -900, .3); dan(c, noi_(), X, Y - 60 + q, 1.05, 180 + 4 * math.sin(t * 5), neo=(.5, .3)); chong_chen(c, 780, 1570, 7, t, .75)
        else: dan(c, noi_(), 760, 1540, .8, neo=(.5, .9))
    dan_nhan(c, t, luc(0, "Thua"), 480, 540, "THUA RỬA CÁI NỒI!", mau="#5C6BC0", co=82, den=s1); dan_nhan(c, t, s1 + .05, 480, 540, "CHIẾU HẾT.", mau=DO, co=120, den=n); dan_nhan(c, t, n + .3, 420, 540, "LẤY NỒI RA ĐI", mau=XANH, co=92); toi_goc(c, .6)

def S8(c, t):
    canh_ket(c, t, lambda c, k: hang(c, "co", 480, 1120, 540 + 30 * k, 2 * math.sin(t * 2)), luc(0, "Bộ"), luc(0, "giỏ"), ("THUA LÀ LẬT BÀN CỜ", "GỬI ĐỨA"), "CỜ VUA NAM CHÂM", nen_="benthanh", co1=74, co2=86)
CANH = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
TIENG = [(0, 0, 0, "bop", .8), (0, 0, .05, "bich", .8), (0, 0, "nước", "tach", .9), (0, 0, "chén", "ly", .9, .4), (0, 1, (0, -.05), "vut_ngan", .8), (0, 1, "nhóc", "cuoi_be", .5), (0, 1, "mười", "bong_no", .7), (0, 1, ("cuoi", -.02), "vai", .6),
         (1, 0, (0, -.1), "vut_hoat_hinh", .8), (1, 0, .12, "vut2", .6), (1, 0, ("Hậu", .5), "tach", 1.1, .3), (1, 0, "tượng", "vut2", .6), (1, 0, ("tượng", .4), "tach", 1.1, -.3), (1, 0, "cùng", "bop", .7), (1, 0, "một", "ding", .9), (1, 0, ("cuoi", -.05), "no_tram", .6),
         (2, 0, .02, "vut", .8), (2, 0, .22, "bich_nang", 1.1), (2, 0, .24, "bong_no", .8), (2, 0, "Rửa", "vut_ngan", .7), (2, 0, ("Rửa", .35), "ly", 1.1, .3), (2, 1, (0, -.05), "xuoc_dia", .8), (2, 1, "bốn", "bop", .8), (2, 1, ("cuoi", 0), "vit", .7),
         (3, 0, .03, "bop2", .7), (3, 0, "đỡ", "ding", .6), (3, 0, ("đẩy", .4), "tach", 1.1), (3, 0, "lên", "len_not", .6), (3, 0, "chặn", "bich", .9), (3, 0, ("chặn", .1), "dung_roi", .7), (3, 0, ("cuoi", -.02), "bop", .7),
         (4, 0, .02, "hit_ha", .7), (4, 0, ("Rớt", -.15), "vut_hoat_hinh", 1.0), (4, 0, ("Rớt", .18), "bich_nang", .9), (4, 0, "huề", "chum_choe", .6), (4, 1, (0, -.05), "chup", .8), (4, 1, ("rớt", .1), "chit", .7), (4, 1, "nam", "bat_nay", .9), (4, 1, ("nam", .1), "ding", .8), (4, 1, ("cuoi", .02), "vit", .6),
         (5, 0, (0, -.12), "vut", .9), (5, 0, .34, "bich", .8), (5, 0, .38, "lap_lanh", .9), (5, 0, "gập", "tach", 1.1), (5, 0, "lại", "bich", .8), (5, 0, "bỏ", "vut_ngan", .7), (5, 0, "vô", "vai", 1.0), (5, 0, ("cuoi", 0), "ding", .7),
         (6, 0, .05, "bat_nay", .8), (6, 0, "ba", "bop", .8), (6, 0, "quân", "vut", .8), (6, 0, "xíu", "chit", .7), (6, 0, "để", "chup", .7), (6, 0, "bé", "cuoi_be", .5), (6, 0, ("cuoi", -.02), "bop2", .7),
         (7, 0, .02, "chum_choe", .6), (7, 0, "Thua", "bop", .8), (7, 0, "nồi", "ben", .8), (7, 1, (0, -.08), "no_tram", .9), (7, 1, .02, "tach", 1.2), (7, 1, "Lấy", "vut", .8), (7, 1, ("Lấy", .35), "ben", 1.1), (7, 1, ("Lấy", .38), "bich", .8), (7, 1, ("cuoi", .1), "ken_buon", .9),
         (8, 0, (0, -.12), "vut", .9), (8, 0, .15, "bop", .8), (8, 0, "lật", "vut2", .7), (8, 0, "thua", "cuoi_khuc_khich", .6), (8, 0, ("Bộ", -.05), "chum_choe", .7), (8, 0, ("Bộ", .06), "bong_no", .8), (8, 0, ("giỏ", -.15), "bop", .8), (8, 0, "giỏ", "tien", 1.0), (8, 0, ("cuoi", .1), "cuoi_be", .7)]
NEN_TIENG = {0: ("nen_quan", .4), 4: ("nen_quan", .4), 7: ("nen_quan", .4), 8: ("nen_pho", .5)}
NHAC = {0: "bua", 1: "cang", 3: "vui", 4: "bua", 5: "vui", 7: "bua", 8: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
