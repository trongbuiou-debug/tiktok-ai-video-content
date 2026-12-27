"""Đèn lồng đỏ tổ ong mini: hàng xóm tưởng nhà Đời mở quán khai trương."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .2, (1, 0): .1, (1, "cuoi"): .15, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .15, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("quet", -1), 3: ("chui", 480, 900), 4: ("quet", 1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
def den(c, x, y, rong, t=0.0, i=0, rot=0.0, sx=1.0, sy=1.0): hang(c, "den", x, y, rong, rot + 4 * math.sin(t * 1.7 + i), sx=sx, sy=sy, neo=(.5, .04))
def day_treo(c, x, y0, y1): sv(c, p_(f"M{x} {y0} V{y1}", v=9), 0, 0, bong=False)
def nen_cay(c, x, y, k=1.0, t=0.0): sv(c, r_(-26, 0, 52, 200, "#FFF4D6", 10) + p_("M0 -2 V-26", v=7) + p_("M0 -30 C-30 -70 -12 -96 0 -132 C16 -98 32 -70 0 -30 Z", "#FFA630", 6) + p_("M0 -42 C-10 -60 -4 -78 0 -94 C8 -78 14 -60 0 -42 Z", "#FFE27A", 0), x, y, k, 4 * math.sin(t * 14))
def nen_dien(c, x, y, k=1.0, t=0.0): pp = skia.Paint(AntiAlias=True, Color=skia.Color(255, 226, 122, 110), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)); c.drawCircle(x, y - 90 * k, 120 * k, pp); sv(c, r_(-26, 0, 52, 200, "#FFFFFF", 10) + p_("M-26 60 H26", s="#C9CDD6", v=7) + c_(0, -30, 26, "#FFE27A", 6, 38) + r_(-10, 90, 20, 28, "#4A4F6A", 5, 0), x, y, k)
def to_hutieu(c, x, y, k=1.0, t=0.0): sv(c, p_("M-100 0 H100 Q96 100 0 112 Q-96 100 -100 0 Z", "#FFFFFF") + p_("M-80 0 Q-44 -34 0 -12 Q44 -34 80 0", s="#F6D98A", v=14) + p_("M-34 -6 q8 -28 20 -10 M30 -8 q6 -24 18 -8", s="#8FBF4A", v=8) + p_("M-40 -50 q-16 -30 0 -60 M0 -56 q-16 -30 0 -64 M40 -50 q-16 -30 0 -60", s="#FFFFFF", v=9), x, y, k, 0)
def bep(c, x, y, k=1.0): sv(c, r_(-120, -10, 240, 80, "#4A4F6A", 18) + c_(-60, -10, 40, "#6A7288", 6, 14) + c_(60, -10, 40, "#6A7288", 6, 14) + p_("M-60 -30 C-80 -64 -50 -70 -60 -100 C-36 -70 -40 -50 -60 -30 Z", "#FFA630", 6), x, y, k)
def nhang_(c, x, y, k, t): sv(c, p_("M-30 200 L-6 -60 M6 220 L2 -60 M30 200 L14 -60", s="#B9794A", v=8) + "".join(c_(0, 0, 8, "#F0525A", 0) for _ in (0,)), x, y, k, bong=False); [sv(c, p_(f"M0 0 q{24*math.sin(t*3+i):.0f} -50 0 -100", s="#DDE2EC", v=10), x - 6 + 22 * i, y - 70, k, bong=False) for i in range(3)]
def rem(c, x, y, k=1.0): sv(c, p_("M-110 -20 H110", s="#8B5E3C", v=16) + p_("M-100 -10 C-80 60 -80 160 -100 240 H-20 C-30 160 -30 60 -20 -10 Z", "#F0525A") + p_("M100 -10 C80 60 80 160 100 240 H20 C30 160 30 60 20 -10 Z", "#F0525A"), x, y, k)

def S0(c, t):      # hàng xóm tưởng quán khai trương
    s1 = luc(1, 0) - .05; h = luc(0, "hàng"); m = May(c, kf(t, (0, 1.1), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.12), (9, 1.16, em)), kf(t, (0, 540), (s1, 540), (s1 + .2, 600)), 960); nen(c, m, "hem", 1500, 8)
    with m.lop(.95):
        sv(c, p_("M-200 540 Q540 620 1300 540", v=8), 0, 0, bong=False)
        for i in range(6): den(c, 40 + 190 * i, 590 + 24 * math.sin(i * 1.7) + (-26 if i % 2 else 0), 190, t, i)
    with m.lop(1):
        nv(c, "G", 250, 1990, 1060, t, "chi_phai", mat="soc", nx=1.2, ny=-1, bong=False); J = nv(c, "T", 790, 1990, 1000, t, "len_phai", mat="vui", nx=-.6, bong=False); X, Y = J["tay"][1]; to_hutieu(c, X - 10, Y - 40, .7, t) if t > s1 else None
        if t > h: dan(c, bong_thoai("Quán mới khai trương hả?", co=48), 700, 760, nay((t - h) / .3, 1.8))
    dan_nhan(c, t, .1, 480, 540, "ĐÈN ĐỎ RỰC TRƯỚC NHÀ", mau=DO, co=70, den=s1); dan_nhan(c, t, s1, 480, 540, "NẤU SẴN NỒI HỦ TIẾU", mau=XANH, co=72); toi_goc(c, .5)

def S1(c, t):      # nhét nến vô đèn giấy: dừng tay
    a = luc(1, 0) - .02; b = luc(1, "bén"); m = May(c, kf(t, (0, 1.1), (.25, 1.0), (a, 1.03, em), (a + .18, 1.14), (9, 1.18, em)), kf(t, (0, 540), (a, 540), (a + .18, 500)), 960)
    with m.lop(.45): nen_mau(c, t, "#FFE9E0", "#F6A98E", 0, 480, 900)
    with m.lop(1):
        den(c, 560, 460, 400, t, 0)
        J = nv(c, "T", 240, 1990, 1100, t, "len_phai", mat="cuoi", nx=1.2, ny=-.4, bong=False); X, Y = J["tay"][1]; nen_cay(c, X + 20, Y + 20, .8, t)
        if t > a: nv(c, "G", 850, 1990, 1000, t, "la_lang", mat="soc", nx=-1.3, bong=False)
    dan_nhan(c, t, .1, 480, 1400, "NHÉT NẾN VÔ ĐÈN?!", mau=DO, co=76, den=a); no_sao(c, t, a, 700, 1000, "DỪNG TAY!", r=190, mau=DO); dan_nhan(c, t, b - .05, 480, 540, "GẶP LỬA LÀ BÉN LIỀN", mau="#F08A3C", co=68); toi_goc(c, .5)

def S2(c, t):      # đèn LED, nến điện; xa bếp, nhang, rèm
    a = luc(0, "đèn") - .05; d = luc(0, "treo") - .05; m = May(c, kf(t, (0, 1.1), (.25, 1.0), (9, 1.06, em)), 480, 1000)
    with m.lop(.45): nen_mau(c, t, "#FFF3D6", "#F6D98A", 0, 480, 900)
    with m.lop(1):
        sv(c, r_(-170, -240, 340, 480, "#FFFFFF", 32), 270, 900, nay((t - .1) / .3, 1.4)); sv(c, r_(-170, -240, 340, 480, "#FFFFFF", 32), 690, 900, nay((t - a) / .3, 1.4)) if t > a else None
        nen_cay(c, 270, 960, .9, t); dan(c, dau_tich(False), 340, 700, 1.2 * nay((t - .3) / .3, 2.4))
        if t > a: nen_dien(c, 690, 960, .9, t); dan(c, dau_tich(), 760, 700, 1.2 * nay((t - a - .2) / .3, 2.4))
        for i, (f, x) in enumerate(((lambda c, x: bep(c, x, 1330, .7), 200), (lambda c, x: nhang_(c, x, 1330, .7, t), 480), (lambda c, x: rem(c, x, 1220, .6), 760))):
            w = d + .35 * i
            if t > w: q = nay((t - w) / .3, 1.6); c.save(); c.translate(x, 1330); c.scale(q, q); c.translate(-x, -1330); f(c, x); dan(c, dau_tich(False), x + 100, 1230, .9); c.restore()
    dan_nhan(c, t, .1, 480, 540, "NẾN THẬT: KHÔNG", "ĐÈN GIẤY, NILON", mau=DO, co=76, den=a); dan_nhan(c, t, a, 480, 540, "ĐÈN LED, NẾN ĐIỆN", mau=XANH, co=84, den=d); dan_nhan(c, t, d, 480, 540, "TREO XA BẾP, NHANG, RÈM", mau=DO, co=58); toi_goc(c, .4)

def S3(c, t):      # lộ hàng
    k = luc(0, "combo"); v = luc(0, "tổ"); h = luc(0, "nè")
    canh_buc(c, t, lambda c, y, q: [den(c, 480 + dx, 560 + y + dy, 330 * s, t, i, r, 1 - q * .4, 1 + q) for i, (dx, dy, s, r) in enumerate(((-230, 90, .72, -8), (230, 90, .72, 8), (0, 0, 1.0, 0)))], k, "#FFE3D8", "#F0525A", buc("#F0525A", "#B03038", 300))
    dan_nhan(c, t, .35, 480, 520, "COMBO ĐÈN LỒNG ĐỎ", mau=DO, co=80, den=v); dan_nhan(c, t, v, 480, 520, "TỔ ONG, MINI, NILON", mau="#5C6BC0", co=70, den=h); dan_nhan(c, t, h - .1, 480, 520, "COMBO 10 / 50 / 100", mau=XANH, co=76); toi_goc(c, .4)

def S4(c, t):      # xòe, móc, treo
    b, d = luc(0, "móc") - .05, luc(0, "treo") - .05; p = luc(0, "Phúc"); tu = luc(0, "tua"); m = May(c, kf(t, (0, 1.1), (.25, 1.0), (9, 1.06, em)), 480, 1000)
    with m.lop(.45): nen_mau(c, t, "#FFF0E0", "#F6BE8E", 0, 480, 900)
    with m.lop(1):
        sx = .12 + .88 * em((t - .1) / .5)
        if t < b: den(c, 480, 650, 480, t, 0, 0, sx, 1); lap_lanh(c, t, ((250, 800, 1.3), (720, 1000, 1.1))) if t > .5 else None
        elif t < d: den(c, 480, 650, 480, t, 0); sv(c, c_(0, 0, 30, "none", 12), 480, 650, 1.0, bong=False); tay_minh(c, 560, 780, 2.0, -20, "chi", "G"); vong_song(c, t, b, 480, 650, 70, DO, 18, .6)
        else:
            sv(c, p_("M-300 0 C-100 -40 100 40 340 -10", v=44) + p_("M100 -10 l60 -40 M-120 4 l-60 -40", v=22), 520, 640, 1.0, bong=False); den(c, 480, 650, 480, t, 0); dan(c, dau_tich(), 790, 700, nay((t - d - .3) / .3, 2.6))
            if t > p: vong_song(c, t, p, 480, 1000, 90, VANG, 18, .6)
            if t > tu: vong_song(c, t, tu, 480, 1290, 90, DO, 18, .6, ry=180)
    dan_nhan(c, t, .08, 480, 540, "XÒE TRÒN RA", "BƯỚC 1", mau=XANH, co=96, den=b); dan_nhan(c, t, b, 480, 540, "MÓC DÂY", "BƯỚC 2", mau=XANH, co=104, den=d); dan_nhan(c, t, d, 480, 540, "TREO LÊN", "BƯỚC 3", mau=XANH, co=104, den=p); dan_nhan(c, t, p - .05, 480, 540, "CÓ CHỮ PHÚC, TUA ĐỎ", mau=DO, co=70); toi_goc(c, .4)

def S5(c, t):      # đèn để trang trí, tự thêm đèn LED
    a = luc(1, "trang"); b = luc(1, "tự"); m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.05, em)), 480, 980)
    with m.lop(.45): nen_mau(c, t, "#FFF3E0", "#F3CFA0", 0, 480, 900)
    with m.lop(1):
        tam_hinh(c, "shop", 480, 800, 780, -2 * math.sin(t * 1.3), 1.0)
        if t > b: [sv(c, p_("M-300 0 Q-150 80 0 0 Q150 80 300 0", s="#6A7288", v=8), 480, 560 + 220 * j, 1.0, bong=False) for j in (0,)]; [sv(c, c_(0, 0, 14, "#FFE27A", 4), 200 + 100 * i, 580 + 70 * (i % 2) * (1 if i % 2 else 0), 1.0 + .4 * max(0, math.sin(t * 6 + i))) for i in range(7)]
        nv(c, "T", 250, 1990, 700, t, "gay_co", mat="nghi", nx=.8, ny=-1, bong=False); nv(c, "G", 790, 1990, 700, t, "chi_trai", mat="vui", nx=-1, bong=False)
    dan_nhan(c, t, a - .05, 480, 1215, "ĐÈN TRANG TRÍ THÔI", mau="#5C6BC0", co=62, den=b); dan_nhan(c, t, b - .05, 480, 1215, "MUỐN SÁNG: THÊM ĐÈN LED", mau=XANH, co=58); toi_goc(c, .5)

def S6(c, t):
    canh_ket(c, t, lambda c, k: den(c, 480, 790, 300 + 26 * k, t, 0), luc(1, "Gửi"), luc(1, "giỏ"), ("QUÁN KHAI TRƯƠNG!", "HÀNG XÓM TƯỞNG"), "ĐÈN LỒNG ĐỎ TỔ ONG", nen_="hem", co1=80, co2=76)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, "lồng", "bop", .7), (0, 0, "xóm", "tho_dai", .6), (0, 1, "khách", "chit", .7), (0, 1, "đâu", "bung_tay2", .7), (1, 1, "giấy", "bop2", .7), (1, 1, "bén", "phet", .9), (3, 0, "treo", "ding", .7), (3, 0, "combo", "bich", .8), (5, 0, "cái", "bop", .7), (5, 0, "hả", "nen_de", .6), (5, 1, "này", "chum_choe", .6), (5, 1, "muốn", "lap_lanh", .7), (6, 1, "nhìn", "bop2", .7), (6, 1, "trương", "bich", .8), (0, 0, "Ông", "vai", .7), (0, 0, "hàng", "giat_minh", .7), (0, 0, "quán", "ken_buon", .7), (0, 1, "Vậy", "trong_don", .6), (0, 1, "nồi", "chum_choe", .6), (1, 0, "nhét", "nem", .7), (1, 0, "nến", "tach", .7), (1, 1, "Dừng", "bich_nang", .8), (1, 1, "gặp", "hit_ha", .7), (3, 0, "Còn", "bop2", .7), (3, 0, "đẹp", "vut_hoat_hinh", .7), (5, 0, "xinh", "chuong_gio", .6), (5, 0, "đèn", "giay", .7), (5, 1, "trang", "dam_dong_o", .6), (5, 1, "thêm", "gion", .6), (6, 1, "nào", "bop", .7), (6, 1, "như", "xuoc_dia", .7), (6, 1, "khai", "chup", .7), (0, 0, .05, "chuong_xe", .6, -.3), (0, 0, "quán", "bich", .8), (0, 0, "hàng", "nen_quan"if False else "bop", .7), (0, 1, (0, -.05), "bung_tay", .8, .3), (0, 1, "hủ", "ly", .8), (0, 1, ("cuoi", -.1), "cuoi_be", .7),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "nhét", "bop2", .8), (1, 1, (0, -.05), "giat_minh", .9), (1, 1, "bén", "phet", .9), (1, 1, ("cuoi", -.05), "ken_buon", .7),
         (2, 0, .05, "vut", .8), (2, 0, "đèn", "ding", .9), (2, 0, "nến", "lap_lanh", .8), (2, 0, "xa", "bop", .8), (2, 0, "bếp", "chit", .8), (2, 0, "nhang", "bop2", .8), (2, 0, "rèm", "vai", .8), (2, 0, ("cuoi", -.1), "ding", .7),
         (3, 0, (0, -.12), "vut", .9), (3, 0, .34, "bich", .8), (3, 0, .38, "lap_lanh", .9), (3, 0, "tổ", "bong_no", .8), (3, 0, "nè", "ding", .8),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "Xòe", "bung_tay", .9), (4, 0, "móc", "chit", .9), (4, 0, "treo", "bop", .9), (4, 0, "Phúc", "ding", .8), (4, 0, "tua", "vai2", .8),
         (5, 0, .05, "bong_bong", .7), (5, 1, (0, -.05), "vut", .7), (5, 1, "trang", "bop", .8), (5, 1, "thêm", "lap_lanh", .9), (5, 1, ("cuoi", .05), "ding", .7),
         (6, 0, .03, "vo_tay", .7), (6, 0, "mở", "chuong_ban", .8), (6, 0, ("cuoi", -.1), "cuoi_be", .7), (6, 1, (0, -.12), "vut", .9), (6, 1, .15, "bop", .8), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {0: ("nen_pho", .3), 6: ("nen_pho", .4)}
NHAC = {0: "bua", 1: "cang", 2: "vui", 3: "vui", 4: "vui", 5: "bua", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
