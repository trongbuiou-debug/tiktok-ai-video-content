"""Đèn LED xoay 360 độ: câu đố Tết, thay bóng đèn."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .3, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .15, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("chui", 540, 900), 3: ("quet", -1), 4: ("quet", 1), 5: ("quet", -1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read()); exec(open("/home/user/loat/bo/phu.py", encoding="utf-8").read())

def S0(c, t):      # câu đố Tết
    a = luc(0, "việc"); s1 = luc(1, 0) - .05; m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.1, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "cham", "#FFE066", "#FF9F1C", "#FFFFFF", a=90)
    with m.lop(1):
        for i, (ch, tx) in enumerate((("A", "LEO GHẾ VẶN LIỀN"), ("B", "TẮT CÔNG TẮC TRƯỚC"), ("C", "GỌI THỢ ĐIỆN"))):
            the_abc(c, 480, 760 + i * 170, ch, tx, nay((t - a - .1 * i) / .3, 1.3) if t > a else 0, tick=(-1 if (i == 0 and t > s1 + 1.0) else 0))
        nv(c, "G", 800, 1990, 560, t, "len_phai", mat="vui", nx=-1.2, bong=False); nv(c, "T", 240, 1990, 600, t, "gay_co" if t < s1 else "len_troi", mat="nghi" if t < s1 else "cuoi", nx=.9, ny=-1, bong=False)
    dan_nhan(c, t, .1, 480, 540, "CÂU ĐỐ TẾT", "THAY BÓNG ĐÈN: VIỆC ĐẦU TIÊN?", mau=DO, co=96); toi_goc(c, .4)

def S1(c, t):      # tắt công tắc, đợi nguội, vặn
    a = luc(0, "công") - .05; b = luc(0, "nguội") - .05; d = luc(0, "vặn") - .05; w = luc(0, "giật") - .05
    m = May(c, kf(t, (0, 1.08), (.25, 1.0), (w, 1.02, em), (w + .2, 1.07), (9, 1.1, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "soc", "#27C6B8", "#0E7C86", "#FFFFFF", a=40)
    with m.lop(1):
        sang = 1.0 if t < a + .3 else 0.0; bong_den(c, 600, 1000, 1.3, sang if t < b else 0.0, "#FFD84A", 0 if t < d else 20 * math.sin((t - d) * 7))
        cong_tac(c, 220, 1000, 1.0, t < a + .3)
        if t > a + .35: dan(c, dau_tich(), 330, 840, 1.0 * nay((t - a - .35) / .3, 2.4))
        if t > b and t < d: sv(c, r_(-30, -150, 60, 300, "#FFFFFF", 28) + r_(-18, -30 + 120 * em(min(1, (t - b) / 1.2)), 36, 150 - 120 * em(min(1, (t - b) / 1.2)), "#4FA3E0", 14), 880, 1000, 1.0)
        if t > d: dan(c, dau_tich(), 780, 800, 1.2 * nay((t - d) / .3, 2.4))
        if t > w: sv(c, p_("M0 -120 L-50 0 L10 0 L-30 130 L70 -30 L10 -30 L50 -120 Z", "#FFD84A", 8), 600, 760, 1.1 * nay((t - w) / .3, 2.0)); dan(c, dau_tich(False), 760, 640, nay((t - w) / .3, 2.4))
    dan_nhan(c, t, .1, 480, 540, "SAI BÉT!", mau=DO, co=100, den=a); dan_nhan(c, t, a, 480, 540, "TẮT CÔNG TẮC", "BƯỚC 1", mau=XANH, co=90, den=b); dan_nhan(c, t, b, 480, 540, "ĐỢI BÓNG NGUỘI", "BƯỚC 2", mau=XANH, co=88, den=d); dan_nhan(c, t, d, 480, 540, "RỒI MỚI VẶN", "BƯỚC 3", mau=XANH, co=100, den=w); dan_nhan(c, t, w, 480, 540, "KẺO GIẬT, BỎNG", mau=DO, co=84); toi_goc(c, .4)

def S2(c, t):      # lộ hàng kiểu sân khấu
    k = luc(0, "đổi") - .3; v = luc(0, "xoay")
    m = May(c, kf(t, (0, 1.0), (k + .3, 1.04, em), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "sao", "#2A1B5E", "#0B0722", "#FFFFFF")
    with m.lop(1):
        lo_san_khau(c, t, k + .1, lambda c, y, q: tam_hinh(c, "shop", 540, 880 + y, 700, 0, 1.0, sx=1 - q * .3, sy=1 + q), "#C8102E", 1230)
        vong_song(c, t, v + .05, 360, 760, 150, VANG, 18, .7)
    dan_nhan(c, t, .12, 480, 520, "BÓNG ĐÈN ĐỔI MÀU", mau=DO, co=76, den=v); dan_nhan(c, t, v, 480, 520, "XOAY 360 ĐỘ", mau="#5C6BC0", co=94); toi_goc(c, .4)

def S3(c, t):      # điệu nhảy trong phòng tối
    a = luc(0, "đổi") - .05; b = luc(0, "xoay") - .05; d = luc(0, "khỏi") - .05; m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 980)
    with m.lop(.45): nen_mau(c, t, "#1A1038", "#0B0722", 0, 480, 900)
    with m.lop(1):
        vet_sang(c, t, 480, 900, 9, 1.0, 640, 150 if t > a else 50)
        bong_disco(c, t, 480, 780, 1.5, 1.0 if t > b else .3)
        if t > d: [dan(c, bong_den_ic(), 200 + 270 * i, 1000 + 90 * (i % 2), .6 * nay((t - d - .08 * i) / .3, 1.6)) for i in range(4)]
        nv(c, "T", 260, 1990, 760, t, "len_troi", mat="cuoi", nx=.9, ny=-1, bong=False); nv(c, "G", 800, 1990, 700, t, "xoe", mat="vui", nx=-1.2, bong=False)
    dan_nhan(c, t, .1, 480, 540, "ĐỦ MÀU", mau="#FF4F8B", co=110, den=b); dan_nhan(c, t, b, 480, 540, "XOAY VÒNG TRÒN", mau="#5C6BC0", co=84, den=d); dan_nhan(c, t, d, 480, 540, "KHỎI MUA CẢ CHỤC", mau=XANH, co=76); toi_goc(c, .4)
@lru_cache(None)
def bong_den_ic(): return lop_svg(r_(8, 8, 144, 144, "#FFFFFF", 30) + c_(80, 70, 34, "#FFD84A", 6) + r_(62, 100, 36, 22, "#8E96A3", 5) + p_("M116 40 L136 22 M124 74 H150", s=DO, v=7), 160, 160)

def S4(c, t):      # tắt, cắm, bật
    a = luc(0, "cắm") - .05; b = luc(0, "bật") - .05; m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "o", "#FFF1C9", "#FFC873", "#FFFFFF", a=70)
    with m.lop(1):
        sv(c, r_(-90, -40, 180, 110, "#8E96A3", 16) + r_(-60, -90, 120, 60, "#C9CDD6", 10), 600, 560, 1.4)
        y = 1180 - 520 * em(min(1, max(0, (t - a) / .7))) if t > a else 1180
        bong_disco(c, t, 600, y if t > a else 1180, 1.4, 1.0 if t > b else .2)
        cong_tac(c, 200, 1000, 1.0, t > b)
        if t > b: vet_sang(c, t, 480, 960, 6, 1.0, 420, 80)
        if t < a: sv(c, c_(0, 0, 60, "#FFFFFF", 6) + p_("M-30 0 H30", s=DO, v=14), 200, 800, 1.0)
    dan_nhan(c, t, .1, 480, 540, "TẮT ĐIỆN", "BƯỚC 1", mau=XANH, co=96, den=a); dan_nhan(c, t, a, 480, 540, "CẮM VÔ ĐUI", "BƯỚC 2", mau=XANH, co=92, den=b); dan_nhan(c, t, b, 480, 540, "BẬT CÔNG TẮC", "BƯỚC 3", mau=XANH, co=84); toi_goc(c, .4)

def S5(c, t):      # tạo không khí, không phải đèn đọc sách
    a = luc(1, "tạo"); b = luc(1, "học"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.04, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "song", "#B8E0FF", "#5B9BE0", "#FFFFFF", a=80)
    with m.lop(1):
        for i, (tx, ok, t0) in enumerate((("TẠO KHÔNG KHÍ", 1, a), ("HỌC BÀI: ĐÈN THƯỜNG", 0, b))):
            q = nay((t - t0 + .2) / .3, 1.3) if t > t0 - .2 else 0
            if q > 0: sv(c, r_(-330, -120, 660, 240, "#FFFFFF", 30), 480, 760 + i * 300, q); dan(c, chu_to(tx, KEM_, 50), 440, 760 + i * 300, q); dan(c, dau_tich(bool(ok)), 790, 760 + i * 300, .9 * q)
        nv(c, "T", 240, 1990, 620, t, "gay_co", mat="nghi", nx=.8, ny=-1, bong=False); nv(c, "G", 800, 1990, 620, t, "chi_trai", mat="vui", nx=-1, bong=False)
    dan_nhan(c, t, .08, 480, 540, "THAY ĐÈN HỌC?", mau="#5C6BC0", co=84, den=a); dan_nhan(c, t, a - .05, 480, 540, "CHỈ TẠO KHÔNG KHÍ", mau=DO, co=70); toi_goc(c, .5)

def S6(c, t):
    canh_ket(c, t, lambda c, k: tam_hinh(c, "shop", 480, 1010, 420 + 30 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("TIỆC TẾT TẠI GIA", "CÓ ĐÈN XOAY"), "NHÀ SÁNG, KHÔNG TỐI HANG", nen_="hem", co1=76, co2=62)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, .05, "chuong_ban", .7), (0, 0, "Câu", "ding", .7), (0, 0, "thay", "bop", .7), (0, 0, "việc", "nen_pho", .6), (0, 1, "Leo", "vut", .7), (0, 1, "ghế", "bich", .8), (0, 1, "lẹ", "gion", .6), (0, 1, "cơm", "ken_buon", .6),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "Sai", "bich_nang", .8), (1, 0, "công", "chit", .9), (1, 0, "nguội", "tho_dai", .8), (1, 0, "vặn", "xuoc_dia", .8), (1, 0, "giật", "no_may", .7), (1, 0, "bỏng", "phet", .8),
         (2, 0, .05, "trong_don", .7), (2, 0, "thay", "bop2", .7), (2, 0, "bóng", "lap_lanh", .9), (2, 0, "xoay", "vut_hoat_hinh", .8), (2, 0, "ba", "bong_bong", .7), (2, 0, ("cuoi", -.1), "ding", .7),
         (3, 0, .05, "vut", .8), (3, 0, "đổi", "bung_tay", .8), (3, 0, "xoay", "chum_choe", .7), (3, 0, "tường", "bop", .7), (3, 0, "khỏi", "tach", .8), (3, 0, ("cuoi", -.1), "cuoi_khuc_khich", .7),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "Tắt", "chit", .9), (4, 0, "cắm", "bop2", .9), (4, 0, "bật", "ding", .9), (4, 0, ("cuoi", -.1), "lap_lanh", .8),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "khỏi", "giat_minh", .7), (5, 1, "Đâu", "bich", .8), (5, 1, "tạo", "bop", .8), (5, 1, "học", "nem", .6), (5, 1, ("cuoi", -.1), "ding", .7),
         (2, 0, 1.7, "phet", .7), (3, 0, 2.0, "chit", .7), (5, 0, 1.1, "bop2", .7), (6, 0, 1.3, "chum_choe", .6), (6, 1, 1.9, "bich", .7), (6, 0, .03, "vo_tay", .7), (6, 0, "bật", "bung_tay2", .8), (6, 0, "Tui", "gion", .7), (6, 1, (0, -.12), "vut_cao", .8), (6, 1, "đứa", "bop", .7), (6, 1, "nhà", "dam_dong_o", .7), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "vui", 1: "cang", 2: "bua", 3: "vui", 4: "vui", 5: "bua", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
