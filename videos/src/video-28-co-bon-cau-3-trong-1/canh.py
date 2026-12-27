"""Bộ cọ bồn cầu 3 trong 1: cái cọ cũ đi làm ba năm chưa nghỉ phép."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .2, (4, 1): .15, (4, "cuoi"): .2, (6, 1): .15, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("quet", -1), 3: ("chui", 480, 900), 4: ("quet", 1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
@lru_cache(None)
def gach(): return _mo(r_(0, 0, 1500, 1500, "#CDEBF0", 0, 0) + "".join(r_(x + 6, y + 6, 138, 138, ("#DDF4F7", "#D2EFF3", "#E6F8FA")[(x // 150 * 7 + y // 150 * 3) % 3], 8, 0) for x in range(0, 1500, 150) for y in range(0, 1500, 150)) + r_(0, 0, 1500, 26, "#7CCFC6", 0, 0), 1500, 1500, 5)
@lru_cache(None)
def san(): return _mo(r_(0, 0, 1600, 900, "#A9CBD3", 0, 0) + "".join(p_(f"M{800+i*90} 0 L{800+i*260} 900", s="#93B8C1", v=8) for i in range(-9, 10)) + "".join(p_(f"M0 {y} H1600", s="#93B8C1", v=8) for y in (60, 160, 320, 560)), 1600, 900, 5)
def phong_tam(c, m):                                               # phòng tắm lát gạch, kệ xà bông
    with m.lop(.55): dan(c, gach(), 540, 700, 1.25); dan(c, san(), 540, 1960, 1.1); sv(c, r_(0, 0, 230, 22, "#C98B57", 8) + r_(24, -92, 56, 92, "#FF8FA3", 14) + r_(38, -114, 28, 24, "#FFFFFF", 5) + r_(98, -70, 50, 70, "#FFC93C", 12) + r_(166, -50, 48, 50, "#8FD3A6", 16), 760, 900)
def co_cu(c, x, y, k=1.0, t=0.0, mat="met", bay=True):      # cái cọ cũ đi làm ba năm: mắt thâm, đeo thẻ nhân viên
    L = p_("M-14 -640 L0 -430 L14 -640", s="#F0525A", v=10) + r_(-40, -430, 80, 100, "#FFFFFF", 8) + r_(-26, -414, 52, 28, "#35B5AC", 4, 0) + p_("M-24 -370 H24 M-24 -350 H8", v=5) if bay else ""
    sv(c, r_(-18, -760, 36, 640, "#B9BEC9", 12) + r_(-26, -780, 52, 130, "#6B7285", 14) + L + c_(0, -90, 96, "#8B7A62", 7, 104) + p_("M-86 -150 l-34 -26 M-62 -196 l-18 -42 M62 -196 l18 -42 M86 -150 l34 -26 M0 -208 l4 -44 M-30 -204 l-8 -40 M30 -204 l8 -40", s="#6E5F4B", v=10) + c_(-34, -50, 14, "#5E4B34", 0) + c_(40, -118, 12, "#5E4B34", 0) + c_(-54, -130, 10, "#5E4B34", 0)
       + c_(-32, -100, 18, "#FFFFFF", 5) + c_(32, -100, 18, "#FFFFFF", 5) + c_(-28 + 3 * math.sin(t * 2), -92, 7, MUC, 0) + c_(36 + 3 * math.sin(t * 2), -92, 7, MUC, 0) + p_("M-52 -80 q20 18 40 0 M12 -80 q20 18 40 0", s="#6A4F7A", v=7) + p_("M-24 -44 q24 -14 48 0", v=8), x, y, k, 2 * math.sin(t * 1.5))
def mui_ben(c, x, y, k, t):                               # mùi bay lên
    for i in range(3): sv(c, p_(f"M0 0 q{30*math.sin(t*3+i):.0f} -50 0 -100 q{-30*math.sin(t*3+i):.0f} -50 0 -100", s="#8FBF4A", v=14), x + 70 * (i - 1), y - 20 * (i % 2), k, bong=False)
def mic(c, x, y, k=1.0, rot=0.0): sv(c, r_(-16, -20, 32, 130, "#4A4F6A", 10) + c_(0, -50, 38, "#9AA3B8", 7) + p_("M-36 -50 H36 M0 -88 V-12", s="#6A7288", v=5), x, y, k, rot)
def xit(c, x, y, k=1.0, rot=0.0): sv(c, r_(-50, -10, 100, 190, "#5BC0DE", 16) + r_(-34, -60, 100, 56, "#F0525A", 12) + r_(-14, -90, 30, 34, "#C9CDD6", 8), x, y, k, rot)
def mu_xit(c, t, x, y, n=9):                              # hơi xịt tản ra
    for i in range(n): u = (t * 2.2 + i / n) % 1; a = -.5 + i * .12; c.drawCircle(x - 340 * u * math.cos(a), y + 220 * u * math.sin(a * 1.4) * .5 - 30 * u, 12 + 34 * u, skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, int(200 * (1 - u))), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6)))

def S0(c, t):      # phóng viên hiện trường
    s1 = luc(1, 0) - .05; m = May(c, kf(t, (0, 1.12), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.12), (9, 1.16, em)), kf(t, (0, 540), (s1, 540), (s1 + .2, 600)), 960); phong_tam(c, m)
    with m.lop(1):
        J = nv(c, "G", 250, 1990, 1100, t, "len_phai", mat="vui", nx=1.0, ny=-.2, bong=False); X, Y = J["tay"][1]; mic(c, X + 6, Y - 40, 1.0, 8)
        co_cu(c, 585, 1500, 1.3, t, "met"); nv(c, "T", 850, 1990, 820, t, "tay_hong", mat="buon" if False else "nghi", nx=-1.2, bong=False)
    dan_nhan(c, t, .1, 480, 540, "TIN NÓNG: ĐI LÀM 3 NĂM", mau=DO, co=70, den=s1); dan_nhan(c, t, s1, 480, 540, "CÓ ĐÒI LƯƠNG ĐÂU!", mau="#5C6BC0", co=84); toi_goc(c, .5)

def S1(c, t):      # lông xơ, ố, mùi
    a = luc(0, "xơ"); b = luc(0, "ố"); d = luc(0, "mùi"); m = May(c, kf(t, (0, 1.1), (.25, 1.0), (9, 1.1, em)), 480, 1000)
    with m.lop(.45): nen_mau(c, t, "#EEF2E2", "#BFD3A0", 0, 480, 900)
    with m.lop(1):
        co_cu(c, 480, 1500, 2.2, t, "met", bay=False)
        if t > a: dan(c, dau_tich(False), 220, 1010, 1.2 * nay((t - a) / .3, 2.4))
        if t > b: dan(c, dau_tich(False), 720, 1250, 1.2 * nay((t - b) / .3, 2.4))
        if t > d: mui_ben(c, 740, 1050, 1.0, t)
        vong_song(c, t, a, 300, 1175, 130, DO, 18, .6); vong_song(c, t, b, 410, 1390, 90, DO, 18, .6)
    dan_nhan(c, t, a - .05, 480, 540, "LÔNG XƠ", mau=DO, co=100, den=b); dan_nhan(c, t, b - .05, 480, 540, "VẾT Ố", mau="#8B5E3C", co=110, den=d); dan_nhan(c, t, d - .05, 480, 540, "MÙI Ở LẠI LUÔN", mau="#6FA83C", co=88); toi_goc(c, .5)

def S2(c, t):      # xả, xịt, treo, sáu tháng
    a, b, d, w = luc(0, "xả") - .05, luc(0, "xịt") - .05, luc(0, "treo") - .05, luc(0, "Sáu") - .05
    m = May(c, kf(t, (0, 1.1), (.25, 1.0), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): nen_mau(c, t, "#E3F4F8", "#8CCBDD", 0, 480, 900)
    with m.lop(1):
        if t < b:
            sv(c, c_(0, 0, 330, "#7FD3F0", 8, 90) + p_("M-200 -10 Q0 30 200 -10", s="#E3F7FC", v=10), 480, 1380); co_cu(c, 480, 1360 - 60 * math.sin(t * 8) ** 2, 1.0, t, "met", bay=False)
            for i in range(6): u = (t * 2 + i / 6) % 1; giot_ = None; sv(c, c_(0, 0, 12, "#BFE9F7", 3), 300 + 70 * i, 1300 - 280 * u + 380 * u * u, 1 - u)
        elif t < d: co_cu(c, 560, 1500, 1.0, t, "met", bay=False); xit(c, 230, 1000, 1.5, -40 + 6 * math.sin(t * 12)); mu_xit(c, t, 330, 960)
        elif t < w:
            sv(c, p_("M-300 0 H300", v=18) + p_("M0 0 V70", v=14), 480, 560); sv(c, r_(-18, 0, 36, 560, "#B9BEC9", 12) + c_(0, 640, 96, "#8B7A62", 7, 104), 480, 600, 1.0, 0); [sv(c, c_(0, 0, 12, "#BFE9F7", 3), 500 + 14 * i, 1300 + 200 * ((t * 1.3 + i * .4) % 1), 1) for i in range(3)]
        else:
            q = nay((t - w) / .3, 1.8); sv(c, r_(-190, -230, 380, 460, "#FFFFFF", 36) + r_(-190, -230, 380, 110, "#F0525A", 36), 480, 960, q); dan(c, chu_to("6", DO, 250), 480, 1010, q); dan(c, chu_to("THÁNG", KEM_, 70), 480, 1150, q); dan(c, dau_tich(), 780, 760, nay((t - w - .3) / .3, 2.6))
    dan_nhan(c, t, a, 480, 540, "XẢ NƯỚC", "BƯỚC 1", mau=XANH, co=100, den=b); dan_nhan(c, t, b, 480, 540, "XỊT KHỬ KHUẨN", "BƯỚC 2", mau=XANH, co=88, den=d); dan_nhan(c, t, d, 480, 540, "TREO CHO KHÔ", "BƯỚC 3", mau=XANH, co=92, den=w); dan_nhan(c, t, w, 480, 540, "THAY MỚI MỖI 6 THÁNG", mau=DO, co=66); toi_goc(c, .4)

def S3(c, t):      # lộ hàng
    k = luc(0, "bộ"); v = luc(0, "silicon"); h = luc(0, "đế")
    canh_buc(c, t, lambda c, y, q: hang(c, "bo", 480, 930 + y, 470, 0, sx=1 - q * .4, sy=1 + q), k, "#FFEFE0", "#F6A98E", buc("#F0525A", "#B03038", 300))
    vong_song(c, t, v + .05, 480, 1180, 200, DO, 22, .7, ry=90); vong_song(c, t, h + .05, 460, 1400, 220, VANG, 22, .7, ry=70)
    dan_nhan(c, t, .35, 480, 520, "BỘ 3 TRONG 1", mau=DO, co=100, den=v); dan_nhan(c, t, v, 480, 520, "ĐẦU SILICON MỀM", mau="#5C6BC0", co=82, den=h); dan_nhan(c, t, h, 480, 520, "CÓ ĐẾ ĐỰNG LUÔN", mau=XANH, co=86); toi_goc(c, .4)

def S4(c, t):      # hỏi đáp: cái cong, cái nhỏ
    a = luc(1, "cong"); b = luc(1, "nhỏ"); m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.05, em)), 480, 980)
    with m.lop(.45): nen_mau(c, t, "#FFF3E0", "#F3CFA0", 0, 480, 900)
    with m.lop(1):
        tam_hinh(c, "shop", 480, 800, 780, -2 * math.sin(t * 1.3), 1.0)
        vong_song(c, t, a, 271, 781, 130, DO, 20, .6); vong_song(c, t, b, 473, 800, 110, XANH, 20, .6)
        nv(c, "T", 250, 1990, 700, t, "gay_co", mat="nghi", nx=.8, ny=-1, bong=False); nv(c, "G", 790, 1990, 700, t, "chi_trai", mat="vui", nx=-1, bong=False)
    dan_nhan(c, t, a - .05, 480, 1215, "CÁI CONG: LÒNG BỒN", mau=DO, co=58, den=b); dan_nhan(c, t, b - .05, 480, 1215, "CÁI NHỎ: GÓC HẸP", mau=XANH, co=66); toi_goc(c, .5)

def S5(c, t):      # chỉ chà, muốn sạch khuẩn thì xịt hoặc ngâm
    a = luc(0, "chà"); b = luc(0, "xịt"); m = May(c, kf(t, (0, 1.1), (.25, 1.0), (9, 1.06, em)), 480, 1000)
    with m.lop(.45): nen_mau(c, t, "#F1EAFB", "#C9B5EE", 0, 480, 900)
    with m.lop(1):
        sv(c, r_(-190, -300, 380, 600, "#FFFFFF", 34), 280, 960, nay((t - a + .3) / .3, 1.4)); sv(c, r_(-190, -300, 380, 600, "#FFFFFF", 34), 700, 960, nay((t - b + .3) / .3, 1.4))
        if t > a - .2: co_cu(c, 270 + 40 * math.sin(t * 9), 1130, .55, t, "met", bay=False); sv(c, p_("M-80 0 a80 80 0 1 1 40 70", s=DO, v=14) + p_("M-34 80 l-18 -34 l40 -8 z", DO, 6), 280, 780, 1.0, t * 90)
        if t > b - .2: xit(c, 650, 1000, 1.2, -12); mu_xit(c, t, 610, 960, 6); dan(c, dau_tich(), 790, 700, nay((t - b - .2) / .3, 2.6))
    dan_nhan(c, t, a - .05, 480, 540, "CỌ CHỈ CHÀ CẶN", mau="#5C6BC0", co=84, den=b); dan_nhan(c, t, b - .05, 480, 540, "XỊT HOẶC NGÂM MỚI SẠCH KHUẨN", mau=XANH, co=56); nv(c, "G", 480, 2150, 600, t, "chi_trai", mat="vui", bong=False) if False else None; toi_goc(c, .4)

def S6(c, t):
    canh_ket(c, t, lambda c, k: hang(c, "bo", 480, 1120, 290 + 20 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("CỌ CŨ VỀ HƯU", "CÓ LƯƠNG HƯU LUÔN"), "BỘ CỌ 3 TRONG 1", nen_="hem", co1=84, co2=84)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, "bồn", "bop", .7), (0, 0, "Đời", "chit", .7), (0, 1, "Có", "bop2", .7), (0, 1, "lương", "tien", .7), (3, 0, "ba", "ding", .7), (3, 0, "trong", "bich", .7), (5, 0, "thôi", "chuong_gio", .6), (5, 0, "khuẩn", "lap_lanh", .7), (6, 1, "đứa", "bop", .7), (6, 1, "xài", "nem", .6), (6, 1, "cổ", "chuong_gio", .6), (0, 0, "Cái", "vai", .7), (0, 0, "chưa", "giat_minh", .7), (0, 0, "ngày", "trong_don", .6), (1, 0, "Cọ", "chum_choe", .6), (1, 0, "lông", "nem", .6), (1, 0, "luôn", "vut_hoat_hinh", .6), (2, 0, "Dùng", "bop2", .7), (2, 0, "thì", "gion", .6), (3, 0, "Thay", "vai2", .7), (3, 0, "mềm", "bop2", .7), (3, 0, "nhỏ", "chuong_ban", .6), (4, 0, "Ba", "dam_dong_o", .6), (4, 0, "Vậy", "bop", .7), (4, 1, "chui", "vut_hoat_hinh", .7), (5, 0, "Nhưng", "bich_nang", .6), (5, 0, "ngâm", "ly", .8), (5, 0, "nha", "bop2", .7), (6, 0, "Vậy", "tach", .7), (6, 0, "hưu", "ken_buon", .7), (0, 0, .05, "chup", .7), (0, 0, "Tin", "bich", .8), (0, 0, "ba", "dong_ho", .7), (0, 0, "nghỉ", "tho_dai", .7), (0, 1, (0, -.05), "giat_minh", .7, .3), (0, 1, ("cuoi", -.15), "ken_buon", .8),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "xơ", "bop", .8), (1, 0, "ố", "bich", .8), (1, 0, "mùi", "hit_ha", .7), (1, 0, ("mùi", .3), "ken_buon", .8),
         (2, 0, .05, "vut", .8), (2, 0, "xả", "ly", .9), (2, 0, "xịt", "phet", 1.0), (2, 0, ("xịt", .3), "phet", .8), (2, 0, "treo", "bop2", .8), (2, 0, "Sáu", "bong_no", .9), (2, 0, ("cuoi", -.1), "ding", .8),
         (3, 0, (0, -.12), "vut", .9), (3, 0, .34, "bich", .8), (3, 0, .38, "lap_lanh", .9), (3, 0, "silicon", "bop", .8), (3, 0, "đế", "chit", .8), (3, 0, ("cuoi", -.1), "ding", .7),
         (4, 0, .05, "bong_bong", .7), (4, 1, (0, -.05), "vut", .7), (4, 1, "cong", "bop", .8), (4, 1, "nhỏ", "bop2", .8), (4, 1, ("cuoi", .05), "ding", .7),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "chà", "xuoc_dia", .9), (5, 0, "xịt", "phet", 1.0), (5, 0, ("cuoi", -.1), "ding", .8),
         (6, 0, .03, "vo_tay", .7), (6, 0, ("cuoi", -.1), "cuoi_be", .7), (6, 1, (0, -.12), "vut", .9), (6, 1, .15, "bop", .8), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "bua", 1: "cang", 2: "vui", 3: "vui", 4: "vui", 5: "bua", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
