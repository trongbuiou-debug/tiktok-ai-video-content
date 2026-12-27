"""Sữa rửa mặt: phiên tòa mặt Đời."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .3, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .2, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("quet", -1), 3: ("chui", 540, 900), 4: ("quet", 1), 5: ("quet", -1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read()); exec(open("/home/user/loat/bo/phu.py", encoding="utf-8").read())
def bong_bot(c, x, y, r, a=190):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=_skc("#FFFFFF", a))); c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color=_skc("#8FD3F0", 255)))
    c.drawCircle(x - r * .35, y - r * .35, r * .18, skia.Paint(AntiAlias=True, Color=_skc("#FFFFFF", 255)))
def bua_toa(c, x, y, k=1.0, rot=0.0):
    sv(c, r_(-30, -150, 60, 200, "#8A5A2E", 12) + r_(-110, -200, 220, 90, "#B5772F", 22), x, y, k, rot)

def S0(c, t):      # phiên tòa
    a = luc(0, "Phiên"); b = luc(0, "ngủ"); s1 = luc(1, "Oan") - .05; d = luc(1, "bóng"); m = May(c, kf(t, (0, 1.08), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.1), (9, 1.12, em)), 480, 960)
    with m.lop(.45): hoa_nen(c, t, "soc", "#8A5A2E", "#5F3A18", "#B5772F", a=60)
    with m.lop(1):
        sv(c, r_(-430, -50, 860, 200, "#6B4220", 20) + r_(-400, -30, 800, 24, "#8A5A2E", 8, 0), 480, 1120, nay((t - .05) / .3, 1.2))
        dy = 30 * math.sin(t * 28) if (a - .05 < t < a + .3) or (b - .05 < t < b + .25) else 0
        bua_toa(c, 740, 880 + dy, 1.2, -25 + (dy > 0) * 20)
        sv(c, p_("M-110 -90 V90 M110 -90 V90 M-110 -90 H110 M-80 -90 L-110 -20 H-50 Z M80 -90 L50 -20 H110 Z", s=MUC, v=10), 220, 840, nay((t - a) / .3, 1.4) if t > a else 0)
        if t > b: dan(c, chu_to("TỘI: NGỦ KHÔNG RỬA MẶT", KEM_, 36), 480, 1260, nay((t - b) / .3, 1.5), -3)
        if t > s1: mat_sang(c, 480, 1040, .55, 0); sv(c, c_(-40, -30, 22, "#FFFFFF", 0, 12) + c_(46, 20, 14, "#FFFFFF", 0, 8), 480, 1040 + 0, 1.0, bong=False)
        nv(c, "G", 790, 1990, 480, t, "len_phai", mat="gian", nx=-1.2, bong=False); nv(c, "T", 170, 1990, 480, t, "xoe", mat="soc", nx=.9, ny=-1, bong=False)
    dan_nhan(c, t, .1, 480, 520, "PHIÊN TÒA MẶT ĐỜI", mau="#8A5A2E", co=84, den=s1); dan_nhan(c, t, s1, 480, 520, "BỊ CÁO: OAN QUÁ!", mau=DO, co=84); toi_goc(c, .4)

def S1(c, t):      # bằng chứng và tần suất
    a = luc(0, "mồ"); b = luc(0, "dầu"); d = luc(0, "bụi"); e = luc(0, "hai"); f = luc(0, "sáng"); g = luc(0, "tối"); h = luc(0, "thêm"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "cham", "#FFE9B8", "#F5B64A", "#FFFFFF", a=65)
    with m.lop(1):
        if t < e: 
            mat_sang(c, 480, 920, 1.3, 0)
            if t > a: [sv(c, p_("M0 -22 Q16 6 0 22 Q-16 6 0 -22 Z", "#8FD3F0", 5), 360 + 100 * i, 760 + 40 * i % 80 + 60 * ((t - a) * .8 % 1), nay((t - a - .1 * i) / .3, 1.6), bong=False) for i in range(3)]; dan(c, chu_to("MỒ HÔI", "#8FD3F0", 44), 230, 700, nay((t - a) / .3, 1.5), -6)
            if t > b: sv(c, c_(-40, -20, 34, "#FFFFFF99".replace("99", ""), 0, 14) + c_(60, 40, 22, "#FFFFFF", 0, 10), 480, 920, 1.3 * nay((t - b) / .3, 1.4), bong=False); dan(c, chu_to("DẦU", "#F2C94C", 44), 740, 700, nay((t - b) / .3, 1.5), 6)
            if t > d: [sv(c, c_(0, 0, 8, "#8B5E3C", 0), 330 + 75 * i, 880 + 40 * (i % 3), nay((t - d - .05 * i) / .3, 1.6), bong=False) for i in range(6)]; dan(c, chu_to("BỤI", "#8B5E3C", 44), 480, 1300, nay((t - d) / .3, 1.5), -3)
        else:
            q = nay((t - e + .1) / .3, 1.3); sv(c, r_(-190, -170, 380, 340, "#FFFFFF", 34), 280, 780, q); sv(c, r_(-190, -170, 380, 340, "#FFFFFF", 34), 700, 780, q)
            dan(c, chu_to("RỬA 2 LẦN", MUC, 50, 0), 480, 1010, nay((t - e) / .3, 1.5))
            if t > f - .1: sv(c, c_(0, 0, 60, "#FFD84A", 8) + "".join(p_(f"M{80 * math.cos(i * .785):.0f} {80 * math.sin(i * .785):.0f} L{110 * math.cos(i * .785):.0f} {110 * math.sin(i * .785):.0f}", s="#FFD84A", v=10) for i in range(8)), 280, 760, nay((t - f + .1) / .3, 1.6), t * 15); dan(c, chu_to("SÁNG", MUC, 44, 0), 280, 870, nay((t - f) / .3, 1.5))
            if t > g - .1: sv(c, p_("M60 -80 A90 90 0 1 0 60 90 A70 70 0 1 1 60 -80 Z", "#FFD84A", 8), 700, 760, nay((t - g + .1) / .3, 1.6)); dan(c, chu_to("TỐI", MUC, 44, 0), 700, 870, nay((t - g) / .3, 1.5))
            if t > h - .1: q3 = nay((t - h + .1) / .3, 1.3); sv(c, r_(-400, -90, 800, 180, "#FFFFFF", 34), 480, 1250, q3); sv(c, p_("M0 -50 Q30 -10 0 40 Q-30 -10 0 -50 Z", "#8FD3F0", 6), 190, 1250, q3); dan(c, chu_to("+1 LẦN SAU KHI ĐỔ MỒ HÔI", MUC, 36, 0), 560, 1250, q3)
    dan_nhan(c, t, .08, 480, 540, "BẰNG CHỨNG: MẶT BẨN", mau=DO, co=70, den=e); dan_nhan(c, t, e - .05, 480, 540, "RỬA SÁNG, TỐI, SAU MỒ HÔI", mau=XANH, co=62); toi_goc(c, .4)

def S2(c, t):      # cách rửa
    a = luc(0, "ấm"); b = luc(0, "ngón"); d = luc(0, "chà"); e = luc(0, "thấm"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "luc", "#D5F3F0", "#6FD1C6", "#FFFFFF", a=60)
    with m.lop(1):
        mat_sang(c, 480, 940, 1.2, 0)
        if t < b: giot(c, t, 480, 560, 5, 300, "#9ED9F5") if False else [sv(c, p_("M0 -22 Q16 6 0 22 Q-16 6 0 -22 Z", "#F2A38A", 5), 330 + 80 * i, 640 + 300 * ((t * 1.1 + i * .2) % 1), 1.0, bong=False) for i in range(4)]
        if t > a: dan(c, chu_to("NƯỚC ẤM", "#F2A38A", 52), 480, 1300, nay((t - a) / .3, 1.6)) if t < b else None
        if t > b: [c.drawCircle(400 + 80 * i + 30 * math.sin(t * 6 + i), 960 + 30 * math.cos(t * 6 + i), 20, skia.Paint(AntiAlias=True, Color=_skc("#FFC38A", 200))) for i in range(3)]; dan(c, chu_to("ĐẦU NGÓN TAY", XANH, 48), 480, 1300, nay((t - b) / .3, 1.6)) if t < e else None
        if t > d: dan(c, dau_tich(False), 760, 780, nay((t - d) / .3, 2.4)); dan(c, chu_to("ĐỪNG CHÀ", DO, 52), 480, 1400, nay((t - d) / .3, 1.6), -3) if t < e else None
        if t > e: sv(c, r_(-120, -50, 240, 100, "#8FD3F0", 28) + p_("M-80 -10 H80", s="#FFFFFF", v=6), 480, 900 + 12 * math.sin(t * 10), nay((t - e) / .3, 1.5)); dan(c, chu_to("THẤM KHÔ, KHĂN MỀM", XANH, 44), 480, 1300, nay((t - e) / .3, 1.6)); dan(c, dau_tich(), 760, 780, nay((t - e) / .3, 2.4))
    dan_nhan(c, t, .08, 480, 540, "CÁCH RỬA ĐÚNG", mau="#2E8F5A", co=96, den=9); toi_goc(c, .4)

def S3(c, t):      # lộ hàng: bong bóng xà phòng vỡ
    k = luc(0, "Sữa") + .2; d = luc(0, "da"); m = May(c, kf(t, (0, 1.0), (k, 1.0), (k + .4, 1.04, em), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "kim_cuong", "#D4F1FF", "#6FB8F0", "#FFFFFF", a=70)
    with m.lop(1):
        tam_hinh(c, "shop", 480, 1030, 640 * nay((t - k + .1) / .35, 1.3)) if t > k - .1 else None
        for i in range(12):
            x = 130 + 70 * i; y = 760 + 180 * ((i * 7) % 5) / 2; r = 70 + 14 * (i % 3); tp = k + .05 * i
            if t < tp: bong_bot(c, x, y + 20 * math.sin(t * 3 + i), r * em(min(1, t / .5)) if t < .5 else r)
            elif t < tp + .15: bong_bot(c, x, y, r * (1 + 1.5 * (t - tp) / .15), int(190 * (1 - (t - tp) / .15)))
    dan_nhan(c, t, .1, 480, 520, "RỬA XONG NHỚ DÙNG", mau="#5C6BC0", co=70, den=k + .3); dan_nhan(c, t, k + .3, 480, 520, "SỮA RỬA MẶT", mau=DO, co=88, den=d); dan_nhan(c, t, d - .05, 480, 520, "DA THƯỜNG ĐẾN DA DẦU", mau=XANH, co=64); toi_goc(c, .4)

def S4(c, t):      # bốn thao tác
    a = luc(0, "ướt"); b = luc(0, "lượng"); d = luc(0, "xoa"); e = luc(0, "xả"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.05, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "o", "#E6F7D4", "#A6DB6E", "#FFFFFF", a=65)
    with m.lop(1):
        mat_sang(c, 480, 960, 1.2, 0)
        if t < b: [sv(c, p_("M0 -22 Q16 6 0 22 Q-16 6 0 -22 Z", "#8FD3F0", 5), 340 + 70 * i, 640 + 300 * ((t * 1.1 + i * .2) % 1), 1.0, bong=False) for i in range(5)]
        if b <= t < d: sv(c, c_(0, 0, 26, "#FFFFFF", 6, 18) + p_("M-26 -20 Q0 -50 26 -20", s="#8FD3F0", v=5), 480 + 140 * math.sin((t - b) * 3), 1280, nay((t - b) / .3, 1.6)); dan(c, chu_to("VỪA ĐỦ", KEM_, 44), 480, 1400, nay((t - b) / .3, 1.5))
        if d <= t < e: [bong_bot(c, 400 + 85 * i + 14 * math.sin(t * 6 + i), 960 + 40 * math.cos(t * 5 + i * 2), 40 + 8 * (i % 2), 210) for i in range(3)]
        if t >= e: [sv(c, p_("M0 -22 Q16 6 0 22 Q-16 6 0 -22 Z", "#8FD3F0", 5), 340 + 70 * i, 640 + 300 * (((t - e) * 1.1 + i * .2) % 1), 1.0, bong=False) for i in range(5)]; dan(c, dau_tich(), 780, 760, nay((t - e) / .3, 2.4))
    dan_nhan(c, t, .08, 480, 540, "LÀM ƯỚT MẶT", "BƯỚC 1", mau=XANH, co=88, den=b); dan_nhan(c, t, b, 480, 540, "LẤY LƯỢNG VỪA ĐỦ", "BƯỚC 2", mau=XANH, co=76, den=d); dan_nhan(c, t, d, 480, 540, "XOA NHẸ", "BƯỚC 3", mau=XANH, co=100, den=e); dan_nhan(c, t, e, 480, 540, "XẢ SẠCH", "BƯỚC 4", mau=XANH, co=100); toi_goc(c, .4)

def S5(c, t):      # chỉ làm sạch, mụn nặng đi khám
    a = luc(0, "mụn"); b = luc(1, "Không"); d = luc(1, "sạch"); e = luc(1, "khám"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.04, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "song", "#F6DCE6", "#E89BB8", "#FFFFFF", a=70)
    with m.lop(1):
        q = nay((t - .08) / .3, 1.2); sv(c, r_(-400, -160, 800, 320, "#FFFFFF", 34), 480, 780, q); mat_sang(c, 260, 780, .55 * q, 0)
        dan(c, chu_to("TRỊ MỤN", MUC, 56, 0), 640, 740, q)
        if t > b: dan(c, dau_tich(False), 760, 800, nay((t - b) / .3, 2.4))
        if t > d: q2 = nay((t - d) / .3, 1.2); sv(c, r_(-400, -120, 800, 240, "#FFFFFF", 34), 480, 1090, q2); dan(c, chu_to("CHỈ LÀM SẠCH", MUC, 56, 0), 560, 1090, q2); [sv(c, p_("M0 -20 L6 -6 L20 0 L6 6 L0 20 L-6 6 L-20 0 L-6 -6 Z", "#FFD84A", 4), 140 + 36 * i, 1060 + 30 * (i % 2), q2, t * 60, bong=False) for i in range(3)]
        if t > e: q3 = nay((t - e) / .3, 1.3); sv(c, r_(-400, -120, 800, 240, "#FFFFFF", 34), 480, 1400, q3); sv(c, c_(0, 0, 70, "#FFFFFF", 6) + p_("M-14 -44 H14 V-14 H44 V14 H14 V44 H-14 V14 H-44 V-14 H-14 Z", DO, 0), 190, 1400, q3); dan(c, chu_to("MỤN NẶNG, KÍCH ỨNG: KHÁM DA LIỄU", MUC, 30, 0), 580, 1400, q3)
    dan_nhan(c, t, .08, 480, 540, "RỬA MẶT KHỎI TRỊ MỤN?", mau="#5C6BC0", co=62, den=b); dan_nhan(c, t, b - .05, 480, 540, "KHÔNG ĐÂU, CHỈ LÀM SẠCH", mau=DO, co=60); toi_goc(c, .5)

def S6(c, t):
    canh_ket(c, t, lambda c, k: tam_hinh(c, "shop", 480, 1010, 420 + 30 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("CON XIN NHẬN ÁN", "MAI RỬA MẶT ĐÀNG HOÀNG"), "SỮA RỬA MẶT Ở GIỎ HÀNG", nen_="hem", co1=60, co2=50)

def giot(c, t, x, y0, n=5, rong=140, mau="#8FD3F0", toc=1.1):
    for i in range(n):
        u = (t * toc + i / n) % 1; sv(c, p_("M0 -22 Q16 6 0 22 Q-16 6 0 -22 Z", mau, 5), x - rong / 2 + rong * ((i * 37 % 10) / 10), y0 + 300 * u, 1.0, bong=False)
CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, 1.27, "phet", .6), (0, 1, 0.91, "nem", .6), (1, 0, 3.32, "ly", .6), (1, 0, 6.81, "rac", .6), (2, 0, 2.66, "de", .6), (5, 1, 0.73, "ngay", .6), (5, 1, 2.57, "bong_no", .6), (6, 0, 1.28, "hit_ha", .6), (6, 1, 1.93, "giay", .6), (0, 0, .05, "chuong_ban", .7), (0, 0, "Phiên", "bich_nang", .9), (0, 0, "ngủ", "bich_nang", .9), (0, 1, "Oan", "giat_minh", .8), (0, 1, "bóng", "ding", .8), (0, 1, ("cuoi", -.1), "chit", .6),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "mồ", "gion", .8), (1, 0, "dầu", "chit", .8), (1, 0, "bụi", "bop2", .8), (1, 0, "hai", "ding", .9), (1, 0, "sáng", "lap_lanh", .8), (1, 0, "tối", "bop", .8), (1, 0, "thêm", "gion", .8), (1, 0, ("cuoi", -.1), "tach", .7),
         (2, 0, .05, "vut_ngan", .7), (2, 0, "ấm", "gion", .8), (2, 0, "ngón", "bop", .8), (2, 0, "chà", "bich", .8), (2, 0, "thấm", "vai", .8), (2, 0, ("cuoi", -.1), "ding", .7),
         (3, 0, .05, "trong_don", .7), (3, 0, "Sữa", "bong_bong", .9), (3, 0, "da", "ding", .8), (3, 0, ("cuoi", -.1), "chum_choe", .6),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "ướt", "gion", .8), (4, 0, "lượng", "bop", .8), (4, 0, "xoa", "bong_bong", .8), (4, 0, "xả", "gion", .9), (4, 0, ("cuoi", -.1), "ding", .8),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "mụn", "bop2", .7), (5, 1, "Không", "bich", .8), (5, 1, "sạch", "lap_lanh", .8), (5, 1, "khám", "ding", .8), (5, 1, ("cuoi", -.1), "bop", .6),
         (6, 0, .03, "vo_tay", .7), (6, 0, "nhận", "bich_nang", .8), (6, 1, (0, -.12), "vut_cao", .8), (6, 1, "đứa", "bop", .7), (6, 1, "mưa", "gion", .7), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "bua", 1: "cang", 2: "vui", 3: "bua", 4: "vui", 5: "cang", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
