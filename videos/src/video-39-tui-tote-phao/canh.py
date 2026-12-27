"""Túi tote phao: bác sĩ Nợ chẩn đoán vai Đời xệ."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .3, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .2, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("chui", 540, 900), 3: ("quet", -1), 4: ("quet", 1), 5: ("quet", -1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read()); exec(open("/home/user/loat/bo/phu.py", encoding="utf-8").read())
AO = "#4FA3E0"
def than_nguoi(c, x, y, k=1.0, nghieng=0.0, tui=None):
    """Thân trên nhìn từ phía sau: vai nghiêng theo góc, tui = 'ben' | 'cheo' | None."""
    sv(c, c_(0, -190, 70, "#FFE0C2", 7) + p_("M-70 -230 Q-70 -270 0 -270 Q70 -270 70 -230 Q40 -250 -70 -230 Z", "#2B2B33", 5) + p_("M-170 -120 Q-170 -140 -120 -140 H120 Q170 -140 170 -120 V230 H-170 Z", AO, 9) + p_("M0 -140 V230", s="#2F7FB5", v=6), x, y, k, nghieng, bong=False)
    if tui == "ben": sv(c, p_("M150 -130 Q190 0 150 80", s=MUC, v=10) + r_(110, 80, 150, 170, "#2B2B33", 28), x + 20 * k, y + 20 * k, k, nghieng * .5, bong=False)
    elif tui == "cheo": sv(c, p_("M-140 -140 L150 190", s=MUC, v=16) + p_("M-140 -140 L150 190", s="#E8D8B0", v=8) + r_(90, 140, 130, 150, "#2B2B33", 28), x, y, k, nghieng, bong=False)

def S0(c, t):      # chẩn đoán
    a = luc(0, "Bác"); n = luc(0, "nhà"); s1 = luc(1, "Tui") - .05; b1 = luc(1, "sách"); b2 = luc(1, "nước"); b3 = luc(1, "sạc")
    m = May(c, kf(t, (0, 1.08), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.1), (9, 1.12, em)), 480, 960)
    with m.lop(.45): hoa_nen(c, t, "cham", "#D5F3F0", "#6FD1C6", "#FFFFFF", a=70)
    with m.lop(1):
        sv(c, r_(-380, -250, 760, 500, "#FFFFFF", 30), 480, 860, nay((t - .05) / .3, 1.2)); dan(c, chu_to("PHIẾU KHÁM", MUC, 44, 0), 250, 660, nay((t - .1) / .3, 1.4))
        than_nguoi(c, 480, 900, .95 * nay((t - .1) / .3, 1.2), -8 if t > a + .3 else 0, "ben" if t > a + .3 else None)
        if t > a + .6: dan(c, chu_to("VAI TRÁI XỆ", DO, 56), 710, 740, nay((t - a - .6) / .3, 1.6), 6)
        if t > n: sv(c, r_(-120, -100, 240, 200, "#C98B57", 30) + p_("M-60 -100 V-150 Q-60 -180 0 -180 Q60 -180 60 -150 V-100", s=MUC, v=12), 480, 1330, nay((t - n) / .35, 1.4) * 1.3)
        for tt, x, ic in ((b1, 300, "sach"), (b2, 480, "nuoc"), (b3, 660, "sac")):
            if t > tt:
                q = nay((t - tt) / .3, 1.6); y = 0
                sv(c, r_(-40, -50, 80, 100, "#E8573D", 8) + p_("M-26 -30 H26 M-26 0 H26", s="#FFFFFF", v=6) if ic == "sach" else (r_(-26, -60, 52, 120, "#8ECBFF", 14) + r_(-14, -80, 28, 26, "#5C6BC0", 6) if ic == "nuoc" else r_(-36, -40, 72, 80, "#F4F1EA", 12) + p_("M0 40 Q40 80 60 70", s=MUC, v=8)), x_ := (300 if ic == "sach" else 480 if ic == "nuoc" else 660), 1190 - 20 * q, q, 10 * (q - 1))
        if t > n + .3: dan(c, chu_to("NHỒI CẢ NHÀ", DO, 48), 480, 1520, nay((t - n - .3) / .3, 1.5), -3)
    dan_nhan(c, t, .08, 480, 520, "BÁC SĨ NỢ CHẨN ĐOÁN", mau=DO, co=70, den=s1); dan_nhan(c, t, s1, 480, 520, "TÚI NHỒI CẢ NHÀ", mau="#5C6BC0", co=76); toi_goc(c, .4)

def S1(c, t):      # vai lệch, mỏi lưng
    a = luc(0, "vai"); b = luc(0, "thấp"); d = luc(0, "đổi"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "soc", "#FFE3C4", "#FFB878", "#FFFFFF", a=70)
    with m.lop(1):
        q = nay((t - .1) / .3, 1.2)
        sv(c, r_(-210, -330, 420, 720, "#FFFFFF", 34), 260, 960, q); sv(c, r_(-210, -330, 420, 720, "#FFFFFF", 34), 700, 960, q)
        than_nguoi(c, 260, 960, .8 * q, -9 if t > a - .5 else 0, "ben"); dan(c, dau_tich(False), 130, 700, nay((t - a) / .3, 2.4)) if t > a else None
        if t > a: dan(c, chu_to("VAI LỆCH", DO, 44), 260, 1330, nay((t - a) / .3, 1.5))
        if True: than_nguoi(c, 700, 960, .8 * nay((t - .2) / .3, 1.2), 0, "ben"); dan(c, dau_tich(), 820, 700, nay((t - d) / .3, 2.4)) if t > d else None
        if t > d: dan(c, chu_to("ĐỔI VAI", XANH, 44), 700, 1330, nay((t - d) / .3, 1.5))
        if t > b: sv(c, r_(-80, -30, 160, 60, "#8E96A3", 14) + p_("M-60 0 H60", s="#FFFFFF", v=6), 700, 1180, nay((t - b) / .3, 1.5)); mui_ten(c, 780, 1180, 780, 1120, XANH, 14); dan(c, chu_to("NẶNG: THẤP, SÁT LƯNG", KEM_, 30), 700, 1250, nay((t - b) / .3, 1.4))
    dan_nhan(c, t, .08, 480, 540, "TÚI NẶNG ĐEO MỘT BÊN", mau=DO, co=66, den=d); dan_nhan(c, t, d - .05, 480, 540, "ĐỔI VAI THƯỜNG XUYÊN", mau=XANH, co=62); toi_goc(c, .4)

def S2(c, t):      # túi phao phồng lên như bong bóng
    k = luc(0, "tote") - .1; v = luc(0, "vải"); d = luc(0, "dây"); m = May(c, kf(t, (0, 1.0), (k, 1.0), (k + .4, 1.04, em), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "song", "#FFE9F2", "#F4A5C5", "#FFFFFF", a=70)
    with m.lop(1):
        u = max(0, t - k); ph = 1 + .09 * math.sin(u * 7) * math.exp(-u * 1.2) if t > k else 0
        if t > k: tam_hinh(c, "shop", 480, 1030, 620 * em(min(1, u / .6)) * ph, 0, 1.0)
        for i in range(7):
            if t > k: x = 480 + 330 * math.cos(i * .9 + t); c.drawCircle(x, 1030 + 280 * math.sin(i * 1.7 + t * .8), (40 + 8 * i) * em(min(1, u / .6)), skia.Paint(AntiAlias=True, Color=_skc("#FFFFFF", 130)))
    dan_nhan(c, t, .1, 480, 520, "MUỐN ĐEO CHÉO CHO GỌN", mau="#5C6BC0", co=62, den=k + .3); dan_nhan(c, t, k + .3, 480, 520, "TÚI TOTE PHAO", mau=DO, co=96, den=d); dan_nhan(c, t, d - .05, 480, 520, "VẢI PHỒNG + DÂY ĐEO CHÉO", mau=XANH, co=58); toi_goc(c, .4)

def S3(c, t):      # bốn nơi dùng
    a = luc(0, "học"); b = luc(0, "gym"); d = luc(0, "làm"); e = luc(0, "biển"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "tia", "#FFF1A8", "#FFC53D", "#FFFFFF", a=70)
    with m.lop(1):
        for t0, x, y, ten, col in ((a, 280, 760, "ĐI HỌC", "#E8573D"), (b, 680, 760, "ĐI GYM", "#5C6BC0"), (d, 280, 1130, "ĐI LÀM", "#2FA37A"), (e, 680, 1130, "ĐI BIỂN", "#2E8FD8")):
            if t > t0 - .1:
                q = nay((t - t0 + .1) / .3, 1.3); sv(c, r_(-190, -170, 380, 340, "#FFFFFF", 34) + r_(-190, 60, 380, 110, col, 34), x, y, q); dan(c, chu_to(ten, KEM_, 50), x, y + 118, q)
                if ten == "ĐI HỌC": sv(c, r_(-60, -70, 120, 110, "#E8573D", 10) + p_("M-40 -40 H40 M-40 -10 H40", s="#FFFFFF", v=6), x, y - 30, q)
                elif ten == "ĐI GYM": sv(c, p_("M-70 0 H70", s=MUC, v=16) + r_(-100, -40, 34, 80, "#5C6BC0", 8) + r_(66, -40, 34, 80, "#5C6BC0", 8), x, y - 30, q)
                elif ten == "ĐI LÀM": sv(c, r_(-70, -50, 140, 100, "#8A5A2E", 14) + p_("M-24 -50 V-70 H24 V-50", s=MUC, v=9), x, y - 30, q)
                else: sv(c, c_(-30, -20, 36, "#FFC53D", 6) + p_("M-100 40 Q-60 10 -20 40 T60 40 T120 40", s="#2E8FD8", v=12), x, y - 30, q)
    dan_nhan(c, t, .08, 480, 540, "ĐA NĂNG: BỐN NƠI", mau="#2E8F5A", co=80, den=9); toi_goc(c, .4)

def S4(c, t):      # xếp đồ
    a = luc(0, "nặng"); b = luc(0, "nhẹ"); d = luc(0, "chéo"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "o", "#E3F5C8", "#9ED65A", "#FFFFFF", a=70)
    with m.lop(1):
        if t < d - .1:
            sv(c, r_(-190, -300, 380, 600, "#2B2B33", 50) + r_(-170, -280, 340, 560, "#F4F1EA", 40), 440, 960, nay((t - .05) / .3, 1.2)); sv(c, p_("M230 -280 V280", s=XANH, v=14), 440, 960, 1.0, bong=False); dan(c, chu_to("SÁT LƯNG", XANH, 34), 700, 960, nay((t - a) / .3, 1.4) if t > a else 0, 90)
            if t > a: u = em(min(1, (t - a) / .5)); sv(c, r_(-60, -70, 120, 140, "#8ECBFF", 18) + p_("M-30 -20 H30", s="#FFFFFF", v=6), 440 + 50, 1130 - 240 * (1 - u), 1.0 * u + .01); dan(c, chu_to("NẶNG", DO, 40), 440, 1300, nay((t - a) / .3, 1.5))
            if t > b: u = em(min(1, (t - b) / .5)); sv(c, r_(-100, -40, 200, 80, "#FFD84A", 30) + p_("M-60 0 Q0 -30 60 0", s=MUC, v=6), 440, 770 - 140 * (1 - u), 1.0 * u + .01); dan(c, chu_to("NHẸ", XANH, 40), 440, 640, nay((t - b) / .3, 1.5))
        else: than_nguoi(c, 480, 1000, .95 * nay((t - d + .1) / .3, 1.2), 0, "cheo"); dan(c, dau_tich(), 780, 720, nay((t - d) / .3, 2.4)) if t > d else None; dan(c, chu_to("VAI CÂN", XANH, 44), 480, 1380, nay((t - d) / .3, 1.5))
    dan_nhan(c, t, .08, 480, 540, "NẶNG Ở ĐÁY, SÁT LƯNG", "BƯỚC 1", mau=XANH, co=60, den=b); dan_nhan(c, t, b - .05, 480, 540, "NHẸ LÊN TRÊN", "BƯỚC 2", mau=XANH, co=84, den=d - .1); dan_nhan(c, t, d - .1, 480, 540, "ĐEO CHÉO CHO CÂN", "BƯỚC 3", mau=XANH, co=80); toi_goc(c, .4)

def S5(c, t):      # chống nước? không ghi rõ
    a = luc(0, "ướt"); b = luc(1, "Shop"); d = luc(1, "nilon"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.04, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "luc", "#C9DFF5", "#6FA3D8", "#FFFFFF", a=60)
    with m.lop(1):
        sv(c, r_(-170, -130, 340, 260, "#2B2B33", 50) + r_(-150, -110, 300, 220, "#F4F1EA", 40), 480, 820, 1.6 * nay((t - .1) / .3, 1.2))
        if t > a: [sv(c, p_("M0 -20 Q16 8 0 22 Q-16 8 0 -20 Z", "#8FD3F0", 5), 280 + 70 * i + 12 * math.sin(t * 3 + i), 600 + ((t * 1.1 + i * .27) % 1) * 380, 1.0, bong=False) for i in range(6)]
        if t > b: dan(c, chu_to("SHOP KHÔNG GHI RÕ", KEM_, 42), 480, 1080, nay((t - b) / .3, 1.5)); dan(c, chu_to("CHỐNG NƯỚC", DO, 56), 480, 1160, nay((t - b - .1) / .3, 1.5), -3)
        if t > d: sv(c, r_(-120, -80, 240, 200, "#EAF6FF", 30), 480, 1380, nay((t - d) / .3, 1.5)); sv(c, r_(-50, -60, 100, 120, "#23262E", 16) + r_(-42, -52, 84, 104, "#8FB8FF", 10), 480, 1380, nay((t - d) / .3, 1.5)); dan(c, chu_to("BỌC NILON", XANH, 42), 700, 1380, nay((t - d) / .3, 1.5), 6); dan(c, dau_tich(), 270, 1330, nay((t - d - .2) / .3, 2.4))
    dan_nhan(c, t, .08, 480, 520, "ĐI BIỂN BỊ ƯỚT?", mau="#5C6BC0", co=84, den=b); dan_nhan(c, t, b - .05, 480, 520, "ĐỒ SỢ ƯỚT: BỌC NILON", mau=XANH, co=60); toi_goc(c, .5)

def S6(c, t):
    canh_ket(c, t, lambda c, k: tam_hinh(c, "shop", 480, 1010, 420 + 30 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("VAI THẲNG NHƯ TĂM", "ĐEO CHÉO CHO CÂN"), "TÚI TOTE Ở GIỎ HÀNG", nen_="hem", co1=60, co2=60)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, 2.01, "phet", .6), (0, 0, 1.03, "chit", .6), (0, 0, 2.99, "nem", .6), (0, 1, 0.26, "vai", .6), (1, 0, 2.1, "ly", .6), (1, 0, 3.94, "rac", .6), (2, 0, 0.73, "de", .6), (4, 0, 1.59, "ngay", .6), (4, 0, 3.01, "bong_no", .6), (5, 1, 2.04, "hit_ha", .6), (5, 1, 1.02, "giay", .6), (5, 1, 3.06, "vit", .6), (6, 1, 1.78, "coi", .6), (0, 0, .05, "chuong_ban", .7), (0, 0, "Bác", "bop2", .8), (0, 0, "nhà", "bich_nang", .9), (0, 1, "sách", "bop", .8), (0, 1, "nước", "ding", .8), (0, 1, "sạc", "tach", .8), (0, 1, ("cuoi", -.1), "giat_minh", .6),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "vai", "bich", .8), (1, 0, "thấp", "bop", .8), (1, 0, "đổi", "vut", .8), (1, 0, ("cuoi", -.1), "ding", .7),
         (2, 0, .05, "trong_don", .7), (2, 0, "tote", "bich_nang", .9), (2, 0, "vải", "bong_bong", .8), (2, 0, "dây", "lap_lanh", .8), (2, 0, ("cuoi", -.1), "chum_choe", .6),
         (3, 0, .05, "vut_ngan", .7), (3, 0, "học", "bop2", .8), (3, 0, "gym", "bich", .8), (3, 0, "làm", "tach", .8), (3, 0, "biển", "ding", .8),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "nặng", "bich_nang", .9), (4, 0, "nhẹ", "bop", .8), (4, 0, "chéo", "vut", .8), (4, 0, ("cuoi", -.1), "ding", .8),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "ướt", "gion", .7), (5, 1, "Shop", "ken_buon", .7), (5, 1, "nilon", "ding", .8), (5, 1, ("cuoi", -.1), "bop2", .6),
         (6, 0, .03, "vo_tay", .7), (6, 0, "thẳng", "bung_tay2", .8), (6, 1, (0, -.12), "vut_cao", .8), (6, 1, "đứa", "bop", .7), (6, 1, "nhà", "dam_dong_o", .7), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "bua", 1: "cang", 2: "bua", 3: "vui", 4: "vui", 5: "cang", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
