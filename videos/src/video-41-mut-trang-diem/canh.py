"""Mút trang điểm kháng khuẩn: cục mút chưa được tắm từ năm ngoái."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .3, (4, 1): .15, (4, "cuoi"): .2, (5, 1): .2, (5, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("chui", 540, 900), 3: ("quet", -1), 4: ("quet", 1), 5: ("quet", -1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read()); exec(open("/home/user/loat/bo/phu.py", encoding="utf-8").read())
def ruoi(c, t, x, y, k=1.0, pha=0.0):
    a = t * 6 + pha; sv(c, c_(0, 0, 14, "#23262E", 3) + c_(-14, -14, 14, "#FFFFFFAA".replace("AA", ""), 2, 10) , x + 90 * math.cos(a), y + 50 * math.sin(a * 1.3), k, 0, bong=False)
def giot(c, t, x, y0, n=5, rong=140, mau="#8FD3F0", toc=1.1):
    for i in range(n):
        u = (t * toc + i / n) % 1; sv(c, p_("M0 -22 Q16 6 0 22 Q-16 6 0 -22 Z", mau, 5), x - rong / 2 + rong * ((i * 37 % 10) / 10), y0 + 300 * u, 1.0, bong=False)

def S0(c, t):      # cục mút chưa tắm từ năm ngoái
    a = luc(0, "mút"); b = luc(0, "tắm"); d = luc(0, "năm"); s1 = luc(1, "Có") - .05; e = luc(1, "phấn"); m = May(c, kf(t, (0, 1.08), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.1), (9, 1.12, em)), 480, 960)
    with m.lop(.45): hoa_nen(c, t, "luc", "#FFD3E3", "#F288B0", "#FFFFFF", a=65)
    with m.lop(1):
        q = nay((t - .05) / .3, 1.3); mut_xop(c, 480, 860, 1.9 * q, 4 * math.sin(t * 3), "ghe", .9 if t < s1 else .85)
        for i in range(3): ruoi(c, t, 480, 860, 1.0 * q, i * 2.1)
        for i in range(4): sv(c, p_(f"M{-30 + 20 * i} 0 Q{-50 + 20 * i} -40 {-30 + 20 * i} -80", s="#7BA05B", v=7), 300 + 110 * i, 640 + 14 * math.sin(t * 4 + i), 1.0 * (1 if t > b else 0), bong=False)
        if t > d: sv(c, r_(-100, -110, 200, 220, "#FFFFFF", 20) + r_(-100, -110, 200, 54, DO, 20) + p_("M-60 -70 H60", s="#FFFFFF", v=5), 770, 620, nay((t - d) / .3, 1.5), 8); dan(c, chu_to("NĂM NGOÁI", MUC, 30, 0), 770, 700, nay((t - d) / .3, 1.5), 8)
        if t > e: sv(c, c_(0, 0, 70, "#FFFFFF", 6, 40), 240, 1250, nay((t - e) / .3, 1.5)); dan(c, chu_to("PHẤN TRẮNG TINH", KEM_, 36), 240, 1340, nay((t - e) / .3, 1.4)); dan(c, dau_tich(False), 340, 1190, nay((t - e - .3) / .3, 2.4))
        nv(c, "T", 790, 1990, 420, t, "xoe", mat="vui", nx=-1, bong=False) if t > s1 else None
    dan_nhan(c, t, .1, 480, 520, "MÚT CHƯA ĐƯỢC TẮM", mau=DO, co=76, den=s1); dan_nhan(c, t, s1, 480, 520, "ĐỜI: PHẤN VẪN TRẮNG!", mau="#5C6BC0", co=70); toi_goc(c, .4)

def S1(c, t):      # ổ vi khuẩn
    a = luc(0, "phấn"); b = luc(0, "dầu"); d = luc(0, "vi"); e = luc(0, "nổi"); f = luc(0, "sau") - .1; g = luc(0, "phơi")
    m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45):
        if t < f: hoa_nen(c, t, "o", "#FFE3C4", "#FFB878", "#FFFFFF", a=65)
        else: hoa_nen(c, t, "song", "#CFEFFF", "#6FB8F0", "#FFFFFF", a=70)
    with m.lop(1):
        if t < e:
            mut_xop(c, 480, 900, 2.0, 0, "ghe", min(.9, .2 + .25 * (t > a) + .25 * (t > b) + .2 * (t > d)))
            if t > a: [sv(c, c_(0, 0, 14, "#FFFFFF", 3), 300 + 90 * i, 760 + 30 * (i % 2) + 10 * math.sin(t * 3 + i), nay((t - a - .05 * i) / .3, 1.5), bong=False) for i in range(5)]; dan(c, chu_to("PHẤN", KEM_, 52), 220, 640, nay((t - a) / .3, 1.5), -6)
            if t > b: [giot(c, t, 480, 700, 4, 280, "#F2C94C")]; dan(c, chu_to("DẦU", "#F2C94C", 52), 760, 640, nay((t - b) / .3, 1.5), 6)
            if t > d: [vi_khuan(c, t, 380 + 110 * i, 860 + 70 * (i % 2), .9 * nay((t - d - .06 * i) / .3, 1.6)) for i in range(4)]; dan(c, chu_to("Ổ VI KHUẨN", DO, 60), 480, 1330, nay((t - d) / .3, 1.6), -4)
        elif t < f:
            mat_sang(c, 480, 920, 1.2, 0); [sv(c, c_(0, 0, 16, "#F0525A", 3), 480 + dx, 920 + dy, nay((t - e - .08 * i) / .3, 1.6), bong=False) for i, (dx, dy) in enumerate(((-90, 20), (60, 50), (-30, 90), (100, -20), (-110, -30)))]
            dan(c, chu_to("NỔI MỤN, NGỨA", DO, 56), 480, 1250, nay((t - e) / .3, 1.6), 3)
        else:
            sv(c, r_(-300, -120, 600, 240, "#6FB8F0", 60), 480, 1220, 1.0); mut_xop(c, 480, 1080 - (0 if t < g else 120 * em(min(1, (t - g) / .5))), 1.4, 6 * math.sin(t * 4), "vui", max(0, .5 - .5 * (t - f)) if t < g else 0); giot(c, t, 480, 900, 4, 400) if t < g else None
            for i in range(6): c.drawCircle(300 + 70 * i + 10 * math.sin(t * 3 + i), 1200 - ((t * .7 + i * .2) % 1) * 150, 14 + 4 * (i % 3), skia.Paint(AntiAlias=True, Color=_skc("#FFFFFF", 200))) if t < g else None
            if t > g: sv(c, c_(0, 0, 70, "#FFD84A", 8) + "".join(p_(f"M{90 * math.cos(i * .785):.0f} {90 * math.sin(i * .785):.0f} L{130 * math.cos(i * .785):.0f} {130 * math.sin(i * .785):.0f}", s="#FFD84A", v=10) for i in range(8)), 720, 640, nay((t - g) / .3, 1.6), t * 20); dan(c, chu_to("PHƠI KHÔ", XANH, 60), 480, 1420, nay((t - g) / .3, 1.6))
            else: dan(c, chu_to("GIẶT SAU MỖI LẦN DÙNG", XANH, 44), 480, 1420, nay((t - f) / .3, 1.5))
    dan_nhan(c, t, .08, 480, 540, "KHÔNG GIẶT = Ổ VI KHUẨN", mau=DO, co=64, den=e); dan_nhan(c, t, e, 480, 540, "DẶM LÊN MẶT: MỤN, NGỨA", mau=DO, co=62, den=f); dan_nhan(c, t, f, 480, 540, "GIẶT, RỒI PHƠI KHÔ", mau=XANH, co=76); toi_goc(c, .4)

def S2(c, t):      # lộ hàng: hộp phấn mở nắp
    k = luc(0, "kháng") - .25; d = luc(0, "một"); m = May(c, kf(t, (0, 1.0), (k, 1.0), (k + .4, 1.04, em), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "tia", "#FFE1EC", "#FF8FB1", "#FFFFFF", a=80)
    with m.lop(1):
        u = em(min(1, max(0, (t - k) / .45))); y_, q = rot_nay(t, k + .1, -700, .35)
        if t > k + .1: tam_hinh(c, "shop", 480, 1020 + min(0, y_), 660, 0, 1.0, sx=1 - q * .3, sy=1 + q)
        sv(c, c_(0, 0, 230, "#F27A9A", 10, 120) + c_(0, 10, 190, "#FFD3E3", 6, 90), 480, 1450, 1.0)
        sv(c, c_(0, 0, 230, "#F27A9A", 10, 120) + c_(0, 20, 180, "#FFB3C7", 6, 80), 480, 1360 - 0, 1.0, 0, bong=False) if t < k else None
        sv(c, c_(0, 0, 230, "#F8A5C0", 10, 120 * (1 - u * 1.0) + 10), 480, 1330 - 190 * u, 1.0, bong=False) if False else None
    dan_nhan(c, t, .1, 480, 520, "MUỐN ĐỔI MÚT MỚI", mau="#5C6BC0", co=68, den=k + .4); dan_nhan(c, t, k + .4, 480, 520, "MÚT KHÁNG KHUẨN", mau=DO, co=80, den=d); dan_nhan(c, t, d - .05, 480, 520, "BÁN MỘT CÁI", mau=XANH, co=100); toi_goc(c, .4)

def S3(c, t):      # ba bước dùng
    a = luc(0, "ẩm") - .05; b = luc(0, "bóp") - .05; d = luc(0, "vỗ") - .05; e = luc(0, "kéo") - .05; m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "cham", "#CFEFFF", "#6FB8F0", "#FFFFFF", a=70) if t < d else hoa_nen(c, t, "soc", "#FFF0C8", "#FFD27A", "#FFFFFF", a=65)
    with m.lop(1):
        if t < d:
            sq = 1.0 if t < b else 1 - .3 * abs(math.sin((t - b) * 5)); mut_xop(c, 480, 960, 1.8, 0, "vui", 0, "#FFB3C7") if False else None
            sv(c, p_("M-130 -20 Q-130 -120 -20 -125 Q110 -130 135 -30 Q150 90 60 120 Q-60 140 -120 70 Q-135 30 -130 -20 Z", "#FFB3C7", 9) + "".join(c_(px, py, r, "#FF8FAF", 0) for px, py, r in ((-60, -40, 9), (50, -70, 11), (-20, 70, 8), (70, 20, 10))), 480, 960, 1.8 * (1 if t < b else 1.0), 0)
            if t < b: giot(c, t, 480, 520, 5, 260)
            else: giot(c, t, 480, 1100, 4, 380); sv(c, p_("M-150 0 H-70 M150 0 H70 M-110 -30 L-70 0 L-110 30 M110 -30 L70 0 L110 30", s=XANH, v=12), 480, 960, 1.0 + .1 * math.sin((t - b) * 8), bong=False)
        else:
            mat_sang(c, 480, 960, 1.3, 0); mut_xop(c, 640 + 0, 900 + 0, .6, 0, "vui", 0)
            if t < e: dx = 30 * abs(math.sin((t - d) * 7)); mut_xop(c, 600 - dx, 960, .55, 0, "vui", 0)
            else: sv(c, p_("M300 1000 H700", s="#F288B0", v=18), 0, 0, 1.0, bong=False); dan(c, dau_tich(False), 780, 800, nay((t - e) / .3, 2.4)); dan(c, chu_to("ĐỪNG KÉO", DO, 52), 480, 1330, nay((t - e) / .3, 1.6))
            if t < e: dan(c, chu_to("VỖ NHẸ", XANH, 56), 480, 1330, nay((t - d) / .3, 1.6))
    dan_nhan(c, t, .08, 480, 540, "LÀM ẨM MÚT", "BƯỚC 1", mau=XANH, co=96, den=b); dan_nhan(c, t, b, 480, 540, "BÓP BỚT NƯỚC", "BƯỚC 2", mau=XANH, co=88, den=d); dan_nhan(c, t, d, 480, 540, "VỖ NHẸ LÊN MẶT", "BƯỚC 3", mau=XANH, co=78); toi_goc(c, .4)

def S4(c, t):      # kháng khuẩn không có nghĩa khỏi giặt
    a = luc(0, "Kháng"); b = luc(1, "Không"); d = luc(1, "shop"); e = luc(1, "giặt"); f = luc(1, "mùi"); g = luc(1, "thay"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.04, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "kim_cuong", "#E3D4FF", "#A184E8", "#FFFFFF", a=70)
    with m.lop(1):
        q = nay((t - .08) / .3, 1.2); sv(c, r_(-400, -150, 800, 300, "#FFFFFF", 34), 480, 740, q); sv(c, p_("M0 -90 L80 -60 V20 Q80 80 0 110 Q-80 80 -80 20 V-60 Z", "#8FD3F0", 8) + p_("M-34 10 L-8 36 L40 -24", s="#FFFFFF", v=12), 250, 740, q)
        dan(c, chu_to("KHÁNG KHUẨN", MUC, 44, 0), 600, 700, q)
        if t > d: dan(c, chu_to("(SHOP GHI)", MUC, 34, 0), 600, 780, nay((t - d) / .3, 1.5))
        if t > b - .1: q2 = nay((t - b + .1) / .3, 1.2); sv(c, r_(-400, -150, 800, 300, "#FFFFFF", 34), 480, 1100, q2); dan(c, chu_to("KHỎI GIẶT?", MUC, 60, 0), 600, 1100, q2); dan(c, dau_tich(False), 220, 1100, nay((t - b) / .3, 2.4))
        if t > e: dan(c, chu_to("VẪN PHẢI GIẶT", XANH, 56), 480, 1330, nay((t - e) / .3, 1.6), -3)
        if t > f: mut_xop(c, 250, 1470, .6, 0, "ghe", .8); [sv(c, p_(f"M{-30 + 30 * i} 0 Q{-50 + 30 * i} -40 {-30 + 30 * i} -80", s="#7BA05B", v=7), 250, 1360 + 10 * math.sin(t * 4 + i), 1.0, bong=False) for i in range(3)]; dan(c, chu_to("HƯ / CÓ MÙI: THAY", DO, 40), 640, 1470, nay((t - f) / .3, 1.5))
    dan_nhan(c, t, .08, 480, 540, "KHÁNG KHUẨN ≠ KHỎI GIẶT", mau=DO, co=62); toi_goc(c, .5)

def S5(c, t):
    canh_ket(c, t, lambda c, k: tam_hinh(c, "shop", 480, 1010, 420 + 30 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("MÚT SẠCH, MẶT SẠCH", "KHÔNG LÂU ĐỜI NỮA"), "MÚT Ở GIỎ HÀNG", nen_="hem", co1=60, co2=60)

CANH = [S0, S1, S2, S3, S4, S5]
TIENG = [(0, 0, 1.28, "phet", .6), (1, 0, 3.0, "tach", .6), (1, 0, 5.29, "nem", .6), (1, 0, 4.54, "vai", .6), (1, 0, 6.04, "ly", .6), (2, 0, 0.69, "rac", .6), (3, 0, 2.37, "de", .6), (4, 0, 1.02, "ngay", .6), (5, 1, 1.88, "bong_no", .6), (0, 0, .05, "ken_buon", .7), (0, 0, "mút", "bop", .8), (0, 0, "tắm", "gion", .8), (0, 0, "năm", "bich", .8), (0, 1, "Có", "bop2", .7), (0, 1, "phấn", "ding", .8), (0, 1, ("cuoi", -.1), "giat_minh", .6),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "phấn", "bop", .8), (1, 0, "dầu", "chit", .8), (1, 0, "vi", "bich_nang", .9), (1, 0, "nổi", "giat_minh", .8), (1, 0, "sau", "gion", .8), (1, 0, "phơi", "lap_lanh", .8), (1, 0, ("cuoi", -.1), "ding", .7),
         (2, 0, .05, "trong_don", .7), (2, 0, "kháng", "bich_nang", .9), (2, 0, "một", "ding", .9), (2, 0, ("cuoi", -.1), "chum_choe", .6),
         (3, 0, .05, "vut_ngan", .7), (3, 0, "ẩm", "gion", .8), (3, 0, "bóp", "bop", .9), (3, 0, "vỗ", "bop2", .9), (3, 0, "kéo", "xe_giay", .8), (3, 0, ("cuoi", -.1), "ding", .7),
         (4, 0, .05, "vut_ngan", .7), (4, 1, "Không", "bich", .8), (4, 1, "shop", "ken_buon", .7), (4, 1, "giặt", "gion", .8), (4, 1, "mùi", "hit_ha", .7), (4, 1, "thay", "ding", .8), (4, 1, ("cuoi", -.1), "bop2", .6),
         (5, 0, .03, "vo_tay", .7), (5, 0, "thơm", "bung_tay2", .8), (5, 1, (0, -.12), "vut_cao", .8), (5, 1, "đứa", "bop", .7), (5, 1, "lâu", "dam_dong_o", .7), (5, 1, "giỏ", "tien", 1.0), (5, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "bua", 1: "cang", 2: "bua", 3: "vui", 4: "cang", 5: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
