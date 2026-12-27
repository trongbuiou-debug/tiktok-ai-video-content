"""Tai nghe chụp tai chống ồn: cháy nhà mà Đời không nghe."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .3, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .2, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("chui", 540, 900), 3: ("quet", -1), 4: ("quet", 1), 5: ("quet", -1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read()); exec(open("/home/user/loat/bo/phu.py", encoding="utf-8").read())
def thanh_am(c, x, y, rong, pct, mau="#4FC16B", vach=None):
    sv(c, r_(-rong / 2, -24, rong, 48, "#FFFFFF", 24) + r_(-rong / 2 + 6, -18, max(8, (rong - 12) * pct), 36, mau, 18, 0), x, y, 1.0)
    if vach is not None: sv(c, p_(f"M{-rong / 2 + rong * vach:.0f} -48 V48", s=DO, v=9), x, y, 1.0, bong=False)

def S0(c, t):      # cháy nhà mà không nghe
    a = luc(0, "Cháy"); s1 = luc(1, "Nợ") - .05; b = luc(1, "nhạc"); m = May(c, kf(t, (0, 1.08), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.1), (9, 1.12, em)), 480, 960)
    with m.lop(.45): hoa_nen(c, t, "tia", "#FFC38A", "#F0523A", "#FFFFFF", a=80) if t < s1 else hoa_nen(c, t, "song", "#CFE0FF", "#6F8FE8", "#FFFFFF", a=70)
    with m.lop(1):
        if t < s1:
            dan(c, chu_to("CHÁY NHÀ!!!", DO, 110), 480, 760, nay((t - .1) / .3, 1.8) * (1 + .05 * math.sin(t * 20)), -4)
            [sv(c, p_("M0 60 Q-50 -20 0 -90 Q10 -30 40 -50 Q70 10 0 60 Z", "#FFB02E", 7) + p_("M0 50 Q-24 0 0 -30 Q20 10 0 50 Z", "#FFE066", 0), 160 + 160 * i, 1100 + 20 * math.sin(t * 8 + i), 1.2 + .1 * math.sin(t * 6 + i)) for i in range(5)] if t > a else None
        else:
            tai_nghe(c, 480, 860, 1.5 * nay((t - s1) / .35, 1.3), 4 * math.sin(t * 4)); mat_sang(c, 480, 960, .75, 0)
            tai_nghe(c, 480, 860, 1.5, 4 * math.sin(t * 4))
            for i in range(4): not_nhac(c, 150 + 220 * i, 560 + 90 * ((t * 1.3 + i * .25) % 1) * -1 + 90, .8, 10 * math.sin(t * 3 + i))
        nv(c, "G", 800, 1990, 460, t, "len_phai" if t < s1 else "gay_co", mat="soc" if t < s1 else "gian", nx=-1.2, bong=False); nv(c, "T", 180, 1990, 460, t, "xoe", mat="vui", nx=.9, ny=-1, bong=False)
    dan_nhan(c, t, .1, 480, 520, "NỢ LA LÀNG", mau=DO, co=96, den=s1); dan_nhan(c, t, s1, 480, 520, "ĐỜI: ĐANG NGHE NHẠC", mau="#5C6BC0", co=66); toi_goc(c, .4)

def S1(c, t):      # âm lượng dưới 60% và nghỉ tai
    a = luc(0, "âm"); b = luc(0, "sáu"); d = luc(0, "nghỉ"); e = luc(0, "mười"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "luc", "#DFF5B8", "#9AD64A", "#FFFFFF", a=60)
    with m.lop(1):
        q = nay((t - .1) / .3, 1.2); sv(c, r_(-400, -190, 800, 380, "#FFFFFF", 34), 480, 790, q)
        dan(c, chu_to("ÂM LƯỢNG", MUC, 44, 0), 480, 650, q); thanh_am(c, 480, 790, 620, .98 if t < b else .58 if t < b + .6 else .55, "#F0525A" if t < b else "#4FC16B", .6)
        if t > b: dan(c, chu_to("DƯỚI 60%", XANH, 60), 480, 900, nay((t - b) / .3, 1.6)); dan(c, dau_tich(), 760, 680, nay((t - b) / .3, 2.4))
        if t > d - .1:
            q2 = nay((t - d + .1) / .3, 1.2); sv(c, r_(-400, -190, 800, 380, "#FFFFFF", 34), 480, 1230, q2)
            sv(c, r_(-300, -30, 480, 60, "#5C6BC0", 20) + r_(190, -30, 110, 60, "#4FC16B", 20), 480, 1230, q2); dan(c, chu_to("1 GIỜ NGHE", KEM_, 34), 300, 1230, q2); dan(c, chu_to("NGHỈ 10'", KEM_, 34), 735, 1230, nay((t - e) / .3, 1.5) if t > e else 0)
            dan(c, chu_to("NGHỈ TAI", MUC, 44, 0), 480, 1120, q2)
    dan_nhan(c, t, .08, 480, 540, "NHẠC TO TRÙM TAI LÀ HẠI", mau=DO, co=62, den=b); dan_nhan(c, t, b - .05, 480, 540, "ÂM LƯỢNG DƯỚI 60%", mau=XANH, co=68, den=d); dan_nhan(c, t, d - .05, 480, 540, "NGHỈ TAI 10 PHÚT MỖI GIỜ", mau=XANH, co=56); toi_goc(c, .4)

def S2(c, t):      # lộ hàng trên đĩa nhạc
    k = luc(0, "tai") - .1; d = luc(0, "chống"); m = May(c, kf(t, (0, 1.0), (k, 1.0), (k + .4, 1.04, em), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "kim_cuong", "#E3D4FF", "#9F7AE8", "#FFFFFF", a=70)
    with m.lop(1):
        if t > k:
            q = nay((t - k) / .35, 1.3); ang = t * 120
            sv(c, c_(0, 0, 330, "#1B1B22", 10) + "".join(c_(0, 0, r, "none", 2) for r in (120, 160, 200, 240, 280)) + c_(0, 0, 90, "#E8573D", 8) + c_(0, 0, 12, "#FFFFFF", 0) + p_("M-200 -200 Q-140 -250 -60 -270", s="#FFFFFF55", v=10), 480, 1080, 1.0 * q, ang)
            tam_hinh(c, "shop", 480, 1050, 520 * q)
        for i in range(4): not_nhac(c, 140 + 230 * i, 560 + 60 * math.sin(t * 3 + i), .7 * (1 if t > k else 0), 12 * math.sin(t * 2 + i))
    dan_nhan(c, t, .1, 480, 520, "NGHE RÕ KHỎI VẶN TO", mau="#5C6BC0", co=62, den=k + .3); dan_nhan(c, t, k + .3, 480, 520, "TAI NGHE CHỤP TAI", mau=DO, co=80, den=d); dan_nhan(c, t, d - .05, 480, 520, "CHỐNG ỒN", mau=XANH, co=100); toi_goc(c, .4)

def S3(c, t):      # ba ưu điểm: ba dải màu trượt vào
    a = luc(0, "Chụp"); b = luc(0, "gập"); d = luc(0, "mic"); m = May(c, kf(t, (0, 1.04), (.25, 1.0), (9, 1.04, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "cham", "#FFFFFF", "#E8E8F0", "#FFFFFF", a=30)
    with m.lop(1):
        for i, (t0, col, ten, ve) in enumerate(((a, "#E8573D", "CHỤP KÍN CẢ TAI", 0), (b, "#2E8FD8", "GẬP GỌN BỎ TÚI", 1), (d, "#2FA37A", "CÓ MIC NGHE ĐIỆN THOẠI", 2))):
            if t > t0 - .1:
                u = em(min(1, (t - t0 + .1) / .35)); y = 720 + 270 * i; x = 480 + (1 if i % 2 else -1) * 1100 * (1 - u)
                sv(c, r_(-440, -120, 880, 240, col, 40), x, y, 1.0); sv(c, r_(-420, -100, 840, 200, "#FFFFFF22", 30, 0), x, y, 1.0, bong=False) if False else None
                dan(c, chu_to(ten, KEM_, 46), x + 80, y, 1.0)
                if ve == 0: tai_nghe(c, x - 330, y + 20, .42, 0)
                elif ve == 1: tai_nghe(c, x - 340, y + 20, .3, 0, .6); sv(c, p_("M-30 0 H30 M14 -16 L30 0 L14 16", s=KEM_, v=7), x - 250, y, 1.0, bong=False)
                else: sv(c, r_(-26, -60, 52, 90, "#23262E", 20) + p_("M-44 10 Q0 70 44 10 M0 60 V90", s=MUC, v=7), x - 330, y, 1.0)
    dan_nhan(c, t, .08, 480, 540, "BA ĐIỂM ĂN TIỀN", mau="#5C6BC0", co=84, den=a + .4); toi_goc(c, .4)

def S4(c, t):      # bốn thao tác
    a = luc(0, "Gập"); b = luc(0, "kết"); d = luc(0, "chụp"); e = luc(0, "chỉnh"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "o", "#FFE0D0", "#FFA68A", "#FFFFFF", a=70)
    with m.lop(1):
        mo = .5 + .5 * em(min(1, max(0, (t - a) / .5))); dyd = 0 if t < d else em(min(1, (t - d) / .6))
        tai_nghe(c, 480, 1000 - 220 * dyd, 1.1, 0, mo * (1 if t < d else 1 - .25 * dyd))
        mat_sang(c, 480, 1130, .8, 0) if t > d - .4 else None
        if t > d: tai_nghe(c, 480, 1000 - 220 * dyd + 160 * (1 - dyd), 1.1, 0, 1.0)
        if t > b:
            sv(c, r_(-60, -100, 120, 200, "#23262E", 24) + r_(-50, -88, 100, 176, "#8FB8FF", 14), 800, 1280, 1.0)
            for i in range(3): sv(c, p_(f"M{-60 - 34 * i} -50 Q{-84 - 40 * i} 0 {-60 - 34 * i} 50", s="#5C6BC0", v=9), 800 - 20, 1280, (.6 + .4 * ((t * 1.5 + i / 3) % 1)), bong=False)
        if t > e: thanh_am(c, 480, 1450, 600, .5, "#4FC16B", .6)
    dan_nhan(c, t, .08, 480, 540, "GẬP RA", "BƯỚC 1", mau=XANH, co=100, den=b); dan_nhan(c, t, b, 480, 540, "KẾT NỐI ĐIỆN THOẠI", "BƯỚC 2", mau=XANH, co=70, den=d); dan_nhan(c, t, d, 480, 540, "CHỤP LÊN TAI", "BƯỚC 3", mau=XANH, co=90, den=e); dan_nhan(c, t, e, 480, 540, "CHỈNH ÂM LƯỢNG VỪA PHẢI", "BƯỚC 4", mau=XANH, co=56); toi_goc(c, .4)

def S5(c, t):      # chống ồn không im hẳn
    a = luc(0, "Chống"); b = luc(1, "không"); d = luc(1, "ngoài"); e = luc(1, "xe"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.04, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "song", "#D8E0F0", "#8A9BC8", "#FFFFFF", a=70)
    with m.lop(1):
        q = nay((t - .08) / .3, 1.2); sv(c, r_(-400, -190, 800, 380, "#FFFFFF", 34), 480, 780, q)
        dan(c, chu_to("TIẾNG ỒN", MUC, 40, 0), 280, 650, q); thanh_am(c, 480, 740, 620, .95, "#F0525A")
        if t > a + .3: thanh_am(c, 480, 860, 620, .95 - .5 * em(min(1, (t - a - .3) / .6)), "#FFC53D"); dan(c, chu_to("BỚT ỒN", XANH, 44), 700, 650, nay((t - a - .3) / .3, 1.5))
        if t > b: dan(c, chu_to("KHÔNG IM HẲN", DO, 48), 480, 960, nay((t - b) / .3, 1.5)); dan(c, dau_tich(False), 780, 860, nay((t - b) / .3, 2.4))
        if t > d:
            sv(c, r_(-400, -190, 800, 380, "#FFFFFF", 34), 480, 1270, nay((t - d) / .3, 1.2))
            u = (t - d) / 3.0; xx = -200 + 800 * min(1, max(0, u)); sv(c, r_(-110, -50, 220, 90, "#E8573D", 24) + r_(-70, -86, 140, 50, "#FFB4A8", 16) + c_(-60, 46, 22, "#23262E", 6) + c_(60, 46, 22, "#23262E", 6), xx, 1300, 1.0)
            thanh_am(c, 480, 1170, 520, .35, "#4FC16B"); dan(c, chu_to("HẠ ÂM LƯỢNG", XANH, 44), 480, 1090, nay((t - d) / .3, 1.5))
            if t > e: dan(c, chu_to("BIM BIM", DO, 44), 640, 1220, nay((t - e) / .3, 1.7), 6)
    dan_nhan(c, t, .08, 480, 540, "CHỐNG ỒN LÀ BỚT ỒN", mau="#5C6BC0", co=70, den=d); dan_nhan(c, t, d - .05, 480, 540, "NGOÀI ĐƯỜNG: NGHE XE", mau=DO, co=62); toi_goc(c, .5)

def S6(c, t):
    canh_ket(c, t, lambda c, k: tam_hinh(c, "shop", 480, 1010, 420 + 30 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("NGHE NHẠC ÊM RU", "KHỎI GỌI BA LẦN"), "TAI NGHE Ở GIỎ HÀNG", nen_="hem", co1=70, co2=64)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, 1.79, "phet", .6), (0, 1, 0.72, "gion", .6), (1, 0, 1.01, "nem", .6), (1, 0, 3.25, "vai", .6), (2, 0, 0.8, "ly", .6), (3, 0, 1.72, "rac", .6), (5, 0, 2.12, "de", .6), (5, 0, 1.09, "ngay", .6), (5, 1, 0.57, "bong_no", .6), (5, 1, 3.19, "hit_ha", .6), (6, 1, 1.72, "giay", .6), (0, 0, .05, "coi", .7), (0, 0, "Cháy", "bich_nang", .9), (0, 1, "Nợ", "bop", .7), (0, 1, "nhạc", "ding", .8), (0, 1, ("cuoi", -.1), "giat_minh", .6),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "âm", "bop2", .8), (1, 0, "sáu", "bich", .9), (1, 0, "nghỉ", "tho_dai", .7), (1, 0, "mười", "ding", .8), (1, 0, ("cuoi", -.1), "lap_lanh", .8),
         (2, 0, .05, "trong_don", .7), (2, 0, "tai", "bich_nang", .9), (2, 0, "chống", "ding", .9), (2, 0, ("cuoi", -.1), "chum_choe", .6),
         (3, 0, .05, "vut_ngan", .7), (3, 0, "Chụp", "bop", .8), (3, 0, "gập", "vut", .8), (3, 0, "mic", "tach", .8), (3, 0, ("cuoi", -.1), "ding", .7),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "Gập", "vut", .8), (4, 0, "kết", "chit", .8), (4, 0, "chụp", "bop", .9), (4, 0, "chỉnh", "ding", .8), (4, 0, ("cuoi", -.1), "lap_lanh", .8),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "Chống", "bop2", .7), (5, 1, "không", "bich", .8), (5, 1, "ngoài", "bop", .7), (5, 1, "xe", "coi", .8), (5, 1, ("cuoi", -.1), "ding", .6),
         (6, 0, .03, "vo_tay", .7), (6, 0, "êm", "bung_tay2", .8), (6, 1, (0, -.12), "vut_cao", .8), (6, 1, "đứa", "bop", .7), (6, 1, "ba", "dam_dong_o", .7), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "cang", 1: "vui", 2: "bua", 3: "vui", 4: "vui", 5: "cang", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
