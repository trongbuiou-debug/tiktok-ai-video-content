"""Đèn selfie kẹp điện thoại: selfie trong phòng tối ra cục than."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .3, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .2, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("chui", 540, 900), 3: ("quet", -1), 4: ("quet", 1), 5: ("quet", -1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read()); exec(open("/home/user/loat/bo/phu.py", encoding="utf-8").read())
def cua_so(c, x, y, k=1.0, sang=1.0):
    sv(c, r_(-140, -200, 280, 400, "#FFF6B0" if sang > .5 else "#33406B", 14) + p_("M0 -200 V200 M-140 0 H140", s=MUC, v=10), x, y, k)

def S0(c, t):      # selfie ra cục than
    a = luc(0, "tàng"); b = luc(0, "selfie"); s1 = luc(1, "Tui") - .05; m = May(c, kf(t, (0, 1.08), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.1), (9, 1.12, em)), 480, 960)
    with m.lop(.45): hoa_nen(c, t, "sao", "#2A2F66", "#12163B", "#7B84D8", a=60)
    with m.lop(1):
        q = nay((t - .05) / .3, 1.2); sv(c, r_(-230, -400, 460, 800, "#23262E", 56) + r_(-206, -376, 412, 752, "#05060C", 34), 480, 900, q)
        sv(c, c_(0, 40, 120, "#0B0B10", 6, 100) + c_(-40, 0, 16, "#FFFFFF", 0) + c_(40, 0, 16, "#FFFFFF", 0) + c_(-40, 2, 7, "#05060C", 0) + c_(40, 2, 7, "#05060C", 0) + (p_("M-34 70 Q0 96 34 70", s="#FFFFFF", v=7) if t > s1 else ""), 480, 860, 1.0 * q, 0, bong=False)
        if t > a: dan(c, chu_to("???", KEM_, 80), 700, 600, nay((t - a) / .3, 1.7), 8)
        if t > s1: dan(c, chu_to("CỤC THAN", DO, 60), 480, 1260, nay((t - s1) / .3, 1.6), -4)
        nv(c, "G", 800, 1990, 440, t, "len_phai", mat="soc", nx=-1.2, bong=False); nv(c, "T", 170, 1990, 440, t, "xoe", mat="soc" if t < s1 else "gian", nx=.9, ny=-1, bong=False)
    dan_nhan(c, t, .1, 480, 520, "SELFIE PHÒNG TỐI", mau="#5C6BC0", co=84, den=a); dan_nhan(c, t, a, 480, 520, "NGƯỜI TÀNG HÌNH?", mau=DO, co=84); toi_goc(c, .4)

def S1(c, t):      # đứng đối diện nguồn sáng
    a = luc(0, "quay"); b = luc(0, "đối"); d = luc(0, "giơ"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "o", "#FFF0C8", "#FFD27A", "#FFFFFF", a=60)
    with m.lop(1):
        u = em(min(1, max(0, (t - b + .1) / .6)))
        cua_so(c, 480 - 330 * u + 0, 760, 1.0)
        c.drawCircle(480 - 330 * u, 760, 0, skia.Paint())
        if t > a: dan(c, chu_to("QUAY LƯNG: TỐI", DO, 44), 480 if u < .5 else -999, 1280, nay((t - a) / .3, 1.5))
        mat_sang(c, 480 + 160 * u - 160 * 0, 1000 + 0, 1.0, 1 - .95 * u, quay_lung=(u < .5))
        sv(c, p_("M-60 -40 H60 M30 -66 L60 -40 L30 -14", s=XANH, v=10), 480 - 330 * u + 120, 1260, nay((t - b) / .3, 1.4) if t > b else 0, bong=False)
        if t > b: dan(c, chu_to("ĐỐI DIỆN: SÁNG", XANH, 44), 520, 1240, nay((t - b) / .3, 1.5)); dan(c, dau_tich(), 760, 800, nay((t - b - .3) / .3, 2.4))
        if t > d: sv(c, r_(-50, -90, 100, 180, "#23262E", 18) + r_(-42, -80, 84, 160, "#8FB8FF", 12), 480, 680 - 40 * em(min(1, (t - d) / .5)), 1.0); mui_ten(c, 700, 800, 700, 680, XANH, 16)
    dan_nhan(c, t, .08, 480, 520, "QUAY LƯNG RA CỬA SỔ: TỐI", mau=DO, co=58, den=b); dan_nhan(c, t, b - .05, 480, 520, "ĐỐI DIỆN, GIƠ CAO HƠN MẮT", mau=XANH, co=56); toi_goc(c, .4)

def S2(c, t):      # bật đèn: lộ hàng bằng cú chớp sáng
    k = luc(0, "kẹp") + .15; m = May(c, kf(t, (0, 1.0), (k, 1.0), (k + .5, 1.05, em), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "tia", "#FFFFFF", "#FFE06B", "#FFFFFF", a=90) if t > k else nen_mau(c, t, "#1B1F4B", "#0D0F2E")
    with m.lop(1):
        if t < k: dan(c, chu_to("TỐI THUI", KEM_, 90), 480, 1000, nay((t - .1) / .3, 1.4), -4)
        else: tam_hinh(c, "shop", 480, 1020, 640 * nay((t - k - .05) / .35, 1.3))
        chop_sang(c, t, k, 480, 1000, 1000)
    dan_nhan(c, t, .1, 480, 520, "HẾT SÁNG THÌ CÓ", mau="#5C6BC0", co=76, den=k + .2); dan_nhan(c, t, k + .2, 480, 520, "ĐÈN SELFIE KẸP", mau=DO, co=96); toi_goc(c, .4)

def S3(c, t):      # ba ưu điểm, mỗi lần một thẻ lớn
    a = luc(0, "Chỉnh"); b = luc(0, "sạc"); d = luc(0, "đi"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "luc", "#C9F0D8", "#59C98A", "#FFFFFF", a=60) if t < b else hoa_nen(c, t, "cham", "#FFD0DC", "#F27A9A", "#FFFFFF", a=70) if t < d else hoa_nen(c, t, "sach", "#CFEFFF", "#6FB8F0", "#FFFFFF", a=70)
    with m.lop(1):
        for t0, t1, ten, ve in ((a, b, "CHỈNH ĐỘ SÁNG", 0), (b, d, "SẠC LẠI ĐƯỢC", 1), (d, 99, "ĐI ĐÂU CŨNG MANG", 2)):
            if t0 - .05 < t < t1:
                q = nay((t - t0 + .05) / .3, 1.3); sv(c, r_(-380, -300, 760, 600, "#FFFFFF", 50), 480, 960, q); dan(c, chu_to(ten, MUC, 56, 0), 480, 1140, q)
                if ve == 0: sv(c, p_("M-220 0 H220", s=MUC, v=20) + p_("M-220 0 H%d" % (-220 + 440 * (.5 + .5 * math.sin((t - t0) * 2.5))), s="#FFC53D", v=14) + c_(-220 + 440 * (.5 + .5 * math.sin((t - t0) * 2.5)), 0, 34, "#FFFFFF", 8) + c_(-300, -120, 30, "#FFC53D", 5), 480, 940, q)
                elif ve == 1: pin_icon(c, 440, 940, 1.2 * q, .15 + .85 * em(min(1, (t - t0) / 1.5)), None, 1.2); sv(c, p_("M0 0 H90 M70 -20 L90 0 L70 20", s=MUC, v=12), 780, 940, q, bong=False)
                else: sv(c, r_(-120, -150, 240, 300, "#5C6BC0", 40) + r_(-70, -60, 140, 110, "#3F4A99", 18), 380, 960, q); den_kep(c, 620, 900, .6 * q, 20)
    dan_nhan(c, t, .08, 480, 540, "BA ĐIỂM CỘNG", mau="#2E8F5A", co=84, den=a + .3); toi_goc(c, .4)

def S4(c, t):      # ba bước
    a = luc(0, "Kẹp") - .05; b = luc(0, "bấm") - .05; d = luc(0, "chỉnh") - .05; m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "song", "#E3D4FF", "#A184E8", "#FFFFFF", a=70)
    with m.lop(1):
        sv(c, r_(-190, -330, 380, 660, "#23262E", 48) + r_(-170, -310, 340, 620, "#10121A", 34), 480, 1060, 1.0)
        mat_sang(c, 480, 1080, .9, 1.0 if t < b else max(.05, 1 - (t - b) / 1.2) if t < d else .05 + .15 * (.5 + .5 * math.sin(t * 3)))
        u = em(min(1, max(0, (t - a) / .5))); den_kep(c, 480, 690 - 300 * (1 - u), 1.15, 0, 1.0 if t > b else 0)
        if t > b: c.drawCircle(480, 760, 120 + 20 * math.sin(t * 8), skia.Paint(AntiAlias=True, Color=_skc("#FFF6B0", 60))); dan(c, dau_tich(), 780, 640, nay((t - b) / .3, 2.4))
        if t > d: sv(c, p_("M-150 0 H150", s=MUC, v=16) + c_(60 * math.sin(t * 3), 0, 26, "#FFC53D", 7), 480, 1470, nay((t - d) / .3, 1.3))
    dan_nhan(c, t, .08, 480, 540, "KẸP LÊN MÉP ĐIỆN THOẠI", "BƯỚC 1", mau=XANH, co=62, den=b); dan_nhan(c, t, b, 480, 540, "BẤM NÚT BẬT", "BƯỚC 2", mau=XANH, co=88, den=d); dan_nhan(c, t, d, 480, 540, "CHỈNH SÁNG VỪA MẶT", "BƯỚC 3", mau=XANH, co=74); toi_goc(c, .4)

def S5(c, t):      # đèn nhỏ: chụp gần mặt thôi
    a = luc(0, "bé"); b = luc(1, "gần"); d = luc(1, "xa"); m = May(c, kf(t, (0, 1.18), (9, 1.18, em)), 480, 960)
    with m.lop(.45): hoa_nen(c, t, "kim_cuong", "#D5E0F5", "#8FA6D8", "#FFFFFF", a=70)
    with m.lop(1):
        q = nay((t - .08) / .3, 1.2); sv(c, p_("M-300 -140 L-300 140 H300 V-140 Z", "#2A2F4A", 8), 480, 760, q)
        den_kep(c, 230, 760, .55 * q, 0); sv(c, p_("M0 -40 L330 -130 V130 L0 40 Z", "#FFF6B0", 0, them='fill-opacity=".35"'), 250, 760, q, bong=False)
        mat_sang(c, 470, 770, .5 * q, .0)
        sv(c, r_(-80, -50, 160, 100, "#6B5B7B", 18) + r_(-80, -90, 160, 50, "#7F6E8F", 18), 760, 800, q * .8); sv(c, r_(-50, -60, 100, 120, "#3A3F5C", 8), 660, 740, q * .6, 0)
        if t > a: dan(c, chu_to("ĐÈN BÉ XÍU", KEM_, 48), 240, 940, nay((t - a) / .3, 1.5))
        if t > b - .1: q2 = nay((t - b + .1) / .3, 1.2); dan(c, chu_to("GẦN MẶT", XANH, 56), 330, 1180, q2); dan(c, dau_tich(), 330, 1080, nay((t - b) / .3, 2.4))
        if t > d: dan(c, chu_to("XA: CẦN ĐÈN LỚN", DO, 46), 650, 1180, nay((t - d) / .3, 1.5)); dan(c, dau_tich(False), 760, 1080, nay((t - d) / .3, 2.4))
    dan_nhan(c, t, .08, 480, 540, "CHIẾU ĐƯỢC CẢ PHÒNG?", mau="#5C6BC0", co=66, den=b); dan_nhan(c, t, b - .05, 480, 540, "HỢP CHỤP GẦN MẶT", mau=XANH, co=70); toi_goc(c, .5)

def S6(c, t):
    canh_ket(c, t, lambda c, k: tam_hinh(c, "shop", 480, 1010, 420 + 30 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("HẾT CỤC THAN", "HẾT TÀNG HÌNH"), "ĐÈN SELFIE Ở GIỎ HÀNG", nen_="hem", co1=76, co2=76)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, 0.74, "phet", .6), (0, 0, 2.19, "gion", .6), (0, 0, 3.92, "chum_choe", .6), (0, 1, 0.94, "nem", .6), (1, 0, 0.91, "vai", .6), (1, 0, 2.99, "ly", .6), (1, 0, 6.04, "rac", .6), (2, 0, 2.27, "de", .6), (4, 0, 0.7, "ngay", .6), (5, 0, 1.37, "bong_no", .6), (5, 1, 0.73, "trong_don", .6), (0, 0, .05, "ken_buon", .7), (0, 0, "tàng", "bop2", .8), (0, 0, "selfie", "chup", .8), (0, 1, "Tui", "giat_minh", .7), (0, 1, "than", "bich", .9), (0, 1, ("cuoi", -.1), "tat_giay", .6),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "quay", "vut", .8), (1, 0, "đối", "ding", .9), (1, 0, "giơ", "bop", .8), (1, 0, ("cuoi", -.1), "lap_lanh", .8),
         (2, 0, .05, "tat_giay", .8), (2, 0, "kẹp", "bich_nang", .9), (2, 0, "sáng", "ding", .9), (2, 0, ("cuoi", -.1), "lap_lanh", .8),
         (3, 0, .05, "vut_ngan", .7), (3, 0, "Chỉnh", "bop", .8), (3, 0, "sạc", "chit", .8), (3, 0, "đi", "vut", .8), (3, 0, ("cuoi", -.1), "ding", .7),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "Kẹp", "tach", .9), (4, 0, "bấm", "bop2", .9), (4, 0, "chỉnh", "ding", .9), (4, 0, ("cuoi", -.1), "lap_lanh", .8),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "bé", "bop", .7), (5, 1, "Không", "bich", .8), (5, 1, "gần", "ding", .8), (5, 1, "xa", "ken_buon", .7), (5, 1, ("cuoi", -.1), "bop2", .6),
         (6, 0, .03, "vo_tay", .7), (6, 0, "cục", "bung_tay2", .8), (6, 1, (0, -.12), "vut_cao", .8), (6, 1, "đứa", "bop", .7), (6, 1, "than", "dam_dong_o", .7), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "cang", 1: "vui", 2: "bua", 3: "vui", 4: "vui", 5: "cang", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
