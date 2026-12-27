"""Pin dự phòng 30000mAh: vụ án một phần trăm pin."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .3, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .2, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("quet", -1), 3: ("chui", 540, 900), 4: ("quet", 1), 5: ("quet", -1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read()); exec(open("/home/user/loat/bo/phu.py", encoding="utf-8").read())
def bang_vang(c, y, rot, chu, t=0.0):
    sv(c, r_(-700, -44, 1400, 88, "#FFD84A", 0, 0) + "".join(p_(f"M{-700 + 120 * i} -44 l60 88", s="#23262E", v=26) for i in range(14)), 480, y, 1.0, rot, bong=False)
def kinh_lup(c, x, y, k=1.0, rot=0.0):
    sv(c, p_("M60 60 L190 190", s=MUC, v=40) + p_("M60 60 L190 190", s="#8A5A2E", v=26) + c_(0, 0, 90, "none", 12) + p_("M-50 -40 Q-30 -62 0 -66", s="#FFFFFF", v=9), x, y, k, rot)
def may_ngan(c, x, y, k=1.0, nong=False):
    sv(c, r_(-100, -170, 200, 340, "#3A3F4C", 36) + r_(-82, -150, 164, 190, "#1B1F2A", 14) + r_(-70, 70, 140, 48, "#F0525A", 14) + c_(0, 94, 10, "#FFFFFF", 0), x, y, k)

def S0(c, t):      # hiện trường
    a = luc(0, "nạn"); b = luc(0, "một"); s1 = luc(1, "Tui") - .05
    m = May(c, kf(t, (0, 1.08), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.1), (9, 1.12, em)), 480, 960)
    with m.lop(.45): hoa_nen(c, t, "soc", "#3A4F7A", "#1F2D4A", "#7EA0D8", a=60)
    with m.lop(1):
        bang_vang(c, 700, -6, ""); bang_vang(c, 1250, 5, "")
        sv(c, p_("M-150 -200 H150 V200 H-150 Z", s="#FFFFFF", v=7, them='stroke-dasharray="26 18"'), 480, 960, 1.0, 12, bong=False)
        dien_thoai(c, 480, 960, 1.15 * nay((t - .05) / .3, 1.3), 12, "khoc" if t < s1 else "sot")
        if t > b - .1: pin_icon(c, 480, 1180, .8 * nay((t - b + .1) / .3, 1.4), .04, "#F0525A"); dan(c, chu_to("1%", DO, 60), 640, 1120, nay((t - b) / .3, 1.6), 8)
        kinh_lup(c, 200 + 6 * math.sin(t * 2), 830, 1.2 * nay((t - a) / .3, 1.3) if t > a else 0, -10)
        nv(c, "G", 790, 1990, 480, t, "len_phai", mat="soc", nx=-1.2, bong=False); nv(c, "T", 170, 1990, 480, t, "xoe", mat="soc" if t < s1 else "gian", nx=.9, ny=-1, bong=False)
    dan_nhan(c, t, .1, 480, 520, "VỤ ÁN 1% PIN", mau=DO, co=96, den=s1); dan_nhan(c, t, s1, 480, 520, "NGHI PHẠM: ÔNG ĐỜI", mau="#5C6BC0", co=72); toi_goc(c, .4)

def S1(c, t):      # hậu quả hết pin
    a = luc(0, "bản"); b = luc(0, "thanh"); d = luc(0, "mất"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.06, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "luc", "#C9D3E0", "#8695AE", "#FFFFFF", a=60)
    with m.lop(1):
        for i, (t0, ten) in enumerate(((a, "KHÔNG BẢN ĐỒ"), (b, "KHÔNG THANH TOÁN"), (d, "MẤT TRÍ NHỚ"))):
            y = 800 + 250 * i; q = nay((t - t0 + .15) / .3, 1.3) if t > t0 - .15 else 0
            sv(c, r_(-400, -110, 800, 220, "#FFFFFF", 34), 480, y, q); dan(c, chu_to(ten, MUC, 48, 0), 560, y - 20, q)
            if q > 0:
                if i == 0: sv(c, r_(-70, -70, 140, 140, "#BDE6C8", 16) + p_("M-70 -10 L-20 20 L20 -30 L70 10", s="#7FB68F", v=8) + c_(0, -10, 22, DO, 6) + c_(0, -10, 8, "#FFFFFF", 0), 180, y, .8 * q)
                elif i == 1: sv(c, r_(-70, -70, 140, 140, "#FFFFFF", 12) + "".join(r_(-56 + 40 * (j % 3), -56 + 40 * (j // 3), 28, 28, MUC, 3, 0) for j in (0, 2, 4, 6, 8)), 180, y, .8 * q)
                else: sv(c, c_(0, 0, 60, "#FFE0C2", 7) + p_("M-34 -20 q10 -10 20 0 M14 -20 q10 -10 20 0", s=MUC, v=6) + p_("M-24 30 Q0 14 24 30", s=MUC, v=6), 180, y, .8 * q); dan(c, chu_to("???", DO, 40), 250, y - 70, q)
                dan(c, dau_tich(False), 730, y + 50, q * .7)
        if t > d + .4: nv(c, "T", 800, 1990, 360, t, "xoe", mat="soc", nx=-1, bong=False)
    dan_nhan(c, t, .08, 480, 540, "HẾT PIN GIỮA ĐƯỜNG", mau="#5C6BC0", co=72, den=9); toi_goc(c, .4)

def S2(c, t):      # mẹo đi bay
    a = luc(0, "bay"); b = luc(0, "xách"); d = luc(0, "sạc"); e = luc(0, "hỏi"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "kim_cuong", "#BFE6FF", "#5AA9E6", "#FFFFFF", a=70)
    with m.lop(1):
        px = -300 + 1500 * ((t * .35) % 1); may_bay(c, px, 700, .55, -4)
        tui_xach(c, 480, 1070, 1.0 * nay((t - b + .2) / .3, 1.2) if t > b - .2 else 0)
        if t > b - .1: pin_icon(c, 480, 1110, .4 * nay((t - b) / .3, 1.4), 1.0)
        if t > b: dan(c, chu_to("XÁCH TAY", KEM_, 48), 480, 1330, nay((t - b) / .3, 1.5)); dan(c, dau_tich(), 720, 900, nay((t - b - .2) / .3, 2.4))
        if t > d: sv(c, r_(-50, -40, 100, 80, "#F4F1EA", 14) + p_("M0 40 Q-60 90 -120 100", s=MUC, v=7), 190, 1000, nay((t - d) / .3, 1.5)); dan(c, dau_tich(False), 190, 1000, nay((t - d - .2) / .3, 2.4)); dan(c, chu_to("ĐỪNG SẠC", DO, 40), 190, 1110, nay((t - d) / .3, 1.4))
        if t > e: dan(c, chu_to("PIN LỚN: HỎI HÃNG", KEM_, 40), 640, 1480 - 120, nay((t - e) / .3, 1.4)); dan(c, chu_to("?", DO, 100), 800, 1020, nay((t - e) / .3, 1.8), 8)
    dan_nhan(c, t, .1, 480, 520, "MẸO ĐI BAY", mau="#2E8FD8", co=96, den=9); toi_goc(c, .4)

def S3(c, t):      # tang vật
    k = luc(0, "Cục") - .1; x1 = luc(0, "ba"); x2 = luc(0, "hai"); x3 = luc(0, "cáp"); m = May(c, kf(t, (0, 1.0), (k, 1.0), (k + .4, 1.04, em), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "cham", "#FFE08A", "#F0B53D", "#FFFFFF", a=70)
    with m.lop(1):
        y_, q = rot_nay(t, k, -900, .35)
        if t > k: tam_hinh(c, "shop", 480, 1010 + min(0, y_), 560, 0, 1.0, sx=1 - q * .3, sy=1 + q)
        if t > k + .5: dan(c, chu_to("TANG VẬT", DO, 64), 480, 1340, nay((t - k - .5) / .3, 1.8), -4)
        for tt, txt, x, y in ((x1, "30.000 mAh", 230, 1450), (x2, "SẠC NHANH 22,5W", 730, 1450), (x3, "CÁP GẮN SẴN", 480, 1550)):
            if t > tt: dan(c, chu_to(txt, MUC, 52, 0), x, y, nay((t - tt) / .3, 1.6)); vong_song(c, t, tt, 480, 1010, 40, DO) if False else None
    dan_nhan(c, t, .1, 480, 520, "TÌM RA TANG VẬT", mau="#5C6BC0", co=76, den=k + .6); dan_nhan(c, t, k + .6, 480, 520, "PIN DỰ PHÒNG", mau=DO, co=96); toi_goc(c, .4)

def S4(c, t):      # ba bước
    a = luc(0, "Cắm") - .05; b = luc(0, "bấm") - .05; d = luc(0, "đi") - .05; m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "o", "#D4F5E0", "#7ED9A6", "#FFFFFF", a=70)
    with m.lop(1):
        pct = .01 + .99 * em(min(1, max(0, (t - b) / 1.8)))
        sv(c, r_(-100, -180, 200, 360, "#23262E", 36) + r_(-86, -166, 172, 332, "#8FB8FF", 22), 260, 1000, 1.2); pin_icon(c, 260, 1000, .55, pct, None, .85)
        may_ngan(c, 700, 1000, 1.1)
        u = em(min(1, max(0, (t - a) / .5)))
        if u > 0: sv(c, p_(f"M-70 0 Q-20 {240 * u:.0f} {-300 * u + 70:.0f} 20", s=MUC, v=16) + p_(f"M-70 0 Q-20 {240 * u:.0f} {-300 * u + 70:.0f} 20", s="#F4F1EA", v=8), 650, 1030, 1.0, bong=False)
        if t > b: dan(c, chu_to(f"{int(pct * 100)}%", KEM_, 60), 260, 1230, nay((t - b) / .3, 1.4)); sv(c, c_(0, 0, 28, "#FFD84A", 0), 700, 1095, 1.0 + .3 * math.sin(t * 12), bong=False)
        if t > d: nv(c, "T", 480, 1990, 430, t, "len_phai", mat="vui", nx=.6, bong=False); dan(c, dau_tich(), 740, 760, nay((t - d) / .3, 2.4))
    dan_nhan(c, t, .08, 480, 540, "CẮM DÂY VÔ ĐIỆN THOẠI", "BƯỚC 1", mau=XANH, co=62, den=b); dan_nhan(c, t, b, 480, 540, "BẤM NÚT NGUỒN", "BƯỚC 2", mau=XANH, co=82, den=d); dan_nhan(c, t, d, 480, 540, "ĐI TIẾP, KHỎI CHỜ Ổ ĐIỆN", "BƯỚC 3", mau=XANH, co=58); toi_goc(c, .4)

def S5(c, t):      # số ghi và thực tế
    a = luc(0, "chục"); b = luc(1, "dung"); d = luc(1, "thực"); e = luc(1, "nặng"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.04, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "song", "#FFD9D0", "#F29A86", "#FFFFFF", a=70)
    with m.lop(1):
        q = nay((t - .08) / .3, 1.2); sv(c, r_(-400, -150, 800, 300, "#FFFFFF", 34), 480, 760, q)
        dan(c, chu_to("GHI TRÊN VỎ", MUC, 40, 0), 280, 690, q); pin_icon(c, 520, 790, 1.0 * q, 1.0, "#4FC16B", 2.1)
        if t > d - .1:
            q2 = nay((t - d + .1) / .3, 1.2); sv(c, r_(-400, -150, 800, 300, "#FFFFFF", 34), 480, 1130, q2)
            dan(c, chu_to("SẠC THẬT", MUC, 40, 0), 280, 1060, q2); pin_icon(c, 520, 1160, 1.0 * q2, .68, "#FFC53D", 2.1); dan(c, chu_to("ÍT HƠN", DO, 46), 700, 1060, nay((t - d) / .3, 1.6), 6)
        if t > e: sv(c, p_("M-150 0 H150", s=MUC, v=18) + r_(-190, -70, 80, 140, "#3A3F4C", 16) + r_(110, -70, 80, 140, "#3A3F4C", 16), 480, 1380, nay((t - e) / .3, 1.5) * .9); dan(c, chu_to("NẶNG", DO, 56), 480, 1470, nay((t - e) / .3, 1.6))
        nv(c, "T", 130, 1990, 300, t, "xoe", mat="soc", nx=.9, ny=-1, bong=False) if False else None
    dan_nhan(c, t, .08, 480, 540, "SẠC CẢ CHỤC LẦN?", mau="#5C6BC0", co=72, den=b); dan_nhan(c, t, b - .05, 480, 540, "THỰC TẾ ÍT HƠN SỐ GHI", mau=DO, co=56); toi_goc(c, .5)

def S6(c, t):
    canh_ket(c, t, lambda c, k: tam_hinh(c, "shop", 480, 1010, 420 + 30 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("PIN ĐẦY", "KHỎI SỢ 1%"), "PIN DỰ PHÒNG Ở GIỎ HÀNG", nen_="hem", co1=84, co2=64)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, 2.13, "phet", .6), (1, 0, 2.98, "gion", .6), (2, 0, 3.92, "chum_choe", .6), (3, 0, 1.39, "nem", .6), (3, 0, 3.0, "vai", .6), (4, 0, 2.83, "ly", .6), (5, 0, 1.36, "rac", .6), (5, 1, 1.5, "de", .6), (5, 1, 0.75, "ngay", .6), (5, 1, 2.24, "bong_no", .6), (5, 1, 3.92, "hit_ha", .6), (6, 0, 0.91, "giay", .6), (6, 1, 1.96, "vit", .6), (0, 0, .05, "chuong_ban", .7), (0, 0, "nạn", "bich", .8), (0, 0, "một", "ken_buon", .8), (0, 1, "Tui", "giat_minh", .7), (0, 1, "tự", "bop", .7), (0, 1, ("cuoi", -.1), "tat_giay", .7),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "bản", "bop2", .8), (1, 0, "thanh", "bop", .8), (1, 0, "mất", "ding", .7), (1, 0, "trí", "ken_buon", .6),
         (2, 0, .05, "vut", .7), (2, 0, "bay", "vut_cao", .7), (2, 0, "xách", "bop", .8), (2, 0, "sạc", "bich", .8), (2, 0, "hỏi", "ding", .8), (2, 0, ("cuoi", -.1), "tach", .7),
         (3, 0, .05, "trong_don", .7), (3, 0, "Cục", "bich_nang", .9), (3, 0, "ba", "bop2", .8), (3, 0, "hai", "ding", .8), (3, 0, "cáp", "chit", .8), (3, 0, ("cuoi", -.1), "lap_lanh", .8),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "Cắm", "chit", .9), (4, 0, "bấm", "bop", .9), (4, 0, "đi", "vut", .8), (4, 0, ("cuoi", -.1), "ding", .8),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "chục", "bop2", .7), (5, 1, "Không", "bich", .8), (5, 1, "thực", "ken_buon", .7), (5, 1, "nặng", "bich_nang", .8), (5, 1, ("cuoi", -.1), "ding", .6),
         (6, 0, .03, "vo_tay", .7), (6, 0, "Giờ", "bung_tay2", .8), (6, 1, (0, -.12), "vut_cao", .8), (6, 1, "đứa", "bop", .7), (6, 1, "yếu", "dam_dong_o", .7), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "cang", 1: "cang", 2: "vui", 3: "bua", 4: "vui", 5: "cang", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
