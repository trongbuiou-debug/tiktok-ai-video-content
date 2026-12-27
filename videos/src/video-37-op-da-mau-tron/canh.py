"""Ốp da cho iPhone: người mua mua nhầm mẫu máy."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .3, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .2, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("quet", -1), 3: ("chui", 540, 900), 4: ("quet", 1), 5: ("quet", -1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read()); exec(open("/home/user/loat/bo/phu.py", encoding="utf-8").read())
MAU_OP = ["#E8573D", "#2FA37A", "#3D6FE8", "#F2B33D", "#9B59B6", "#2B2B33"]

def S0(c, t):      # chụp ra màu đen vì ốp không có lỗ camera
    a = luc(0, "lỗ"); b = luc(0, "đen"); s1 = luc(1, "Ông") - .05; d = luc(1, "mười") ; m = May(c, kf(t, (0, 1.08), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.1), (9, 1.12, em)), 480, 960)
    with m.lop(.45): hoa_nen(c, t, "tia", "#E8D4FF", "#B084F0", "#FFFFFF", a=70)
    with m.lop(1):
        q = nay((t - .05) / .3, 1.3); may_lung(c, 300, 900, 1.15 * q, -6, op="#E8573D", lo=False)
        if t > a: vong_song(c, t, a, 280, 780, 70, DO)
        sv(c, r_(-170, -120, 340, 240, "#111111", 24) + p_("M-60 -30 L-20 -30 M-60 0 H0", s="#555555", v=5), 740, 760, nay((t - b + .1) / .3, 1.3) if t > b - .1 else 0, 4)
        if t > b: dan(c, chu_to("ẢNH ĐEN THUI", KEM_, 48), 740, 960, nay((t - b) / .3, 1.5), 4)
        if t > s1: may_lung(c, 220, 1290, .55, 0, lo=True, op="#3D6FE8"); dan(c, chu_to("ỐP MÁY 12", KEM_, 36), 220, 1480, nay((t - s1) / .3, 1.4)); sv(c, p_("M0 0 H120 M90 -26 L120 0 L90 26", s=MUC, v=12), 480, 1290, 1.0, bong=False); may_lung(c, 740, 1290, .55, 0, lo=False); dan(c, chu_to("MÁY 16", KEM_, 36), 740, 1480, nay((t - s1) / .3, 1.4)); dan(c, dau_tich(False), 480, 1180, nay((t - d) / .3, 2.4) if t > d else 0)
        nv(c, "T", 190, 1990, 460, t, "xoe", mat="soc", nx=.9, ny=-1, bong=False); nv(c, "G", 790, 1990, 460, t, "len_phai", mat="gian", nx=-1.2, bong=False)
    dan_nhan(c, t, .1, 480, 520, "ỐP KHÔNG CÓ LỖ CAMERA", mau=DO, co=62, den=s1); dan_nhan(c, t, s1, 480, 520, "MUA NHẦM MẪU MÁY", mau="#5C6BC0", co=72); toi_goc(c, .4)

def S1(c, t):      # tìm tên kiểu máy
    a = luc(0, "Cài"); b = luc(0, "chung"); d = luc(0, "Giới"); e = luc(0, "Tên"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "luc", "#FFF3B0", "#F5D24A", "#FFFFFF", a=60)
    with m.lop(1):
        sv(c, r_(-250, -420, 500, 840, "#23262E", 50) + r_(-226, -396, 452, 792, "#F2F2F7", 34), 480, 930, nay((t - .05) / .3, 1.2))
        rows = ((a, "Cài đặt", 0), (b, "Cài đặt chung", 1), (d, "Giới thiệu", 2), (e, "Tên kiểu máy: …", 3))
        for t0, ten, i in rows:
            if t > t0 - .1:
                y = 700 + 150 * i; q = nay((t - t0 + .1) / .3, 1.3); hl = (i == 3)
                sv(c, r_(-200, -55, 400, 110, "#FFE08A" if hl else "#FFFFFF", 20), 480, y, q); dan(c, chu_to(ten, MUC, 38, 0), 460, y, q)
                if i < 3: mui_ten(c, 480 + 130, y + 60, 480 + 130, y + 100, XANH, 12) if t < rows[i + 1][0] else None
        if t > e: vong_song(c, t, e, 480, 1150, 190, DO, 13, .55, 70); dan(c, dau_tich(), 740, 1100, nay((t - e) / .3, 2.4))
    dan_nhan(c, t, .08, 480, 520, "BIẾT MẪU MÁY CỦA MÌNH", mau="#2E8F5A", co=62, den=9); toi_goc(c, .4)

def S2(c, t):      # lộ hàng bằng tấm bạt
    k = luc(0, "ốp") + .2; h = luc(0, "nhiều"); m = May(c, kf(t, (0, 1.0), (k, 1.0), (k + .4, 1.04, em), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "kim_cuong", "#FFD0DC", "#F27A9A", "#FFFFFF", a=70)
    with m.lop(1):
        for i, col in enumerate(MAU_OP):
            ang = t * .6 + i * 1.047; sv(c, r_(-50, -80, 100, 160, col, 24), 480 + 360 * math.cos(ang), 1000 + 110 * math.sin(ang), .6 * (1 if t > k else 0) , 8 * math.sin(ang))
        tam_hinh(c, "shop", 480, 1000, 600 * nay((t - k - .1) / .35, 1.3)) if t > k else None
        u = em(min(1, max(0, (t - k) / .5))); sv(c, r_(-420, -420, 840, 840, "#F27A9A", 30) + dan_txt("?"), 480 - 1000 * u, 1000, 1.0)
    dan_nhan(c, t, .12, 480, 520, "BIẾT MẪU RỒI THÌ CÓ", mau="#5C6BC0", co=62, den=k + .3); dan_nhan(c, t, k + .3, 480, 520, "ỐP DA MÀU TRƠN", mau=DO, co=96, den=h); dan_nhan(c, t, h, 480, 520, "NHIỀU ĐỜI MÁY ĐỂ CHỌN", mau=XANH, co=62); toi_goc(c, .4)

def S3(c, t):      # bốn điểm
    a = luc(0, "Màu"); b = luc(0, "mặt"); d = luc(0, "thời"); e = luc(0, "bản"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "cham", "#CFEFFF", "#6FB8F0", "#FFFFFF", a=70)
    with m.lop(1):
        cards = ((a, 280, 760, "MÀU TRƠN"), (b, 680, 760, "MẶT DA"), (d, 280, 1130, "THỜI TRANG"), (e, 680, 1130, "BẢN MỀM ÔM SÁT"))
        for i, (t0, x, y, ten) in enumerate(cards):
            if t > t0 - .1:
                q = nay((t - t0 + .1) / .3, 1.3); sv(c, r_(-190, -170, 380, 340, "#FFFFFF", 34), x, y, q)
                dan(c, chu_to(ten, MUC, 40 if i < 3 else 34, 0), x, y + 110, q)
                if i == 0: sv(c, "".join(c_(-60 + 40 * j, 0, 22, MAU_OP[j], 5) for j in range(4)), x, y - 30, q)
                elif i == 1: sv(c, r_(-70, -60, 140, 120, "#B5651D", 18) + "".join(p_(f"M{-50 + 25 * j} -40 q10 20 0 40", s="#8A4A12", v=4) for j in range(4)), x, y - 30, q)
                elif i == 2: sv(c, p_("M-70 -40 Q0 -90 70 -40 L0 -10 Z M0 -10 V50 M-60 50 H60", s=MUC, v=10) + p_("M0 -80 L16 -50 L-16 -50 Z", "#FFD84A", 5), x, y - 30, q)
                else: may_lung(c, x, y - 30, .26, 0, op="#3D6FE8", lo=True); sv(c, p_("M-70 -10 Q-85 -40 -70 -70 M70 -10 Q85 -40 70 -70", s=XANH, v=8), x, y - 30, q, bong=False)
    dan_nhan(c, t, .1, 480, 540, "BỐN ĐIỂM DỄ NHỚ", mau="#2E8FD8", co=84, den=9); toi_goc(c, .4)

def S4(c, t):      # ba bước
    a = luc(0, "Chọn") - .05; b = luc(0, "tháo") - .05; d = luc(0, "ấn") - .05; m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "soc", "#D6F5D0", "#82D07A", "#FFFFFF", a=70)
    with m.lop(1):
        may_lung(c, 480, 1000, 1.45, 0)
        if t < b: sv(c, p_("M-60 0 L-20 40 L60 -40", s=XANH, v=16), 480, 1330, nay((t - a) / .3, 1.6) if t > a else 0)
        if t > b and t < d: u = em(min(1, (t - b) / .6)); may_lung(c, 480 + 520 * u, 1000, 1.45, 8 * u, op="#8E96A3", lo=True)
        if t > d: u = em(min(1, (t - d) / .8)); may_lung(c, 480 - 560 * (1 - u), 1000 - 260 * (1 - u), 1.45, -8 * (1 - u), op="#3D6FE8", lo=True); sv(c, p_("M-150 -170 Q-60 -110 -40 -30", s=XANH, v=14) if u < 1 else "", 380, 900, 1.0, bong=False); dan(c, dau_tich(), 780, 760, nay((t - d - .8) / .3, 2.4)) if t > d + .8 else None
    dan_nhan(c, t, .08, 480, 540, "CHỌN ĐÚNG MẪU MÁY", "BƯỚC 1", mau=XANH, co=76, den=b); dan_nhan(c, t, b, 480, 540, "THÁO ỐP CŨ", "BƯỚC 2", mau=XANH, co=92, den=d); dan_nhan(c, t, d, 480, 540, "ẤN TỪ GÓC NÀY QUA GÓC KIA", "BƯỚC 3", mau=XANH, co=54); toi_goc(c, .4)

def S5(c, t):      # đỡ trầy chứ vẫn bể
    a = luc(0, "bể"); b = luc(1, "đỡ"); d = luc(1, "ném"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.04, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "song", "#BFE6FF", "#6FB1E8", "#FFFFFF", a=70)
    with m.lop(1):
        sv(c, r_(-150, -330, 300, 660, "#B8B2A6", 10) + "".join(r_(-110 + 90 * (j % 3), -290 + 200 * (j // 3), 60, 80, "#FFE9A0" if j != 4 else "#3A4F7A", 6) for j in range(6)), 250, 1050, nay((t - .1) / .3, 1.2))
        if t > b - .1: sv(c, r_(-70, -110, 140, 220, "#E8573D", 24) + p_("M-30 -40 L10 -20 M-10 30 L40 50", s="#FFFFFF", v=7), 700, 760, nay((t - b + .1) / .3, 1.3) * .8); dan(c, chu_to("ĐỠ TRẦY", XANH, 52), 700, 920, nay((t - b) / .3, 1.5)); dan(c, dau_tich(), 820, 640, nay((t - b - .2) / .3, 2.4))
        if t > d:
            u = min(1, (t - d) / .9); yy = 760 + 420 * u * u; hit = u >= 1
            sv(c, r_(-70, -110, 140, 220, "#3D6FE8", 24) + (vet_cracks() if hit else ""), 420 + 160 * u, yy + 140 * u * 0, .8, 20 * u)
            if hit: dan(c, chu_to("BỂ!", DO, 80), 700, 1230, nay((t - d - .9) / .3, 1.8), -8); dan(c, dau_tich(False), 820, 1100, nay((t - d - 1.1) / .3, 2.4))
    dan_nhan(c, t, .08, 480, 520, "ỐP LÀ ÁO GIÁP?", mau="#5C6BC0", co=84, den=b); dan_nhan(c, t, b - .05, 480, 520, "ĐỠ TRẦY, KHÔNG PHẢI ÁO GIÁP", mau=DO, co=54); toi_goc(c, .5)
def vet_cracks(): return p_("M-10 -100 L10 -40 L-20 0 L20 40 L0 100", s="#FFFFFF", v=7) + p_("M10 -40 L50 -50 M-20 0 L-60 20", s="#FFFFFF", v=5)
def dan_txt(s): return ""

def S6(c, t):
    canh_ket(c, t, lambda c, k: tam_hinh(c, "shop", 480, 1010, 420 + 30 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("ĐÚNG MẪU, VỪA KHÍT", "KHÔNG MUA THEO CẢM TÍNH"), "ỐP DA Ở GIỎ HÀNG", nen_="hem", co1=60, co2=50)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, 0.76, "phet", .6), (0, 0, 2.31, "gion", .6), (0, 1, 1.77, "nem", .6), (1, 0, 0.87, "vai", .6), (2, 0, 1.51, "ly", .6), (2, 0, 2.85, "rac", .6), (4, 0, 3.07, "de", .6), (6, 0, 0.98, "ngay", .6), (0, 0, .05, "ken_buon", .7), (0, 0, "lỗ", "bop2", .8), (0, 0, "đen", "bich", .9), (0, 1, "Ông", "bich_nang", .9), (0, 1, "mười", "bop", .8), (0, 1, ("cuoi", -.1), "giat_minh", .6),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "Cài", "bop", .8), (1, 0, "chung", "bop2", .8), (1, 0, "Giới", "chit", .8), (1, 0, "Tên", "ding", .9), (1, 0, ("cuoi", -.1), "lap_lanh", .8),
         (2, 0, .05, "vut", .7), (2, 0, "ốp", "bich_nang", .9), (2, 0, "nhiều", "ding", .8), (2, 0, ("cuoi", -.1), "chum_choe", .6),
         (3, 0, .05, "trong_don", .7), (3, 0, "Màu", "bop", .8), (3, 0, "mặt", "tach", .8), (3, 0, "thời", "lap_lanh", .8), (3, 0, "bản", "bop2", .8), (3, 0, ("cuoi", -.1), "ding", .7),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "Chọn", "bop", .8), (4, 0, "tháo", "xe_giay", .8), (4, 0, "ấn", "chit", .9), (4, 0, ("cuoi", -.1), "ding", .8),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "bể", "giat_minh", .6), (5, 1, "đỡ", "bop2", .8), (5, 1, "ném", "vut", .8), (5, 1, "bể", "bich_nang", 1.0), (5, 1, ("cuoi", -.1), "no_may", .6),
         (6, 0, .03, "vo_tay", .7), (6, 0, "vừa", "bung_tay2", .8), (6, 1, (0, -.12), "vut_cao", .8), (6, 1, "đứa", "bop", .7), (6, 1, "cảm", "dam_dong_o", .7), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "cang", 1: "vui", 2: "bua", 3: "vui", 4: "vui", 5: "cang", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
