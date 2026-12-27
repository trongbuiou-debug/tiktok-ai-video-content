"""Bàn chải chải kẽ răng niềng: Nợ lấy kính lúp tìm kho báu trong răng Đời."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .25, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .2, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("quet", -1), 3: ("chui", 480, 900), 4: ("quet", 1), 5: ("quet", -1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
BR = ("#E4574F", "#4FA3E0", "#3FB36B", "#F3B63A")
def rang_hang(rau=0.0, com=0.0, gi=0.0):
    b = c_(0, 0, 230, "#F7A8B0", 0) + "".join(r_(x - 40, -96, 80, 150, "#FFFFFF", 28, 6) + r_(x - 15, -48, 30, 30, "#9DB0C4", 5) + c_(x, -33, 7, BR[i % 4], 0) for i, x in enumerate(range(-160, 161, 80))) + p_("M-215 -33 H215", s="#6C7A8A", v=6)
    if rau > 0: b += p_("M-120 110 Q-80 40 -40 90 Q-70 150 -120 110 Z", "#4FBF5A", 6, them=f'opacity="{min(1,rau)}"')
    if com > 0: b += "".join(c_(x, y, 15, "#FFFFFF", 5, 8) for x, y in ((40, 90), (70, 120), (95, 80))).replace('stroke-width="5"', 'stroke-width="5" opacity="%s"' % min(1, com))
    if gi > 0: b += c_(-20, 0, 32, "#8B5E3C", 6) + p_("M-34 -8 Q-34 -22 -20 -22 Q-6 -22 -6 -8 Q-6 2 -20 6", s="#FFFFFF", v=5)
    return b
def kinh_lup(c, x, y, k, rau, com, gi):
    sv(c, p_("M150 150 L330 330", s="#8B5A2B", v=46) + p_("M150 150 L330 330", s="#C9893C", v=30) + c_(0, 0, 250, "#F7A8B0", 0), x, y, k)
    sv(c, rang_hang(rau, com, gi) + c_(0, 0, 250, "none", 24).replace('stroke="#', 'stroke="#').replace(MUC, "#B9833A"), x, y, k, bong=False)
def chai(c, x, y, k=1.0, rot=0.0, mau="#4FA3E0", dai=520):
    sv(c, r_(-20, -dai, 40, dai - 40, mau, 18) + r_(-34, -70, 68, 84, "#FFFFFF", 16) + "".join(p_(f"M{-24+12*i} 14 v22", s="#FFFFFF", v=9) for i in range(5)), x, y, k, rot)
def pt(ix, iy, x, y, rong, w=1500, h=1500): return x + (ix - w / 2) * rong / w, y + (iy - h / 2) * rong / w

def S0(c, t):      # kính lúp tìm kho báu
    r = luc(0, "rau"); cm = luc(0, "cơm"); g = luc(0, "gì"); s1 = luc(1, 0) - .05
    m = May(c, kf(t, (0, 1.08), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.1), (9, 1.14, em)), 480, 960); nen(c, m, "phong", 1500, 8)
    with m.lop(1):
        kinh_lup(c, 430, 830, 1.25 * nay((t - .05) / .3, 1.3), em((t - r) / .3) if t > r else 0, em((t - cm) / .3) if t > cm else 0, em((t - g) / .3) if t > g else 0)
        nv(c, "T", 260, 1990, 860, t, "la_lang", mat="cuoi" if t > s1 else "soc", nx=.9, ny=-1, bong=False); nv(c, "G", 810, 1990, 790, t, "chi_trai", mat="vui", nx=-1.3, bong=False)
    dan_nhan(c, t, .12, 480, 540, "KHO BÁU TRONG RĂNG", mau=DO, co=80, den=s1); dan_nhan(c, t, s1, 480, 540, "CƠM TẤM Ở LẠI", mau="#5C6BC0", co=84); dan(c, chu_to("Hình minh họa", KEM_, 34), 480, 1130, nay((t - .4) / .3, 1.3)); toi_goc(c, .5)

def S1(c, t):      # mắc cài với dây, bàn chải thường khó chui
    a = luc(0, "mắc"); b = luc(0, "dây"); d = luc(0, "kẹt"); e = luc(0, "thường"); m = May(c, kf(t, (0, 1.1), (.25, 1.0), (e, 1.02, em), (e + .2, 1.08), (9, 1.12, em)), 480, 980)
    with m.lop(.45): nen_mau(c, t, "#E8F3FF", "#9CC4EE", 0, 480, 900)
    with m.lop(1):
        hang(c, "niengcrop", 480, 960, 820, 0)
        for t0, (ix, iy, rx, ry, mau) in ((a, (250, 250, 230, 90, DO)), (b, (400, 262, 170, 50, VANG)), (d, (330, 330, 100, 90, DO))):
            p = pt(ix, iy, 480, 960, 820, 640, 616); vong_song(c, t, t0 + .05, p[0], p[1], rx * 820 / 640, mau, 18, .6, ry=ry * 820 / 640)
        if t > e: chai(c, 330, 1400, 1.0, -90, "#7AA6C8", 520); sv(c, r_(-230, -70, 120, 140, "#FFFFFF", 24), 500, 1400, 1.0); dan(c, dau_tich(False), 700, 1380, 1.2 * nay((t - e - .2) / .3, 2.4))
    dan_nhan(c, t, a - .05, 480, 540, "MẮC CÀI VỚI DÂY", mau=DO, co=84, den=d); dan_nhan(c, t, d - .05, 480, 540, "THỨC ĂN KẸT DỄ", mau="#8B5E3C", co=88, den=e); dan_nhan(c, t, e - .05, 480, 540, "BÀN CHẢI THƯỜNG KHÓ CHUI", mau=DO, co=56); toi_goc(c, .5)

def S2(c, t):      # nghiêng 45 độ, sát viền nướu
    a = luc(0, "nghiêng") - .05; b = luc(0, "chải") - .05; d = luc(0, "nhẹ") - .05; m = May(c, kf(t, (0, 1.1), (.25, 1.0), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): nen_mau(c, t, "#E4F6F0", "#8FD3A6", 0, 480, 900)
    with m.lop(1):
        sv(c, r_(-420, 40, 840, 270, "#F2848E", 50) + r_(-150, -250, 300, 330, "#FFFFFF", 80) + p_("M-150 40 Q0 70 150 40", s="#C9535E", v=8), 440, 1160, 1.25)
        q = 45 * em((t - a) / .5) if t > a else 0; w = 3 * math.sin(t * 14) if t > b else 0
        chai(c, 640, 1190 + w, 1.25, q + w, "#4FA3E0", 330)
        if t > a + .4: sv(c, p_("M0 -130 A130 130 0 0 1 92 -92", s=DO, v=16) + p_("M0 -130 V-200", s=DO, v=8), 640, 1190, 1.25); dan(c, chu_to("45°", DO, 86), 560, 800, nay((t - a - .5) / .3, 1.6))
        if t > d: lap_lanh(c, t, ((250, 800, 1.4), (720, 760, 1.1), (330, 1300, 1.2), (700, 1260, 1.0)))
    dan_nhan(c, t, a, 480, 540, "NGHIÊNG 45 ĐỘ", "SÁT VIỀN NƯỚU", mau=XANH, co=88, den=b); dan_nhan(c, t, b, 480, 540, "CHẢI SAU MỖI BỮA ĂN", mau=XANH, co=66, den=d); dan_nhan(c, t, d, 480, 540, "NHẸ TAY THÔI", mau=XANH, co=96); toi_goc(c, .4)

def S3(c, t):      # lộ hàng
    k = luc(0, "đầu"); v = luc(0, "cổ"); h = luc(0, "lông"); s_ = 760 / 800 * .93
    canh_buc(c, t, lambda c, y, q: tam_hinh(c, "shop", 480, 905 + y, 760, 0, 1.0, sx=1 - q * .4, sy=1 + q), k, "#E0F2FF", "#8EC3EE", buc("#4FA3E0", "#2F6FA8", 300))
    p1 = (480 + (405 - 400) * s_, 905 + (215 - 400) * s_); p2 = (480 + (585 - 400) * s_, 905 + (215 - 400) * s_); p3 = (480 + (690 - 400) * s_, 905 + (190 - 400) * s_)
    vong_song(c, t, k + .05, p1[0], p1[1], 90, DO, 20, .7); vong_song(c, t, v + .05, p2[0], p2[1], 90, VANG, 20, .7); vong_song(c, t, h + .05, p3[0], p3[1], 90, XANH, 20, .7)
    dan_nhan(c, t, .35, 480, 520, "ĐẦU NHỎ", mau=DO, co=104, den=v); dan_nhan(c, t, v, 480, 520, "CỔ NGHIÊNG", mau="#5C6BC0", co=94, den=h); dan_nhan(c, t, h, 480, 520, "LÔNG MỀM", mau=XANH, co=100); toi_goc(c, .4)

def S4(c, t):      # đưa sát mắc cài, quét lên, quét xuống
    b, d = luc(0, "lên") - .1, luc(0, "xuống") - .1; m = May(c, kf(t, (0, 1.1), (.25, 1.0), (d, 1.02, em), (d + .2, 1.07), (9, 1.1, em)), 480, 1000)
    with m.lop(.45): nen_mau(c, t, "#FFF6E4", "#F3D9A8", 0, 480, 900)
    with m.lop(1):
        hang(c, "niengcrop", 480, 980, 820, 0)
        if t < b: mui_ten(c, 300, 1290, 300, 1180, VANG, 24)
        elif t < d: mui_ten(c, 400, 1170, 400, 880, XANH, 28)
        else: mui_ten(c, 580, 880, 580, 1170, DO, 28)
        lap_lanh(c, t, ((250, 700, 1.2), (730, 760, 1.0)))
    dan_nhan(c, t, .08, 480, 540, "ĐƯA SÁT MẮC CÀI", "BƯỚC 1", mau=XANH, co=80, den=b); dan_nhan(c, t, b, 480, 540, "QUÉT LÊN", "BƯỚC 2", mau=XANH, co=96, den=d); dan_nhan(c, t, d, 480, 540, "QUÉT XUỐNG", "BƯỚC 3", mau=XANH, co=96); toi_goc(c, .4)

def S5(c, t):      # vẫn chải thường, vẫn khám đúng hẹn
    a = luc(1, "chải"); b = luc(1, "khám"); n = luc(1, "Không"); m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.05, em)), 480, 980)
    with m.lop(.45): nen_mau(c, t, "#E8F0FF", "#9CB6E8", 0, 480, 900)
    with m.lop(1):
        sv(c, r_(-170, -230, 340, 460, "#FFFFFF", 30), 270, 900, 1.15 * nay((t - .1) / .3, 1.3)); chai(c, 290, 1090, 1.1, 20, "#7AA6C8", 380); dan(c, chu_to("?" if t < n else "", KEM_, 170), 230, 760, 1.0)
        if t > a: dan(c, dau_tich(), 400, 700, 1.3 * nay((t - a) / .3, 2.4))
        if t > b: q = nay((t - b) / .3, 1.3); sv(c, r_(-170, -230, 340, 460, "#FFFFFF", 30) + r_(-170, -230, 340, 100, "#F0525A", 30), 690, 900, 1.15 * q); dan(c, chu_to("KHÁM", DO, 100), 690, 890, 1.1 * q); dan(c, chu_to("NIỀNG", KEM_, 66), 690, 1000, 1.1 * q); dan(c, chu_to("ĐÚNG HẸN", KEM_, 46), 690, 1090, 1.1 * q); dan(c, dau_tich(), 830, 700, 1.2 * nay((t - b - .3) / .3, 2.4))
        nv(c, "T", 240, 1990, 640, t, "gay_co", mat="nghi", nx=.8, ny=-1, bong=False); nv(c, "G", 800, 1990, 640, t, "chi_trai", mat="vui", nx=-1, bong=False)
    dan_nhan(c, t, .08, 480, 540, "KHỎI BÀN CHẢI THƯỜNG?", mau="#5C6BC0", co=66, den=a); dan_nhan(c, t, a - .05, 480, 540, "VẪN CHẢI THƯỜNG", mau=XANH, co=84, den=b); dan_nhan(c, t, b - .05, 480, 540, "VẪN KHÁM ĐÚNG HẸN", mau=DO, co=78); toi_goc(c, .5)

def S6(c, t):
    canh_ket(c, t, lambda c, k: tam_hinh(c, "shop", 480, 1010, 420 + 30 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("HẾT KHO BÁU", "RĂNG SẠCH BONG"), "NIỀNG KHÔNG KẸT RAU", nen_="hem", co1=84, co2=72)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, .05, "bung_tay", .7, -.3), (0, 0, "Nợ", "bop", .7), (0, 0, "kính", "chup", .7), (0, 0, "kho", "ding", .7), (0, 0, "rau", "nem", .8), (0, 0, "cơm", "chum_choe", .8), (0, 0, "gì", "ken_buon", .8), (0, 1, "Hôm", "cuoi_be", .7), (0, 1, "tấm", "bop2", .8), (0, 1, "khách", "tho_dai", .7),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "mắc", "bich", .8), (1, 0, "dây", "hit_ha", .7), (1, 0, "kẹt", "chit", .8), (1, 0, "thường", "phet", .8), (1, 0, "chui", "ken_buon", .7),
         (2, 0, .05, "vut", .7), (2, 0, "nghiêng", "vut_hoat_hinh", .8), (2, 0, "độ", "bong_bong", .7), (2, 0, "chải", "xuoc_dia", .8), (2, 0, "mỗi", "bop", .7), (2, 0, "nhẹ", "lap_lanh", .8),
         (3, 0, (0, -.12), "vut", .9), (3, 0, .34, "bich", .8), (3, 0, .38, "lap_lanh", .9), (3, 0, "đầu", "bop2", .8), (3, 0, "cổ", "bong_no", .8), (3, 0, "lông", "giay", .8), (3, 0, ("cuoi", -.1), "ding", .7),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "sát", "bop", .8), (4, 0, "quét", "vai", .8), (4, 0, "lên", "bop2", .8), (4, 0, "xuống", "vai2", .8), (4, 0, ("cuoi", -.1), "lap_lanh", .8),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "khỏi", "giat_minh", .7), (5, 0, "hả", "ken_buon", .8), (5, 1, "Không", "bich_nang", .8), (5, 1, "chải", "bop", .8), (5, 1, "khám", "ding", .8), (5, 1, "hẹn", "bop2", .7),
         (6, 0, .03, "vo_tay", .7), (6, 0, "Giờ", "gion", .7), (6, 0, "kho", "tien", .8), (6, 0, ("cuoi", -.1), "cuoi_khuc_khich", .7), (6, 1, (0, -.12), "vut_cao", .8), (6, 1, "đứa", "bop", .7), (6, 1, "niềng", "chuong_ban", .7), (6, 1, "kho", "dam_dong_o", .7), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "bua", 1: "cang", 2: "vui", 3: "vui", 4: "vui", 5: "bua", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
