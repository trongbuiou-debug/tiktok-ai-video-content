"""Đèn LED rèm: phòng tối như hang, một ổ cắm gánh quá nhiều."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .3, (1, 1): .15, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .2, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("chui", 540, 900), 3: ("quet", -1), 4: ("quet", 1), 5: ("quet", -1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read()); exec(open("/home/user/loat/bo/phu.py", encoding="utf-8").read())

def S0(c, t):      # phòng tối như hang chuột
    a = luc(0, "hang"); b = luc(0, "chuột"); d = luc(0, "kho"); e = luc(1, "đèn"); m = May(c, kf(t, (0, 1.08), (.25, 1.0), (e, 1.02, em), (e + .2, 1.08), (9, 1.12, em)), 480, 960)
    with m.lop(.45): hoa_nen(c, t, "sao", "#2A2F66", "#12163B", "#7B84D8", a=60)
    with m.lop(1):
        bong_den(c, 480, 700, 1.0, .22 + .05 * math.sin(t * 9), "#FFD84A", 0)
        if t > b: sv(c, c_(0, 40, 130, "#0A0B1C", 8, 90) + c_(-50, 0, 14, "#FFFFFF", 3) + c_(-50, 2, 6, MUC, 0) + c_(50, 0, 14, "#FFFFFF", 3) + c_(50, 2, 6, MUC, 0) + c_(-120, -40, 40, "#9AA3B5", 6) + c_(120, -40, 40, "#9AA3B5", 6), 210, 1210, nay((t - b) / .3, 1.5) * .9)
        if t > d: dan(c, chu_to("KHO", KEM_, 70), 770, 1000, nay((t - d) / .3, 1.6), 8); sv(c, r_(-90, -55, 180, 110, "#C98B57", 10) + p_("M-90 0 H90 M0 -55 V55", s="#8A5A2E", v=8), 800, 1110, 1.0, -6)
        nv(c, "G", 790, 1990, 560, t, "len_phai", mat="soc", nx=-1.2, bong=False); nv(c, "T", 190, 1990, 560, t, "xoe", mat="vui", nx=.9, ny=-1, bong=False)
        if t > e: dan(c, chu_to("ĐÈN TRẦN: 1 CÁI", KEM_, 44), 480, 840, nay((t - e) / .3, 1.4)); dan(c, dau_tich(False), 700, 760, nay((t - e - .5) / .3, 2.4))
    dan_nhan(c, t, .1, 480, 540, "PHÒNG TỐI NHƯ HANG", mau="#5C6BC0", co=76, den=e); dan_nhan(c, t, e, 480, 540, "SÁNG QUẮC?", mau=DO, co=100); toi_goc(c, .4)

def S1(c, t):      # một ổ cắm gánh quá nhiều
    a = luc(0, "quạt"); b = luc(0, "nồi"); d = luc(0, "máy"); e = luc(1, "nóng"); f = luc(1, "chập"); s = luc(1, "Dừng") - .05
    sh = 8 * math.sin(t * 40) if t > e else 0; m = May(c, kf(t, (0, 1.06), (.25, 1.0), (s, 1.02, em), (s + .2, 1.1), (9, 1.08, em)), 480 + sh, 1000)
    with m.lop(.45): hoa_nen(c, t, "tia", "#FFB08A", "#F04A3A", "#FFFFFF", a=85)
    with m.lop(1):
        nong = em(min(1, max(0, (t - s) / 1.5)))
        for x_, ld, t0 in ((200, "quat", a), (480, "noi", b), (760, "may", d)):
            if t > t0 - .1: thiet_bi(c, x_, 760, 1.15 * nay((t - t0 + .1) / .3, 1.4), ld); sv(c, p_(f"M0 100 Q{(480 - x_) * .2:.0f} 200 {(480 - x_) * .5:.0f} 330", s=MUC, v=9), x_, 760, 1.0, bong=False)
        o_cam(c, 480, 1180, 1.0, nong); hoi_nong(c, t, 480, 1130, 1.0, 3) if t > e else None
        if t > e: dan(c, chu_to("NÓNG", DO, 70), 250, 1050, nay((t - e) / .3, 1.6), -10)
        if t > f: sv(c, p_("M20 -130 L-30 0 H10 L-20 120 L50 -20 H8 Z", "#FFD84A", 6), 760, 1130, 1.3 * nay((t - f) / .25, 1.8), 8); dan(c, chu_to("CHẬP", DO, 70), 700, 1010, nay((t - f) / .3, 1.6), 8)
        nv(c, "G", 800, 1990, 440, t, "chi_trai" if t > s else "xoe", mat="gian" if t > s else "soc", nx=-1, bong=False); nv(c, "T", 170, 1990, 440, t, "xoe", mat="soc", nx=.8, ny=-1, bong=False)
    dan_nhan(c, t, .08, 480, 540, "CẮM DỒN VÀO MỘT Ổ", mau=DO, co=70, den=e); dan_nhan(c, t, e - .05, 480, 540, "Ổ NÓNG LÊN → CHẬP", mau=DO, co=70); toi_goc(c, .4)

def S2(c, t):      # ba điều nhớ
    a = luc(0, "đừng"); b = luc(0, "dây"); d = luc(0, "ngủ"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "soc", "#CFF5D5", "#7ED394", "#FFFFFF", a=70)
    with m.lop(1):
        for i, (t0, ten, ve) in enumerate(((a, "ĐỪNG CẮM DỒN", "o"), (b, "DÂY HỞ THÌ BỎ", "day"), (d, "NGỦ, ĐI RA: TẮT", "den"))):
            y = 800 + 250 * i; q = nay((t - t0 + .15) / .3, 1.3) if t > t0 - .15 else 0
            sv(c, r_(-400, -110, 800, 220, "#FFFFFF", 34), 480, y, q); dan(c, chu_to(f"{i + 1}", KEM_, 88), 140, y, q)
            dan(c, chu_to(ten, MUC, 50, 0), 520, y - 30, q)
            if q > 0:
                if ve == "o": o_cam(c, 400, y + 50, .42 * q); dan(c, dau_tich(False), 720, y + 40, q * .7)
                elif ve == "day": sv(c, p_("M-140 20 Q-70 -40 0 20 Q70 70 140 0", s="#7A6A55", v=12) + p_("M-8 -30 L8 -10 M10 -34 L-4 -8", s="#FFD84A", v=7), 420, y + 50, .9 * q); dan(c, dau_tich(False), 720, y + 40, q * .7)
                else: sv(c, p_("M60 -50 A60 60 0 1 0 60 60 A46 46 0 1 1 60 -50 Z", "#FFD84A", 7), 330, y + 50, .6 * q); cong_tac(c, 520, y + 52, .5 * q, t < d + .6); dan(c, dau_tich(), 720, y + 40, q * .7)
    dan_nhan(c, t, .08, 480, 540, "NHỚ BA ĐIỀU", mau="#2E8F5A", co=96, den=9); toi_goc(c, .4)

def S3(c, t):      # dây đèn rèm rủ như mưa
    k = luc(0, "dây") - .15; s6 = luc(0, "sáu"); s8 = luc(0, "tám"); s12 = luc(0, "mười"); s16 = luc(0, "hay"); ph = luc(0, "phích")
    m = May(c, kf(t, (0, 1.0), (k, 1.0), (k + .4, 1.04, em), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "sao", "#6A3FA0", "#2D1459", "#F2C4FF", a=70)
    with m.lop(1):
        sv(c, r_(-420, -16, 840, 32, "#B8B8C8", 14), 480, 640, 1.0)
        for i, (x, dai) in enumerate(((120, 270), (230, 420), (340, 330), (450, 480), (560, 300), (670, 440), (780, 360), (870, 250))): day_den(c, t, x, 656, dai, k + .08 * i, True, i * .7)
        if t > k: tam_hinh(c, "shop", 480, 1180, 480 * nay((t - k - .3) / .35, 1.4))
        for tt, lab, x in ((s6, "6 M", 170), (s8, "8 M", 370), (s12, "12 M", 570), (s16, "16 M", 770)):
            if t > tt: dan(c, chu_to(lab, KEM_, 66), x, 1400, nay((t - tt) / .3, 1.6), -4)
        if t > ph: sv(c, r_(-50, -34, 100, 68, "#FFFFFF", 16) + r_(50, -18, 36, 12, "#C9C9D2", 4) + r_(50, 8, 36, 12, "#C9C9D2", 4), 880, 1290, nay((t - ph) / .3, 1.6)); dan(c, chu_to("PHÍCH NỐI", KEM_, 36), 850, 1360, nay((t - ph) / .3, 1.4))
    dan_nhan(c, t, .1, 480, 540, "PHÒNG LUNG LINH?", mau="#8E44AD", co=76, den=k + .4); dan_nhan(c, t, k + .4, 480, 540, "DÂY ĐÈN RÈM", mau=DO, co=96); toi_goc(c, .4)

def S4(c, t):      # ba bước
    a = luc(0, "Treo") - .05; b = luc(0, "thả") - .05; d = luc(0, "cắm") - .05; m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "o", "#FFE9C4", "#FFC46B", "#FFFFFF", a=70)
    with m.lop(1):
        sv(c, r_(-420, -300, 840, 660, "#BFE3F7", 24), 480, 1000, nay((t - .05) / .3, 1.2))
        sv(c, r_(-400, -16, 800, 32, "#B8B8C8", 14), 480, 700, 1.0)
        for i, x in enumerate((140, 260, 380, 500, 620, 740, 820)):
            if t > a + .08 * i: sv(c, p_("M0 -10 Q16 -40 0 -50", s=MUC, v=8), x, 700, 1.0, bong=False)
        for i, x in enumerate((140, 260, 380, 500, 620, 740, 820)): day_den(c, t, x, 716, 320 + 60 * (i % 3), b + .06 * i, t > d, i * .6)
        if t > d: sv(c, r_(-38, -50, 76, 100, "#FFFFFF", 14) + c_(0, 0, 8, MUC, 0), 880, 1250, 1.0); u = em(min(1, (t - d) / .4)); sv(c, r_(-44, -30, 88, 60, "#F4F1EA", 12) + p_("M-44 0 Q-120 0 -180 80", s=MUC, v=8), 880 - 120 * (1 - u), 1250 - 0, 1.0)
        if t > d + .4: [giay_mau(c, t, d + .4, 700, 1000, 20, .6)]
    dan_nhan(c, t, .08, 480, 540, "MÓC LÊN THANH", "BƯỚC 1", mau=XANH, co=84, den=b); dan_nhan(c, t, b, 480, 540, "THẢ DÂY RỦ XUỐNG", "BƯỚC 2", mau=XANH, co=78, den=d); dan_nhan(c, t, d, 480, 540, "CẮM PHÍCH VÔ", "BƯỚC 3", mau=XANH, co=88); toi_goc(c, .4)

def S5(c, t):      # đừng bó kín trong vải
    a = luc(0, "kín"); b = luc(1, "thoáng"); d = luc(1, "chiều"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "song", "#D8E4F8", "#8FA8D8", "#FFFFFF", a=70)
    with m.lop(1):
        q1 = nay((t - .1) / .3, 1.2); sv(c, r_(-330, -170, 660, 340, "#FFFFFF", 30), 480, 740, q1)
        sv(c, p_("M-250 -100 H250 V120 H-250 Z", "#F0A8B4", 7) + "".join(p_(f"M{x} -100 V120", s="#D8808E", v=5) for x in range(-200, 250, 80)), 420, 740, q1 * .8)
        sv(c, p_("M-230 40 Q-100 -40 40 40 Q150 120 240 20", s="#FFD84A", v=8) + "".join(c_(-200 + 60 * i, 30 - 20 * math.sin(i), 12, "#FFD84A", 3) for i in range(7)), 420, 740, q1 * .9)
        if t > a: dan(c, chu_to("BÓ KÍN", DO, 52), 700, 640, nay((t - a) / .3, 1.6), 8); dan(c, dau_tich(False), 700, 790, nay((t - a - .2) / .3, 2.4))
        if t > b - .1:
            q2 = nay((t - b + .1) / .3, 1.2); sv(c, r_(-330, -170, 660, 340, "#FFFFFF", 30), 480, 1130, q2)
            [day_den(c, t, 190 + 120 * i, 1010, 200 + 40 * (i % 2), b, True, i * .8) for i in range(6)]
            dan(c, chu_to("THOÁNG", XANH, 52), 700, 1200, q2, 6); dan(c, dau_tich(), 740, 1120, nay((t - b - .2) / .3, 2.4))
        if t > d: sv(c, p_("M-300 0 H300 M-300 -22 V22 M300 -22 V22", s=DO, v=9), 480, 1330, nay((t - d) / .3, 1.2)); dan(c, chu_to("VỪA BỨC TƯỜNG", KEM_, 40), 480, 1390, nay((t - d) / .3, 1.4))
    dan_nhan(c, t, .08, 480, 520, "ĐỪNG BÓ CHẶT TRONG VẢI", mau=DO, co=56, den=b); dan_nhan(c, t, b - .05, 480, 520, "ĐỂ THOÁNG, CHỌN ĐÚNG DÀI", mau=XANH, co=54); toi_goc(c, .5)

def S6(c, t):
    canh_ket(c, t, lambda c, k: tam_hinh(c, "shop", 480, 1010, 420 + 30 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("PHÒNG LUNG LINH", "NHƯ QUÁN CÀ PHÊ"), "ĐÈN RÈM Ở GIỎ HÀNG", nen_="hem", co1=70, co2=64)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, 1.55, "phet", .6), (1, 0, 1.1, "gion", .7), (1, 1, 1.0, "bop2", .7), (2, 0, 1.9, "phet", .7), (5, 1, 1.5, "chum_choe", .6), (0, 0, .05, "ken_buon", .7), (0, 0, "hang", "vut", .7), (0, 0, "chuột", "bop2", .7), (0, 0, "kho", "bich", .8), (0, 1, "Tui", "bop", .7), (0, 1, "sáng", "ding", .8), (0, 1, ("cuoi", -.1), "giat_minh", .6),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "quạt", "bop", .8), (1, 0, "nồi", "tach", .8), (1, 0, "máy", "bich", .8), (1, 1, "Dừng", "bich_nang", .9), (1, 1, "nóng", "hit_ha", .7), (1, 1, "chập", "no_may", .9), (1, 1, ("cuoi", -.1), "chit", .6),
         (2, 0, .05, "vut_ngan", .7), (2, 0, "ba", "ding", .8), (2, 0, "đừng", "chuong_ban", .7), (2, 0, "dây", "xe_giay", .7), (2, 0, "ngủ", "tho_dai", .6), (2, 0, "tắt", "tat_giay", .8),
         (3, 0, .05, "trong_don", .7), (3, 0, "dây", "vut_hoat_hinh", .8), (3, 0, "lung", "lap_lanh", .9), (3, 0, "sáu", "bop", .7), (3, 0, "tám", "bop2", .7), (3, 0, "mười", "ding", .7), (3, 0, "hay", "bop", .7), (3, 0, "phích", "tach", .8),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "Treo", "bop2", .8), (4, 0, "thả", "vut", .9), (4, 0, "rủ", "gion", .7), (4, 0, "cắm", "chit", .9), (4, 0, ("cuoi", -.1), "lap_lanh", .9),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "kín", "giat_minh", .7), (5, 1, "Để", "bich", .8), (5, 1, "bó", "ken_buon", .7), (5, 1, "chiều", "bop", .7), (5, 1, ("cuoi", -.1), "ding", .7),
         (6, 0, .03, "vo_tay", .7), (6, 0, "quán", "bung_tay2", .8), (6, 1, (0, -.12), "vut_cao", .8), (6, 1, "đứa", "bop", .7), (6, 1, "hang", "dam_dong_o", .7), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "cang", 1: "cang", 2: "vui", 3: "bua", 4: "vui", 5: "cang", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
