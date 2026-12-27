"""Gậy selfie 3 chân: điện thoại kêu cứu vì bị kê hộp mì gói."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .3, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .2, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("chui", 540, 900), 3: ("quet", -1), 4: ("quet", 1), 5: ("quet", -1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read()); exec(open("/home/user/loat/bo/phu.py", encoding="utf-8").read())
def dien_thoai(c, x, y, k=1.0, rot=0.0, mat="sot"):
    mo = {"sot": p_("M-34 36 Q0 6 34 36", s=MUC, v=9), "vui": p_("M-34 20 Q0 58 34 20", s=MUC, v=9), "khoc": p_("M-30 40 Q0 10 30 40", s=MUC, v=9)}[mat]
    ex = c_(-34, -20, 14, "#FFFFFF", 6) + c_(34, -20, 14, "#FFFFFF", 6) + c_(-34, -18, 6, MUC, 0) + c_(34, -18, 6, MUC, 0)
    gi = c_(-70, -2, 9, "#7FD3F0", 2, 14) if mat in ("sot", "khoc") else ""
    sv(c, r_(-120, -210, 240, 420, "#23262E", 38) + r_(-104, -194, 208, 388, "#8FB8FF", 28) + c_(0, -176, 8, "#23262E", 0) + ex + mo + gi, x, y, k, rot)
def hop_mi(c, x, y, k=1.0, rot=0.0):
    sv(c, r_(-170, -90, 340, 180, "#F4A02D", 16) + r_(-170, -90, 340, 50, "#D8451F", 16) + c_(0, 20, 52, "#FFE9B0", 5) + p_("M-34 20 Q0 -4 34 20 Q0 44 -34 20", s=DO, v=6), x, y, k, rot)
def chan_ba(c, x, y, k=1.0, mo=1.0, dt=True, den=True, rot=0.0):
    b = "".join(p_(f"M0 0 L{dx*mo:.0f} 380", s=MUC, v=30) + p_(f"M0 0 L{dx*mo:.0f} 380", s="#3A3F4C", v=16) for dx in (-190, 0, 190)) if mo > 0 else ""
    b += r_(-13, -560, 26, 560, "#3A3F4C", 9) + r_(-70, -640, 140, 100, "#555B6C", 14)
    if dt: b += r_(-48, -820, 96, 190, "#23262E", 20) + r_(-40, -810, 80, 170, "#8FB8FF", 14)
    if den: b += r_(-90, -900, 180, 56, "#FFFFFF", 16) + (p_("M-70 -930 L-90 -980 M0 -940 V-1000 M70 -930 L90 -980", s="#FFD84A", v=10))
    sv(c, b, x, y, k, rot)
def bam_tu_xa(c, t, x, y, k=1.0):
    sv(c, r_(-40, -70, 80, 140, "#23262E", 24) + c_(0, -20, 20, DO, 5), x, y, k)
    for i in range(3): sv(c, p_(f"M{-60-30*i} -60 Q{-80-34*i} -20 {-60-30*i} 20", s="#5C6BC0", v=9), x - 60, y - 40, k * (.7 + .3 * ((t * 1.6 + i / 3) % 1)), bong=False)

def S0(c, t):      # điện thoại kêu cứu
    s1 = luc(1, 0) - .05; m = May(c, kf(t, (0, 1.08), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.1), (9, 1.14, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "tia", "#FF8FB1", "#FF5A7A", "#FFFFFF", a=60)
    with m.lop(1):
        hop_mi(c, 480, 1180, 1.5, 0); dien_thoai(c, 480 + 22 * math.sin(t * 7), 780 + 10 * math.sin(t * 5), 1.6 * nay((t - .05) / .3, 1.3), 8 * math.sin(t * 7), "sot" if t < s1 else "vui")
        nv(c, "T", 200, 1990, 560, t, "len_troi", mat="cuoi", nx=.9, ny=-1, bong=False); nv(c, "G", 800, 1990, 520, t, "tay_hong", mat="nghi", nx=-1.2, bong=False)
    dan_nhan(c, t, .12, 480, 540, "ĐIỆN THOẠI KÊU CỨU!", mau=DO, co=80, den=s1); dan_nhan(c, t, s1, 480, 540, "KÊ BẰNG HỘP MÌ GÓI", mau="#5C6BC0", co=72); toi_goc(c, .5)

def S1(c, t):      # mẹo: cao hơn mắt, quay mặt ra sáng
    a = luc(0, "cao"); b = luc(0, "quay"); d = luc(0, "ngược"); m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.06, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "luc", "#8EE3C2", "#26A889", "#FFFFFF", a=60)
    with m.lop(1):
        sv(c, r_(-400, -230, 800, 460, "#FFFFFF", 34), 480, 780, nay((t - .1) / .3, 1.2)); sv(c, p_("M-300 40 H300", s="#5C6BC0", v=7) + c_(-200, 40, 8, "#5C6BC0", 0), 480, 780, 1.0, bong=False)
        sv(c, c_(0, 0, 70, "#FFE0C2", 7) + c_(-24, 0, 8, MUC, 0) + c_(24, 0, 8, MUC, 0) + p_("M-26 32 Q0 46 26 32", s=MUC, v=6), 280, 820, 1.3)
        y = 700 + 0 * t if t > a else 900; dien_thoai(c, 640, y - 40 * em(min(1, (t - a) / .5)) if t > a else 900, .55, -10 if t > a else 0, "vui")
        if t > a: dan(c, dau_tich(), 790, 640, .9 * nay((t - a) / .3, 2.4))
        sv(c, r_(-400, -230, 800, 380, "#FFFFFF", 34), 480, 1230, nay((t - b + .1) / .3, 1.2) if t > b - .1 else 0)
        if t > b: sv(c, c_(0, 0, 60, "#FFD84A", 6) + "".join(p_(f"M{80*math.cos(i*.785):.0f} {80*math.sin(i*.785):.0f} L{110*math.cos(i*.785):.0f} {110*math.sin(i*.785):.0f}", s="#FFD84A", v=9) for i in range(8)), 620, 1190, 1.0, bong=False); sv(c, c_(0, 0, 66, "#FFE0C2", 7) + c_(-22, -4, 8, MUC, 0) + c_(22, -4, 8, MUC, 0) + p_("M-24 26 Q0 42 24 26", s=MUC, v=6), 340, 1230, 1.2); mui_ten(c, 540, 1200, 450, 1210, XANH, 14)
        if t > d: dan(c, dau_tich(False), 790, 1110, nay((t - d) / .3, 2.4))
    dan_nhan(c, t, a - .05, 480, 540, "CAO HƠN MẮT CHÚT", mau=XANH, co=78, den=b); dan_nhan(c, t, b - .05, 480, 540, "QUAY MẶT RA SÁNG", mau=XANH, co=78, den=d); dan_nhan(c, t, d - .05, 480, 540, "ĐỪNG NGƯỢC SÁNG", mau=DO, co=78); toi_goc(c, .4)

def S2(c, t):      # lộ hàng
    k = luc(0, "gậy"); v = luc(0, "cầm"); h = luc(0, "mét")
    canh_buc(c, t, lambda c, y, q: tam_hinh(c, "shop", 480, 905 + y, 700, 0, 1.0, sx=1 - q * .4, sy=1 + q), k, "#FFF1C9", "#F3B63A", buc("#5C6BC0", "#34408F", 300))
    vong_song(c, t, h + .05, 640, 700, 140, DO, 22, .7)
    dan_nhan(c, t, .35, 480, 520, "GẬY BA CHÂN", mau=DO, co=96, den=v); dan_nhan(c, t, v, 480, 520, "CẦM TAY HOẶC DỰNG BÀN", mau="#5C6BC0", co=64, den=h); dan_nhan(c, t, h, 480, 520, "CAO TỚI 1M7", mau=XANH, co=96); toi_goc(c, .4)

def S3(c, t):      # điều khiển từ xa, có đèn
    a = luc(0, "điều") - .05; b = luc(0, "đèn") - .05; m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.06, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "cham", "#9FD0FF", "#4D8FE6", "#FFFFFF", a=80)
    with m.lop(1):
        chan_ba(c, 480, 1480, .9, 1.0, True, t > b)
        if t > b: sv(c, c_(0, 0, 300, "#FFF6C8", 0) , 480, 560, 1.0, bong=False)
        if t > a: bam_tu_xa(c, t, 780, 1180, 1.3 * nay((t - a) / .3, 1.4)); dan(c, dau_tich(), 850, 1050, .9 * nay((t - a - .3) / .3, 2.4))
        if t > b: lap_lanh(c, t, ((380, 600, 1.4), (640, 620, 1.2), (480, 520, 1.0)))
    dan_nhan(c, t, .1, 480, 540, "BẤM CHỤP TỪ XA", mau=DO, co=80, den=b); dan_nhan(c, t, b, 480, 540, "GẮN SẴN ĐÈN", mau="#5C6BC0", co=94); toi_goc(c, .4)

def S4(c, t):      # mở chân, kẹp, bấm
    a = luc(0, "kẹp") - .05; b = luc(0, "bấm") - .05; m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.06, em)), 480, 1000)
    with m.lop(.45): hoa_nen(c, t, "soc", "#FFD27A", "#F29A2E", "#FFFFFF", a=50)
    with m.lop(1):
        mo = em(min(1, t / .8)); chan_ba(c, 480, 1500, .85, mo, t > a, t > a)
        if t > a and t < a + .5: dien_thoai(c, 480 + 300 * (1 - em((t - a) / .5)), 760, .35, 0, "vui")
        if t > b: bam_tu_xa(c, t, 780, 1250, 1.3); dan(c, dau_tich(), 780, 1120, nay((t - b) / .3, 2.4)); giay_mau(c, t, b + .2, 480, 700, 30)
    dan_nhan(c, t, .1, 480, 540, "MỞ BA CHÂN", "BƯỚC 1", mau=XANH, co=96, den=a); dan_nhan(c, t, a, 480, 540, "KẸP ĐIỆN THOẠI", "BƯỚC 2", mau=XANH, co=84, den=b); dan_nhan(c, t, b, 480, 540, "BẤM NÚT TỪ XA", "BƯỚC 3", mau=XANH, co=88); toi_goc(c, .4)

def S5(c, t):      # chỗ phẳng, tránh gió mạnh
    a = luc(1, "dựng") ; b = luc(1, "gió"); m = May(c, kf(t, (0, 1.06), (.25, 1.0), (9, 1.04, em)), 480, 980)
    with m.lop(.45): hoa_nen(c, t, "song", "#D8E8FF", "#8FB0E8", "#FFFFFF", a=70)
    with m.lop(1):
        sv(c, r_(-500, 0, 1000, 120, "#9C7A55", 14), 480, 1190, 1.0)
        chan_ba(c, 480, 1180, .55, 1.0, True, False, 0 if t < b else 16 * min(1, (t - b) / .6))
        if t > b: [sv(c, p_("M-80 0 H80", s="#FFFFFF", v=12), 140 + 40 * ((t * 3 + i * .4) % 1) * 6 - 80, 760 + 90 * i, 1.0, bong=False) for i in range(4)]; dan(c, dau_tich(False), 760, 700, nay((t - b) / .3, 2.4))
        if t > a: dan(c, dau_tich(), 250, 700, nay((t - a) / .3, 2.4))
        nv(c, "T", 240, 1990, 520, t, "gay_co", mat="nghi", nx=.8, ny=-1, bong=False); nv(c, "G", 800, 1990, 520, t, "chi_trai", mat="vui", nx=-1, bong=False)
    dan_nhan(c, t, .08, 480, 540, "CHÂN MỎNG, GIÓ THỔI?", mau="#5C6BC0", co=62, den=a); dan_nhan(c, t, a - .05, 480, 540, "DỰNG CHỖ PHẲNG", "TRÁNH GIÓ MẠNH", mau=XANH, co=84); toi_goc(c, .5)

def S6(c, t):
    canh_ket(c, t, lambda c, k: tam_hinh(c, "shop", 480, 1010, 420 + 30 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("HẾT TÉ RỒI", "ĐỨNG NHƯ NGƯỜI MẪU"), "QUAY VIDEO KHÔNG HỘP MÌ", nen_="hem", co1=84, co2=66)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(1, 0, 2.41, "chum_choe", .6), (2, 0, 3.23, "ly", .6), (4, 0, 3.05, "rac", .6), (5, 0, 1.54, "de", .6), (5, 1, 0.88, "bong_no", .6), (5, 1, 2.49, "hit_ha", .6), (6, 0, 1.31, "giay", .6), (6, 1, 2.16, "vit", .6), (0, 0, .05, "giat_minh", .7), (0, 0, "Cứu", "coi", .6), (0, 0, "hộp", "bop", .8), (0, 0, "té", "bich", .8), (0, 1, "Té", "ngay", .6), (0, 1, "chắc", "cuoi_be", .6),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "cao", "vut_hoat_hinh", .8), (1, 0, "mắt", "ding", .7), (1, 0, "quay", "xuoc_dia", .7), (1, 0, "sáng", "lap_lanh", .8), (1, 0, "ngược", "bich_nang", .7),
         (2, 0, .05, "trong_don", .7), (2, 0, "gậy", "bop2", .8), (2, 0, "ba", "chit", .8), (2, 0, "tay", "vai", .7), (2, 0, "mét", "ding", .8), (2, 0, ("cuoi", -.1), "lap_lanh", .8),
         (3, 0, .05, "vut", .7), (3, 0, "điều", "tach", .8), (3, 0, "chụp", "chup", .9), (3, 0, "đèn", "lap_lanh", .9), (3, 0, ("cuoi", -.1), "bop", .7),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "Mở", "bung_tay2", .8), (4, 0, "kẹp", "chit", .9), (4, 0, "bấm", "chup", .9), (4, 0, "cười", "cuoi_be", .7),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "gió", "phet", .8), (5, 1, "dựng", "bop", .8), (5, 1, "gió", "gion", .7), (5, 1, "đổ", "nem", .6), (5, 1, ("cuoi", -.1), "ding", .7),
         (6, 0, .03, "vo_tay", .7), (6, 0, "tui", "bung_tay", .7), (6, 1, (0, -.12), "vut_cao", .8), (6, 1, "đứa", "bop2", .7), (6, 1, "hộp", "dam_dong_o", .7), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "bua", 1: "vui", 2: "bua", 3: "vui", 4: "vui", 5: "cang", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
