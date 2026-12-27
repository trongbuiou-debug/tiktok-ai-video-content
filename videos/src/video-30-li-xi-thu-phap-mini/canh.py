"""Lì xì thư pháp mini: Đời lì xì bằng bao năm ngoái in con ngựa."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .2, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .2, (6, "cuoi"): .3, (7, 1): .15, (7, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 2: ("quet", -1), 3: ("chui", 480, 900), 4: ("quet", 1), 5: ("quet", -1), 6: ("quet", 1), 7: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
def bao(c, x, y, k=1.0, rot=0.0, mau="#D8322F", dam="#A61F26", mo=1.0):
    sv(c, r_(-170, -235, 340, 470, mau, 26) + p_("M-170 -200 Q0 40 170 -200 L170 -235 L-170 -235 Z", dam, 6) + c_(0, -10, 44, "#F6C445", 6), x, y, k, rot)
def bao_cu(c, x, y, k=1.0, rot=0.0):
    bao(c, x, y, k, rot); dan(c, chu_to("2026", VANG, 60), x, y - 150 * k, k); dan(c, chu_to("NGỌ", VANG, 120), x, y + 90 * k, k)
def tien(c, x, y, h, k=1.0, rot=0.0, gap=False):
    sv(c, r_(-85, -h / 2, 170, h, "#8FD18A", 14) + c_(0, 0, 44, "#C8F0C0", 5) + p_(f"M-60 {-h/2+30} H60 M-60 {h/2-30} H60", s="#4E9B4A", v=7) + (p_("M-85 0 H85", s="#4E9B4A", v=9) if gap else ""), x, y, k, rot)
def lich(c, x, y, k=1.0):
    sv(c, r_(-150, -190, 300, 380, "#FFFFFF", 24) + r_(-150, -190, 300, 92, "#F0525A", 24), x, y, k); dan(c, chu_to("2027", DO, 100), x, y - 20 * k, k); dan(c, chu_to("ĐINH MÙI", KEM_, 48), x, y + 100 * k, k)
def pt(ix, iy, x, y, rong): return x + (ix - 756) * rong / 1512, y + (iy - 567) * rong / 1512
def tha(c, x, y, rong, rot=0.0): hang(c, "khay", x, y, rong, rot)

def S0(c, t):      # bao năm ngoái in con ngựa
    s1 = luc(1, 0) - .05; n = luc(0, "ngựa") - .05
    m = May(c, kf(t, (0, 1.08), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.1), (9, 1.14, em)), 480, 960); nen(c, m, "phong", 1500, 8)
    with m.lop(.9):
        pass
    with m.lop(1):
        bao_cu(c, 480 + 6 * math.sin(t * 3), 860, 1.05 * nay((t - .05) / .3, 1.3), 5 * math.sin(t * 2.2))
        nv(c, "T", 260, 1990, 860, t, "la_lang", mat="vui", nx=.9, ny=-1, bong=False); nv(c, "G", 800, 1990, 790, t, "tay_hong", mat="soc" if t < s1 else "gian", nx=-1.3, bong=False)
    dan_nhan(c, t, .12, 480, 540, "BAO NĂM NGOÁI?!", mau=DO, co=84, den=n); dan_nhan(c, t, n, 480, 540, "IN CON NGỰA", mau="#5C6BC0", co=84); toi_goc(c, .5)

def S1(c, t):      # sai con giáp, sai năm
    a = luc(0, "sai"); b = luc(0, "năm"); d = luc(0, "mất"); m = May(c, kf(t, (0, 1.1), (.25, 1.0), (d, 1.02, em), (d + .2, 1.08), (9, 1.12, em)), 480, 980)
    with m.lop(.45): nen_mau(c, t, "#FFF3E0", "#F3CFA0", 0, 480, 900)
    with m.lop(1):
        bao_cu(c, 270, 900, 1.0 * nay((t - .05) / .3, 1.3), -4)
        if t > a: dan(c, dau_tich(False), 390, 700, 1.3 * nay((t - a) / .3, 2.4))
        if t > b: lich(c, 700, 900, .95 * nay((t - b) / .3, 1.3)); dan(c, chu_to("≠", DO, 140), 480, 900, nay((t - b - .1) / .3, 2.0))
        nv(c, "G", 790, 1990, 700, t, "chi_trai", mat="nghi" if t < d else "gian", nx=-1.5, ny=-1, bong=False)
    dan_nhan(c, t, a - .05, 480, 540, "SAI CON GIÁP", mau=DO, co=90, den=b); dan_nhan(c, t, b - .05, 480, 540, "SAI LUÔN NĂM", mau=DO, co=90, den=d); dan_nhan(c, t, d - .05, 480, 540, "MẤT VUI LIỀN", mau="#5C6BC0", co=86); toi_goc(c, .5)

def S2(c, t):      # ba điều nhớ
    a, b, d = luc(0, "đỏ") - .1, luc(0, "tiền") - .1, luc(0, "đừng") - .1; m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.06, em)), 480, 1000)
    with m.lop(.45): nen_mau(c, t, "#E4F6F0", "#8FD3A6", 0, 480, 900)
    with m.lop(1):
        for i, (t0, y, tx, ok) in enumerate(((a, 780, "BAO ĐỎ MỚI", 1), (b, 1030, "TIỀN MỚI", 1), (d, 1280, "ĐỪNG MỞ LIỀN", 0))):
            q = nay((t - t0) / .3, 1.3) if t > t0 else 0
            if q > 0:
                sv(c, r_(-330, -105, 660, 210, "#FFFFFF", 30), 480, y, q)
                if i == 0: bao(c, 230, y, .32 * q)
                elif i == 1: tien(c, 230, y, 160, q, -14)
                else: bao(c, 230, y, .32 * q); sv(c, c_(0, 0, 44, "#F0525A", 6) + p_("M-20 0 H20", s="#FFFFFF", v=14), 230, y, q)
                dan(c, chu_to(tx, KEM_, 52), 525, y, q)
                if t > t0 + .3: dan(c, dau_tich(bool(ok)), 770, y, .9 * nay((t - t0 - .3) / .3, 2.4))
    dan_nhan(c, t, .08, 480, 540, "BAO ĐỎ MỚI", "MẸO LÌ XÌ", mau=XANH, co=90, den=b); dan_nhan(c, t, b - .05, 480, 540, "TIỀN MỚI", "MẸO LÌ XÌ", mau=XANH, co=90, den=d); dan_nhan(c, t, d - .05, 480, 540, "ĐỪNG MỞ TRƯỚC MẶT", "MẸO LÌ XÌ", mau=DO, co=70); toi_goc(c, .4)

def S3(c, t):      # lộ hàng
    k = luc(0, "bộ"); v = luc(0, "sáu"); h = luc(0, "chữ")
    canh_buc(c, t, lambda c, y, q: tha(c, 480, 930 + y, 820 - 0 * q) if q < 9 else None, k, "#FFEFE0", "#F6A98E", buc("#F0525A", "#B03038", 300))
    vong_song(c, t, v + .05, 480, 930, 400, VANG, 22, .7, ry=320); a1 = pt(300, 410, 480, 930, 820); vong_song(c, t, h + .05, a1[0], a1[1], 150, DO, 22, .7, ry=190)
    dan_nhan(c, t, .35, 480, 520, "LÌ XÌ THƯ PHÁP MINI", mau=DO, co=68, den=v); dan_nhan(c, t, v, 480, 520, "SÁU MÀU", mau="#5C6BC0", co=104, den=h); dan_nhan(c, t, h, 480, 520, "CHỮ THƯ PHÁP", mau=XANH, co=84); toi_goc(c, .4)

def S4(c, t):      # mỗi bao một lời chúc
    a, b, d = luc(0, "sếp") - .05, luc(0, "ba") - .05, luc(0, "bé") - .05; m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.05, em)), 480, 980)
    with m.lop(.45): nen_mau(c, t, "#FFF6E4", "#F3D9A8", 0, 480, 900)
    with m.lop(1):
        tha(c, 480, 960, 860, -1.5 * math.sin(t * 1.3))
        for t0, (ix, iy), mau, r_x, r_y in ((a, (720, 350), DO, 150, 190), (b, (1190, 670), XANH, 150, 190), (d, (380, 740), VANG, 150, 190)):
            p = pt(ix, iy, 480, 960, 860); vong_song(c, t, t0, p[0], p[1], r_x, mau, 20, .6, ry=r_y)
    dan_nhan(c, t, a, 480, 540, "SẾP: PHÁT TÀI", mau=DO, co=80, den=b); dan_nhan(c, t, b, 480, 540, "BA MÁ: AN KHANG", mau=XANH, co=74, den=d); dan_nhan(c, t, d, 480, 540, "BÉ CON: NHƯ Ý", mau="#5C6BC0", co=80); toi_goc(c, .5)

def S5(c, t):      # bao mini, tiền phải gấp
    f = luc(1, "gấp"); n = luc(1, "coi"); h = 330 - 150 * em((t - f) / .4) if t > f else 330
    m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.05, em)), 480, 980)
    with m.lop(.45): nen_mau(c, t, "#E8F0FF", "#9CB6E8", 0, 480, 900)
    with m.lop(1):
        tien(c, 480, 990 - h / 2, h, .9, 0, gap=t > f); bao(c, 480, 960, .8)
        if t > luc(0, "vừa") - .1 and t < f: dan(c, dau_tich(False), 740, 760, 1.2 * nay((t - luc(0, "vừa") + .1) / .3, 2.4))
        if t > f + .3: dan(c, dau_tich(), 740, 760, 1.2 * nay((t - f - .3) / .3, 2.4))
        if t > n: mui_ten(c, 300, 1175, 190, 1175, DO, 14); mui_ten(c, 660, 1175, 770, 1175, DO, 14); dan(c, chu_to("KÍCH CỠ?", KEM_, 50), 480, 1175, nay((t - n) / .3, 1.6))
        nv(c, "T", 240, 1990, 640, t, "gay_co", mat="nghi", nx=.8, ny=-1, bong=False); nv(c, "G", 800, 1990, 640, t, "chi_trai", mat="vui" if t < f else "nghi", nx=-1, bong=False)
    dan_nhan(c, t, .08, 480, 540, "BAO MINI, TIỀN NHÉT HÔNG VỪA?", mau="#5C6BC0", co=52, den=f); dan_nhan(c, t, f - .05, 480, 540, "TIỀN PHẢI GẤP LẠI", mau=DO, co=84, den=n); dan_nhan(c, t, n - .05, 480, 540, "COI KÍCH CỠ SHOP GHI", mau=DO, co=62); toi_goc(c, .5)

def S6(c, t):      # lì xì có tờ giấy Đời nợ
    g = luc(1, "tờ"); m = May(c, kf(t, (0, 1.1), (.25, 1.0), (g, 1.02, em), (g + .2, 1.08), (9, 1.12, em)), 480, 980); nen(c, m, "nha", 1500, 8)
    with m.lop(1):
        q = nay((t - .05) / .3, 1.3)
        if t > g: u = em((t - g) / .5); sv(c, r_(-120, -150, 240, 300, "#FFFFFF", 12) + p_("M-70 -60 H70 M-70 -20 H70", s="#C9D3E0", v=6), 480 + 20 * u, 900 - 250 * u, 1.0 * u + .01, 8 * u); dan(c, chu_to("ĐỜI NỢ", DO, 58), 500 * u + 480 * (1 - u), 940 - 250 * u, u, 8)
        sv(c, r_(-170, -235, 340, 470, "#157A8A", 26) + p_("M-170 -200 Q0 40 170 -200 L170 -235 L-170 -235 Z", "#0F5C69", 6) + r_(-70, -140, 140, 250, "#FBF3DC", 8, 5), 480, 1050, 1.1 * q)
        dan(c, chu_to("PHÁT", DO, 54), 480, 990, 1.1 * q); dan(c, chu_to("TÀI", DO, 62), 480, 1080, 1.1 * q)
        nv(c, "T", 240, 1990, 900, t, "len_phai", mat="cuoi", nx=.9, ny=-1, bong=False); nv(c, "G", 810, 1990, 800, t, "la_lang", mat="vui" if t < luc(1, 0) else "soc", nx=-1.3, bong=False)
    dan_nhan(c, t, .1, 480, 540, "BAO PHÁT TÀI", mau=DO, co=96, den=g); dan_nhan(c, t, g, 480, 540, "TRONG BAO CÓ GIẤY?!", mau="#5C6BC0", co=76); toi_goc(c, .5)

def S7(c, t):
    canh_ket(c, t, lambda c, k: tha(c, 480, 1010, 470 + 40 * k), luc(1, "Gửi"), luc(1, "giỏ"), ("ĐỪNG MỞ LIỀN", "TRƯỚC MẶT NGƯỜI CHO"), "LÌ XÌ KHÔNG HỨA SUÔNG", nen_="hem", co1=76, co2=70)

CANH = [S0, S1, S2, S3, S4, S5, S6, S7]
TIENG = [(2, 0, "nhớ", "vai", .7), (2, 0, "điều", "chum_choe", .6), (3, 0, "Bao", "bop2", .7), (3, 0, "thì", "gion", .6), (3, 0, "thư", "tach", .7), (3, 0, "mini", "chuong_ban", .6), (5, 0, "vậy", "trong_don", .6), (5, 1, "Mini", "bop", .7), (5, 1, "phải", "nem", .6), (5, 0, "vừa", "hit_ha", .7), (1, 0, "thấy", "dam_dong_o", .6), (6, 1, "tờ", "xe_giay", .9), (4, 0, "ba", "bop", .7), (7, 1, "đứa", "bop", .7), (7, 1, "nào", "gion", .6), (0, 0, .05, "bung_tay", .7, -.3), (0, 0, "lì", "bop", .6), (0, 0, "bao", "chum_choe", .6), (0, 0, "Trên", "vut", .7), (0, 0, "ngựa", "rong_ga", .6), (0, 0, "kìa", "bich", .8), (0, 1, "Ngựa", "ngay", .6), (0, 1, "may", "ding", .7), (0, 1, ("cuoi", -.15), "cuoi_khuc_khich", .7),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "sai", "bich", .8), (1, 0, "năm", "bop2", .8), (1, 0, "người", "tho_dai", .7), (1, 0, "mất", "ken_buon", .8), (1, 0, ("cuoi", -.1), "hit_ha", .7),
         (2, 0, .05, "vut", .7), (2, 0, "đỏ", "bop", .8), (2, 0, "tiền", "tien", 1.0), (2, 0, "đừng", "bich", .8), (2, 0, "mở", "phet", .7), (2, 0, ("cuoi", -.1), "ding", .7),
         (3, 0, (0, -.12), "vut", .9), (3, 0, .34, "bich", .8), (3, 0, .38, "lap_lanh", .9), (3, 0, "sáu", "bong_bong", .8), (3, 0, "Đại", "xuoc_dia", .7), (3, 0, "Phát", "bop2", .8), (3, 0, ("cuoi", -.1), "ding", .7),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "sếp", "bop", .8), (4, 0, "ba", "chit", .8), (4, 0, "bé", "bong_no", .8), (4, 0, ("cuoi", -.1), "lap_lanh", .8),
         (5, 0, .05, "vut_ngan", .7), (5, 0, "xíu", "giat_minh", .7), (5, 0, "nhét", "giay", .8), (5, 0, "hông", "ken_buon", .8), (5, 1, "gấp", "tach", .9), (5, 1, "coi", "chup", .7), (5, 1, "shop", "bop2", .7), (5, 1, ("cuoi", -.1), "ding", .7),
         (6, 0, .03, "vo_tay", .7), (6, 0, "Nợ", "bung_tay2", .8), (6, 0, "Phát", "gion", .7), (6, 1, "Ủa", "nen_de", .7), (6, 1, "tờ", "xe_giay", .9), (6, 1, "Đời", "chum_choe", .8), (6, 1, ("cuoi", -.1), "dung_roi", .8),
         (7, 0, .05, "vut", .7), (7, 0, "Đừng", "bich_nang", .7), (7, 0, "mặt", "de", .7), (7, 1, (0, -.12), "vut_cao", .8), (7, 1, "lời", "bop", .7), (7, 1, "Bộ", "bop2", .7), (7, 1, "giỏ", "tien", 1.0), (7, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {}
NHAC = {0: "bua", 1: "cang", 2: "vui", 3: "vui", 4: "vui", 5: "bua", 6: "cang", 7: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
