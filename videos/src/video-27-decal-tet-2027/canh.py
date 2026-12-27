"""Decal Tết tĩnh điện: Đời dán Tết bằng băng keo, sáng ra kính dính nhớp."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .2, (0, "cuoi"): .2, (5, 1): .15, (5, "cuoi"): .2, (6, 1): .15, (6, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {1: ("quet", 1), 3: ("chui", 480, 900), 4: ("quet", -1), 6: ("quet", 1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
@lru_cache(None)
def cua(w=640, h=900): return lop_svg(r_(8, 8, w, h, "#A9724A", 26) + r_(34, 34, w / 2 - 40, h - 60, "#C9E7EE", 10, 6) + r_(w / 2 + 6, 34, w / 2 - 40, h - 60, "#C9E7EE", 10, 6) + p_(f"M60 {h-90} L{w/2-50} 90", s="#FFFFFF", v=24) + p_(f"M{w/2+30} {h-90} L{w-60} 90", s="#FFFFFF", v=24) + c_(w / 2 - 16, h * .55, 12, "#F0C25A", 5) + c_(w / 2 + 28, h * .55, 12, "#F0C25A", 5), w + 16, h + 16)
@lru_cache(None)
def kinh(w=700, h=960): return lop_svg(r_(8, 8, w, h, "#CDEBF1", 30, 10) + r_(30, 30, w - 44, h - 44, "#DDF3F7", 18, 4) + p_(f"M{w*.14} {h-60} L{w*.6} 50", s="#FFFFFF", v=34) + p_(f"M{w*.3} {h-60} L{w*.76} 50", s="#FFFFFF", v=14), w + 16, h + 16)
@lru_cache(None)
def decal_la(): a = Image.open(f"{VD}/anh/decal.png").convert("RGBA"); a = a.crop(a.getbbox()); return lam_lop(a, 0, 0, k=a.width / 1000)
def decal(c, x, y, rong, rot=0.0, sx=1.0, sy=1.0, mo=1.0): dan(c, decal_la(), x, y, rong / 1000, rot, sx, sy, mo)
def giay_do(c, x, y, rot, k=1.0): sv(c, r_(-80, -110, 160, 220, "#E8353F", 10) + p_("M-44 -50 H44 M-44 -10 H44 M-44 30 H20", s="#FFD36B", v=9), x, y, k, rot)
def bang_keo(c, x, y, rot, k=1.0): sv(c, r_(-70, -24, 140, 48, "#F1D98A", 6) + p_("M-40 -8 H40", s="#FFF3C4", v=7), x, y, k, rot)
def keo_dinh(c, x, y, k=1.0): sv(c, c_(0, 0, 70, "#F4DE9A", 0, 40) + c_(-20, -10, 24, "#FFF6CC", 0, 12) + p_("M-30 30 Q-34 80 -26 100 M24 34 Q30 70 22 92", s="#F4DE9A", v=14), x, y, k, bong=False)

def S0(c, t):      # cửa kính trống trơn
    s1 = luc(1, 0) - .05; m = May(c, kf(t, (0, 1.1), (.25, 1.0), (s1, 1.03, em), (s1 + .2, 1.14), (9, 1.18, em)), kf(t, (0, 540), (s1, 540), (s1 + .2, 470)), 960); nen(c, m, "phong", 1500, 8)
    with m.lop(.9): dan(c, cua(), 640, 730, 1.0)
    with m.lop(1):
        nv(c, "T", 300, 1960, 1180, t, "la_lang", mat="soc", nx=.9, ny=-1, bong=False); nv(c, "G", 790, 1990, 1020, t, "tay_hong", mat="nghi", nx=-1.3, bong=False)
    dan_nhan(c, t, .12, 480, 540, "CỬA KÍNH TRỐNG TRƠN", mau=DO, co=82, den=s1); dan_nhan(c, t, s1, 480, 540, "DÁN BẰNG BĂNG KEO?!", mau="#5C6BC0", co=76); toi_goc(c, .5)

def S1(c, t):      # giấy rớt, keo dính nhớp
    a = luc(0, "rớt"); m = May(c, kf(t, (0, 1.12), (.25, 1.0), (a, 1.02, em), (a + .3, 1.1), (9, 1.14, em)), 480, 980)
    with m.lop(.45): nen_mau(c, t, "#FFF3E0", "#F3CFA0", 0, 480, 900)
    with m.lop(1):
        dan(c, kinh(), 480, 960, 1.0)
        for i, (x, y, r) in enumerate(((290, 520, -8), (640, 560, 7), (330, 960, 5), (650, 1010, -6))):
            f = vo((t - a - .08 * i) / .7); keo_dinh(c, x, y - 20, .8 * min(1, (t - a) * 3 + .2) if t > a else 0)
            if f < 1: giay_do(c, x + 24 * f, y + 1100 * f, r + 40 * f * (1 if i % 2 else -1), 1.0)
            bang_keo(c, x, y - 120 if f < 1 else y - 120, r * 2)
        nv(c, "G", 800, 1990, 840, t, "chi_trai", mat="gian", nx=-1.5, ny=-1, bong=False)
    dan_nhan(c, t, a, 480, 540, "KEO DÍNH NHỚP", mau=DO, co=96, den=luc(0, "lau")); dan_nhan(c, t, luc(0, "lau"), 480, 540, "LAU HOÀI HÔNG SẠCH", mau="#5C6BC0", co=76); toi_goc(c, .5)

def S2(c, t):      # mẹo: lau khô, kính trơn nhẵn
    b = luc(0, "kính") + .6; m = May(c, kf(t, (0, 1.1), (.25, 1.0), (9, 1.08, em)), 480, 1000)
    with m.lop(.45): nen_mau(c, t, "#E4F6F0", "#8FD3A6", 0, 480, 900)
    with m.lop(1):
        dan(c, kinh(), 480, 960, 1.0); z = 180 * math.sin(t * 5); w = 110 * math.sin(t * 10)
        if t < luc(0, "trơn"): sv(c, r_(-120, -70, 240, 140, "#5C6BC0", 40) + p_("M-70 -20 Q0 10 70 -20 M-70 20 Q0 50 70 20", s="#8E9BE0", v=8), 480 + z, 1000 + w, 1.0, 12 * math.sin(t * 5)); tay_minh(c, 480 + z, 1180 + w, 2.0, 8 * math.sin(t * 5), "nam", "G")
        else: dan(c, dau_tich(), 480, 1000, 2.2 * nay((t - luc(0, "trơn")) / .3, 2.2))
        lap_lanh(c, t, ((250, 700, 1.4), (700, 800, 1.1), (330, 1250, 1.2), (650, 1280, 1.0)))
    dan_nhan(c, t, .08, 480, 540, "LAU CHO KHÔ", "MẸO KHỎI MUA", mau=XANH, co=96, den=luc(0, "trơn")); dan_nhan(c, t, luc(0, "trơn"), 480, 540, "KÍNH TRƠN NHẴN MỚI BÁM", mau=XANH, co=66); toi_goc(c, .4)

def S3(c, t):      # lộ hàng
    k = luc(0, "tĩnh"); v = luc(0, "chữ"); h = luc(0, "hoa")
    canh_buc(c, t, lambda c, y, q: (dan(c, kinh(700, 600), 480, 905 + y, 1.0, 0, 1 - q * .4, 1 + q), decal(c, 480, 905 + y, 640, 0, 1 - q * .4, 1 + q)), k, "#FFE8E0", "#F0525A", buc("#F0525A", "#B03038", 300))
    vong_song(c, t, v + .05, 470, 880, 120, DO, 22, .7); vong_song(c, t, h + .05, 480, 700, 220, VANG, 22, .7, ry=90)
    dan_nhan(c, t, .35, 480, 520, "MIẾNG DÁN TĨNH ĐIỆN", mau=DO, co=78, den=v); dan_nhan(c, t, v, 480, 520, "CHỮ TIẾNG VIỆT", mau="#5C6BC0", co=94, den=h); dan_nhan(c, t, h, 480, 520, "HOA MAI, HOA ĐÀO", mau=XANH, co=84); toi_goc(c, .4)

def S4(c, t):      # ba bước
    b, d = luc(0, "áp") - .05, luc(0, "miết") - .05; m = May(c, kf(t, (0, 1.1), (.25, 1.0), (d, 1.02, em), (d + .2, 1.08), (9, 1.1, em)), 480, 1000)
    with m.lop(.45): nen_mau(c, t, "#FFF6E4", "#F3D9A8", 0, 480, 900)
    with m.lop(1):
        dan(c, kinh(), 480, 960, 1.0)
        if t < b: z = 160 * math.sin(t * 6); sv(c, r_(-110, -64, 220, 128, "#5C6BC0", 40), 480 + z, 1000, 1.0, 10 * math.sin(t * 6)); tay_minh(c, 480 + z, 1170, 2.0, 6 * math.sin(t * 6), "nam", "G"); lap_lanh(c, t, ((300, 760, 1.2), (650, 900, 1.0)))
        else:
            q = em((t - b) / .5); decal(c, 480 + 330 * (1 - q), 940 + 520 * (1 - q), 600, 14 * (1 - q), mo=1)
            if t < d: tay_minh(c, 700 - 160 * q, 1300 - 200 * q, 2.0, -30, "xoe", "G")
            else:
                u = (t - d); [mui_ten(c, 480, 940, 480 + 270 * math.cos(a), 940 + 300 * math.sin(a), XANH, 18) for a in (0, math.pi, -math.pi / 2, math.pi / 2)] if u < 1.6 else None; tay_minh(c, 480 + 140 * math.sin(u * 6), 1180, 2.0, 6 * math.sin(u * 6), "xoe", "G"); dan(c, dau_tich(), 790, 520, nay((u - .6) / .3, 2.6))
    dan_nhan(c, t, .08, 480, 540, "LAU KHÔ KÍNH", "BƯỚC 1", mau=XANH, co=96, den=b); dan_nhan(c, t, b, 480, 540, "ÁP MIẾNG DÁN LÊN", "BƯỚC 2", mau=XANH, co=84, den=d); dan_nhan(c, t, d, 480, 540, "MIẾT TỪ GIỮA RA", "BƯỚC 3", mau=XANH, co=90); toi_goc(c, .4)

def S5(c, t):      # hai mặt kính, nhưng kính nhám hay ướt thì rớt
    n = luc(1, "nhám"); hh = luc(1, "hai"); m = May(c, kf(t, (0, 1.08), (.25, 1.0), (9, 1.05, em)), 480, 980)
    with m.lop(.45): nen_mau(c, t, "#E8F0FF", "#9CB6E8", 0, 480, 900)
    with m.lop(1):
        tam_hinh(c, "shop", 480, 720, 780, -2 * math.sin(t * 1.3), 1.0)
        nv(c, "T", 250, 1990, 800, t, "gay_co", mat="nghi", nx=.8, ny=-1, bong=False); nv(c, "G", 790, 1990, 800, t, "chi_trai", mat="vui" if t < n else "nghi", nx=-1, bong=False)
        if t > hh: dan(c, dau_tich(), 780, 440, nay((t - hh) / .3, 2.6))
        if t > n: dan(c, dau_tich(False), 780, 440, nay((t - n) / .3, 2.6))
    dan_nhan(c, t, hh - .05, 480, 1120, "DÁN ĐƯỢC HAI MẶT KÍNH", mau=XANH, co=62, den=n); dan_nhan(c, t, n - .05, 480, 1120, "KÍNH NHÁM, KÍNH ƯỚT: RỚT", mau=DO, co=62); toi_goc(c, .5)

def S6(c, t):
    canh_ket(c, t, lambda c, k: (dan(c, kinh(420, 360), 480, 1000, 1.0), decal(c, 480, 1000, 370 + 30 * k)), luc(1, "Gửi"), luc(1, "giỏ"), ("TẾT ĐẾN RỒI", "KÍNH HẾT TRƠ TRỌI"), "DÁN TẾT KHÔNG KEO", nen_="hem", co1=84, co2=82)

CANH = [S0, S1, S2, S3, S4, S5, S6]
TIENG = [(0, 0, "kính", "bop", .6), (0, 1, "keo", "bop2", .7), (0, 1, "quên", "tho_dai", .7), (4, 0, "nhẹ", "lap_lanh", .8), (5, 1, "nha", "bop2", .7), (6, 0, "Hàng", "bop", .7), (6, 0, "vía", "ding", .8), (6, 1, "Tết", "bop2", .7), (6, 1, "bằng", "bich", .7), (6, 1, "Miếng", "lap_lanh", .8), (0, 0, "Tết", "trong_don", .6), (0, 1, "giấy", "chum_choe", .6), (1, 0, "keo", "hit_ha", .5), (2, 0, "gì", "tach", .6), (3, 0, "miếng", "phet", .7), (4, 0, "giữa", "bung_tay2", .8), (4, 0, "lên", "gion", .6), (5, 0, "hông", "de", .6), (5, 1, "ghi", "chup", .6), (6, 1, "nào", "gion", .6), (0, 0, .05, "bung_tay", .7, -.3), (0, 0, "bỏ", "ken_buon", .6), (0, 1, (0, -.05), "vut", .8), (0, 1, "băng", "tach", .8), (0, 1, ("cuoi", -.1), "bop", .7),
         (1, 0, .05, "vut_ngan", .7), (1, 0, "rớt", "giay", .9), (1, 0, "keo", "bop2", .8), (1, 0, "nhớp", "chit", .7), (1, 0, "lau", "xuoc_dia", .6), (1, 0, ("cuoi", -.1), "ken_buon", .7),
         (2, 0, .05, "vut", .8), (2, 0, "lau", "vai", 1.0), (2, 0, ("khô", .1), "vai2", .9), (2, 0, "trơn", "lap_lanh", .9), (2, 0, "bám", "ding", .8),
         (3, 0, (0, -.12), "vut", .9), (3, 0, .34, "bich", .8), (3, 0, .38, "lap_lanh", .9), (3, 0, "tĩnh", "chit", .8), (3, 0, "chữ", "bong_no", .8), (3, 0, "hoa", "lap_lanh", .8), (3, 0, ("cuoi", -.1), "ding", .7),
         (4, 0, .05, "vut_ngan", .7), (4, 0, "Lau", "vai", 1.0), (4, 0, "áp", "bop", .9), (4, 0, ("áp", .2), "vut_hoat_hinh", .6), (4, 0, "miết", "vai2", 1.0), (4, 0, ("cuoi", -.1), "ding", .8),
         (5, 0, .05, "bong_bong", .7), (5, 1, (0, -.05), "vut", .7), (5, 1, "hai", "ding", .8), (5, 1, "nhám", "bich", .8), (5, 1, "rớt", "ken_buon", .8), (5, 1, ("cuoi", .05), "bop2", .7),
         (6, 0, .03, "vo_tay", .7), (6, 0, "Hết", "bung_tay", .8), (6, 0, ("cuoi", -.1), "cuoi_be", .7), (6, 1, (0, -.12), "vut", .9), (6, 1, .15, "bop", .8), (6, 1, "giỏ", "tien", 1.0), (6, 1, ("cuoi", .1), "ding", .7)]
NEN_TIENG = {6: ("nen_pho", .4)}
NHAC = {0: "bua", 1: "cang", 2: "vui", 3: "vui", 4: "vui", 5: "bua", 6: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
