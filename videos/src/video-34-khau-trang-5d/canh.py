"""Khẩu trang 5D: Nợ lập hóa đơn cái khẩu trang đeo năm ngày."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .3, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .2, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("chui", 540, 900), 3: ("quet", -1), 4: ("quet", 1), 5: ("quet", -1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read()); exec(open("/home/user/loat/bo/phu.py", encoding="utf-8").read())
def mat_nguoi(c, x, y, k=1.0, mat=None):
    sv(c, c_(0, 0, 150, "#FFE0C2", 8, 170) + p_("M-150 -40 Q-150 -190 0 -190 Q150 -190 150 -40 Q60 -120 -150 -40 Z", "#2B2B33", 6) + c_(-52, -20, 11, MUC, 0) + c_(52, -20, 11, MUC, 0) + c_(-92, 30, 20, "#FFB4A8", 0, 12) + c_(92, 30, 20, "#FFB4A8", 0, 12), x, y, k)

def S0(c, t):      # hóa đơn
    a = luc(0, "cái") ; b = luc(0, "năm"); d = luc(0, "tính"); s1 = luc(1, 0) - .05; m = May(c, kf(t, (0, 1.08), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.1), (9, 1.14, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "sach", "#C4F0E4", "#5CC9A7", "#FFFFFF", a=60)
    with m.lop(1):
        q = nay((t - .05) / .3, 1.2)
        sv(c, p_("M-250 -330 H250 V330 L220 360 L180 330 L140 360 L100 330 L60 360 L20 330 L-20 360 L-60 330 L-100 360 L-140 330 L-180 360 L-220 330 L-250 360 Z", "#FFFFFF", 8) + p_("M-190 -210 H190 M-190 -60 H190 M-190 90 H190", s="#C9D3E0", v=6), 480, 840, q)
        dan(c, chu_to("HÓA ĐƠN", DO, 74), 480, 600, q)
        if t > a: dan(c, chu_to("KHẨU TRANG x1", KEM_, 44), 400, 720, nay((t - a) / .3, 1.3))
        if t > b: dan(c, chu_to("ĐEO 5 NGÀY", KEM_, 44), 400, 860, nay((t - b) / .3, 1.3)); vi_khuan(c, t, 700, 850, .8 * nay((t - b) / .3, 1.6))
        if t > d: dan(c, chu_to("TIỀN VI KHUẨN: ???", DO, 44), 440, 1010, nay((t - d) / .3, 1.3))
        if t > s1: sv(c, c_(0, 0, 110, "none", 12) + c_(0, 0, 90, "none", 5), 640, 1090, 1.0, -14, bong=False); dan(c, chu_to("KHÔNG TRẢ NỔI", DO, 46), 640, 1090, nay((t - s1) / .3, 1.6), -14)
        nv(c, "G", 790, 1990, 560, t, "len_phai", mat="gian", nx=-1.2, bong=False); nv(c, "T", 200, 1990, 560, t, "xoe", mat="soc", nx=.9, ny=-1, bong=False)
    dan_nhan(c, t, .1, 480, 540, "NỢ LẬP HÓA ĐƠN", mau=DO, co=88); toi_goc(c, .4)

def S1(c, t):      # dùng một lần, ẩm dơ thì thay
    a = luc(0, "một"); b = luc(0, "ẩm"); d = luc(0, "thay"); m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.06, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "cham", "#7FD6FF", "#2E8FD8", "#FFFFFF", a=70)
    with m.lop(1):
        for i, x in enumerate((200, 480, 760)):
            day = i * .5; q = nay((t - .1 - .2 * i) / .3, 1.3); mat_na(c, x, 800, .8 * q, 0, day=day)
            dan(c, chu_to(f"NGÀY {1 + 2 * i}", KEM_, 44), x, 960, q)
            if i >= 1 and t > a + .2: vi_khuan(c, t, x - 70, 700, .5 * nay((t - a - .2 * i) / .3, 1.6)); vi_khuan(c, t, x + 70, 880, .45 * nay((t - a - .3 * i) / .3, 1.6))
        if t > b: [sv(c, c_(0, 0, 11, "#8FD3F0", 3, 18), 620 + 70 * (i % 3) + 20, 1100 + 60 * ((t * 2 + i * .3) % 1), 1.0) for i in range(6)]
        sv(c, r_(-330, -140, 660, 280, "#FFFFFF", 34), 480, 1250, nay((t - d + .2) / .3, 1.2) if t > d - .2 else 0)
        if t > d: mat_na(c, 270, 1250, .6, 0); mui_ten(c, 400, 1250, 560, 1250, XANH, 18); mat_na(c, 700, 1250, .6, 0, day=.9); sv(c, c_(0, 0, 44, "#F0525A", 6) + p_("M-20 0 H20", s="#FFFFFF", v=14), 700, 1250, 1.0)
    dan_nhan(c, t, .1, 480, 540, "DÙNG MỘT LẦN", mau=XANH, co=96, den=b); dan_nhan(c, t, b - .05, 480, 540, "ẨM HOẶC DƠ: THAY LIỀN", mau=DO, co=66); toi_goc(c, .4)

def S2(c, t):      # lộ hàng bằng hộp mở
    k = luc(0, "combo") - .1; v = luc(0, "hai"); h = luc(0, "năm")
    m = May(c, kf(t, (0, 1.0), (k, 1.0), (k + .4, 1.05, em), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "tia", "#FFE08A", "#FFA63D", "#FFFFFF", a=80)
    with m.lop(1): lo_hop(c, t, k, lambda c, y, q: tam_hinh(c, "shop", 540, 880 + y, 740, 0, 1.0, sx=1 - q * .3, sy=1 + q), "#C98B57", 1380)
    dan_nhan(c, t, .12, 480, 520, "THAY NHIỀU THÌ PHẢI CÓ NHIỀU", mau="#5C6BC0", co=54, den=k + .3); dan_nhan(c, t, k + .3, 480, 520, "COMBO 200 CÁI", mau=DO, co=96, den=h); dan_nhan(c, t, h, 480, 520, "KHẨU TRANG 5D", mau=XANH, co=84); toi_goc(c, .4)

def S3(c, t):      # bụi bật ra khỏi khẩu trang
    a = luc(0, "người"); b = luc(0, "ngăn"); d = luc(0, "dùng") ; m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.06, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "luc", "#FFB4C8", "#E8557E", "#FFFFFF", a=55)
    with m.lop(1):
        mat_na(c, 640, 960, 1.9, 0); sv(c, p_("M0 -330 V330", s="#FFFFFF", v=10), 520, 960, 1.0, bong=False)
        for i in range(12):
            u = (t * 1.2 + i * .13) % 1; x = 120 + 330 * u; y = 640 + 52 * i + 12 * math.sin(i); bounce = u > .93
            if t > b - .2: c.drawCircle(x if u < .95 else 520 - 380 * (u - .95) * 3, y, 14, skia.Paint(AntiAlias=True, Color=_skc("#8B5E3C")))
        if t > b: dan(c, chu_to("BỤI", "#8B5E3C", 56), 250, 560, nay((t - b) / .3, 1.6))
        if t > a - .1 and t < b: nv(c, "G", 220, 1990, 520, t, "xoe", mat="vui", nx=-1.2, bong=False)
        if t > d: dan(c, dau_tich(), 820, 700, nay((t - d) / .3, 2.4)); sv(c, r_(-90, -40, 180, 80, "#FFFFFF", 14) + p_("M-60 0 H60", s=DO, v=8), 820, 1330, 1.2)
    dan_nhan(c, t, .1, 480, 540, "DÀNH CHO NGƯỜI LỚN", mau="#5C6BC0", co=66, den=b); dan_nhan(c, t, b - .05, 480, 540, "NGĂN BỤI MỊN", mau=DO, co=96, den=d); dan_nhan(c, t, d - .05, 480, 540, "DÙNG MỘT LẦN RỒI BỎ", mau=XANH, co=66); toi_goc(c, .4)

def S4(c, t):      # che kín, kéo xuống cằm, vắt quai
    a = luc(0, "kéo") - .05; b = luc(0, "vắt") - .05; m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.06, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "o", "#FFF3C4", "#FFCF5C", "#FFFFFF", a=70)
    with m.lop(1):
        mat_nguoi(c, 480, 940, 1.5)
        u = em(min(1, t / .6)); mat_na(c, 480 + 520 * (1 - u), 1050 - (60 if t > a else 0) * em(min(1, (t - a) / .4)), 1.5, 0)
        if t > a: mui_ten(c, 480, 1260, 480, 1360, XANH, 18)
        if t > b: sv(c, p_("M-150 40 Q-210 40 -200 -60", s=MUC, v=12), 480, 940, 1.5, bong=False); sv(c, p_("M150 40 Q210 40 200 -60", s=MUC, v=12), 480, 940, 1.5, bong=False); dan(c, dau_tich(), 790, 700, nay((t - b) / .3, 2.4))
    dan_nhan(c, t, .1, 480, 540, "CHE KÍN MŨI, MIỆNG", "BƯỚC 1", mau=XANH, co=78, den=a); dan_nhan(c, t, a, 480, 540, "KÉO XUỐNG CẰM", "BƯỚC 2", mau=XANH, co=88, den=b); dan_nhan(c, t, b, 480, 540, "VẮT QUAI QUA TAI", "BƯỚC 3", mau=XANH, co=80); toi_goc(c, .4)

def S5(c, t):      # khói bụi nặng, hóa chất thì cần loại chuyên dụng
    a = luc(1, "khói"); b = luc(1, "chuyên"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.04, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "song", "#CFCFE8", "#8C8CB8", "#FFFFFF", a=70)
    with m.lop(1):
        sv(c, r_(-300, -160, 600, 320, "#FFFFFF", 30), 480, 760, nay((t - .1) / .3, 1.2)); mat_na(c, 330, 760, .6, 0)
        if t > a: [c.drawCircle(560 + 40 * math.sin(t * 2 + i), 840 - 70 * ((t * .8 + i * .2) % 1) * 2, 34 + 10 * i, skia.Paint(AntiAlias=True, Color=_skc("#6B6B7A", 150))) for i in range(4)]; dan(c, dau_tich(False), 640, 650, nay((t - a) / .3, 2.4))
        if t > b: sv(c, r_(-300, -160, 600, 320, "#FFFFFF", 30), 480, 1150, nay((t - b) / .3, 1.2)); sv(c, p_("M-100 -40 Q0 -90 100 -40 L100 60 Q0 110 -100 60 Z", "#8FD3F0", 8) + c_(-60, 50, 26, "#555B6C", 6) + c_(60, 50, 26, "#555B6C", 6), 330, 1150, 1.0); dan(c, chu_to("LOẠI CHUYÊN DỤNG", KEM_, 40), 590, 1150, nay((t - b) / .3, 1.4)); dan(c, dau_tich(), 700, 1030, nay((t - b - .2) / .3, 2.4))
        nv(c, "T", 200, 1990, 440, t, "gay_co", mat="nghi", nx=.8, ny=-1, bong=False); nv(c, "G", 800, 1990, 440, t, "chi_trai", mat="vui", nx=-1, bong=False)
    dan_nhan(c, t, .08, 480, 540, "KHÓI BỤI, HÓA CHẤT?", mau=DO, co=72, den=b); dan_nhan(c, t, b - .05, 480, 540, "CẦN LOẠI CHUYÊN DỤNG", mau=XANH, co=66); toi_goc(c, .5)

def S6(c, t):
    canh_ket(c, t, lambda c, k: tam_hinh(c, "shop", 480, 1010, 420 + 30 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("SÁNG MỘT CÁI", "ƯỚT THAY MỘT CÁI"), "COMBO 200 CÁI, KHỎI ĐEO LẠI", nen_="hem", co1=76, co2=62)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, 0.8, "vai", .6), (0, 0, 3.68, "ly", .6), (0, 1, 0.81, "rac", .6), (1, 0, 3.66, "de", .6), (2, 0, 0.86, "ngay", .6), (5, 0, 0.83, "bong_no", .6), (5, 0, 2.31, "hit_ha", .6), (5, 1, 1.31, "giay", .6), (5, 1, 0.66, "vit", .6), (5, 1, 1.97, "coi", .6), (6, 1, 0.93, "chup", .6), (6, 1, 2.34, "rong_ga", .6), (0, 0, .05, "chuong_ban", .7), (0, 0, "lập", "bop", .8), (0, 0, "khẩu", "tach", .8), (0, 0, "năm", "bich", .8), (0, 0, "tính", "tien", .8), (0, 1, "Có", "giat_minh", .6),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "chỉ", "bop2", .8), (1, 0, "một", "ding", .8), (1, 0, "ẩm", "gion", .7), (1, 0, "dơ", "ken_buon", .7), (1, 0, "thay", "vut_hoat_hinh", .8), (1, 0, "khăn", "phet", .7),
         (2, 0, .05, "trong_don", .7), (2, 0, "Thay", "bop", .7), (2, 0, "combo", "bich_nang", .9), (2, 0, "hai", "lap_lanh", .9), (2, 0, "đê", "ding", .8), (2, 0, ("cuoi", -.1), "chum_choe", .6),
         (3, 0, .05, "vut", .7), (3, 0, "người", "bop2", .7), (3, 0, "ngăn", "bich", .9), (3, 0, "bụi", "chit", .8), (3, 0, "dùng", "nem", .7), (3, 0, ("cuoi", -.1), "ding", .7),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "Che", "xe_giay", .7), (4, 0, "kéo", "vut", .8), (4, 0, "vắt", "bop", .8), (4, 0, ("cuoi", -.1), "lap_lanh", .8),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "hóa", "giat_minh", .7), (5, 1, "Không", "bich_nang", .8), (5, 1, "chuyên", "ding", .8), (5, 1, "nha", "bop2", .7),
         (6, 0, .03, "vo_tay", .7), (6, 0, "sáng", "bung_tay2", .8), (6, 0, "ướt", "gion", .7), (6, 1, (0, -.12), "vut_cao", .8), (6, 1, "đứa", "bop", .7), (6, 1, "bảo", "dam_dong_o", .7), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "bua", 1: "vui", 2: "bua", 3: "cang", 4: "vui", 5: "cang", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
