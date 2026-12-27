"""Kích sóng WiFi: Đời ngồi trên nóc tủ lạnh vì chỗ đó mới có hai vạch."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .12, (0, "cuoi"): .2, (4, 1): .1, (7, 1): .15, (7, "cuoi"): .6, (8, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {2: ("quet", 1), 3: ("chui", 480, 980), 6: ("quet", -1), 8: ("chui", 480, 900)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())
def song(c, x, y, k, n, mau=XANH, tat_="#C6CAD6", rot=0):          # biểu tượng sóng, n vạch sáng trên 3
    b = c_(0, 0, 15, mau if n > 0 else tat_, 6)
    for i, r in enumerate((44, 80, 116)): a = r * .72; m = mau if n > i else tat_; d = f"M{-a:.0f} {-r*.70:.0f} Q0 {-r*1.34:.0f} {a:.0f} {-r*.70:.0f}"; b += p_(d, s=MUC, v=32) + p_(d, s=m, v=18)
    sv(c, b, x, y, k, rot)
@lru_cache(None)
def tu_lanh(): return lop_svg(r_(10, 10, 440, 1000, "#BFE3EA", 40) + p_("M10 370 H450", v=8) + r_(52, 190, 26, 130, "#F7F5F0", 12) + r_(52, 430, 26, 190, "#F7F5F0", 12) + p_("M400 40 V340 M400 400 V960", s="#DDF3F7", v=14) + r_(220, 120, 110, 90, VANG, 6, 5, 'transform="rotate(-6 275 165)"') + p_("M240 150 H310 M240 176 H296", s="#C7962A", v=6) + r_(230, 470, 130, 160, "#FFFDF4", 6, 5, 'transform="rotate(5 295 550)"') + p_("M256 510 h80 M256 545 h70 M256 580 h84", s="#C9B79C", v=7) + c_(292, 112, 13, DO, 4) + c_(296, 462, 13, NGOC, 4), 460, 1020)
@lru_cache(None)
def cuc_phat(): return lop_svg(p_("M46 96 L22 14 M174 96 L198 14", v=18) + p_("M46 96 L22 14 M174 96 L198 14", s="#4A5568", v=8) + r_(14, 90, 192, 66, "#F7F5F0", 18) + "".join(c_(46 + 26 * i, 124, 6, XANH, 0) for i in range(4)), 220, 166)
def be_song(c, x, y, k, t, met=0.0):                                # bé sóng: càng qua tường càng xìu
    m = "#5FD6CC" if met < .5 else "#A9C7D8" if met < .9 else "#C9CDD6"; mi = p_("M-22 18 Q0 40 22 18", v=8) if met < .5 else p_("M-18 26 H18", v=8) if met < .9 else p_("M-22 34 Q0 14 22 34", v=8)
    d = p_(f"M-44 -84 Q0 -128 44 -84 M-24 -62 Q0 -86 24 -62", s=MUC, v=24) + p_("M-44 -84 Q0 -128 44 -84 M-24 -62 Q0 -86 24 -62", s=m, v=12); sv(c, d + c_(0, 0, 52, m) + c_(-18, -6, 7, MUC, 0) + c_(18, -6, 7, MUC, 0) + mi + p_(f"M-30 50 l{-8+10*math.sin(t*16):.0f} 26 M30 50 l{8-10*math.sin(t*16):.0f} 26", v=11), x, y - 10 * abs(math.sin(t * 9)) * (1 - met), k, 10 * met * math.sin(t * 3))
    if met > .4: sv(c, p_("M0 -16 C10 -2 12 4 12 9 A12 12 0 0 1 -12 9 C-12 4 -10 -2 0 -16 Z", "#7FD3F0", 5), x + 60 * k, y - 30 * k + 40 * (t * 1.2 % 1), k)
def nha_ong(c, t, px, kx=None, py=0, vach=()):                    # nhà ống nhìn từ trên: x 90..870, y 800..1240
    sv(c, r_(90, 800, 780, 440, "#FFF6E4", 18, 12) + r_(96, 806, 255, 428, "#FFE3C2", 6, 0) + r_(360, 806, 240, 428, "#DDF3F0", 6, 0) + r_(608, 806, 256, 428, "#E6E2FA", 6, 0) + p_("M355 800 V1080 M604 960 V1240", v=12) + r_(130, 1130, 150, 70, "#F0A24E", 14, 5) + r_(420, 830, 120, 90, "#7FB4E3", 12, 5) + r_(690, 850, 140, 180, "#FF8FA3", 16, 5) + r_(700, 860, 120, 44, "#FFFFFF", 10, 4))
    def vung(x, r, mau):
        for i in range(3): u = (t * .7 + i / 3) % 1; c.drawCircle(x, 1010, r * u, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=12, Color=skia.Color(*_hex(mau)[:3], int(230 * (1 - u)))))
        c.drawCircle(x, 1010, r, skia.Paint(AntiAlias=True, Color=skia.Color(*_hex(mau)[:3], 60)))
    c.save(); c.clipRect(skia.Rect.MakeLTRB(96, 806, 864, 1234)); vung(px, 330, NGOC); vung(kx, 330, "#F08A3C") if kx else None; c.restore(); dan(c, cuc_phat(), px, 1000 + py, .62)
    if kx: hang(c, "wifi", kx, 990, 92)
    for x, n in vach: song(c, x, 1170, .55, n, XANH if n > 1 else DO)

def _bep(c, t, m, sang):                                          # góc bếp có tủ lạnh, Đời ngồi trên nóc
    nen(c, m, "phong", 1500, 8); k = 1.0
def S0(c, t):
    s1 = luc(1, 0) - .05; v = luc(1, "hai"); m = May(c, kf(t, (0, .98), (s1, 1.05, em), (s1 + .22, 1.35), (v, 1.4, em), (9, 1.46, em)), kf(t, (0, 540), (s1, 540), (s1 + .22, 460)), kf(t, (0, 960), (s1, 960), (s1 + .22, 700)), 0, lac(t, s1 + .03, .3, 12))
    with m.lop(.5): c.save(); ngua_len(c, .2, 1700); c.translate(540, 1700); c.scale(1.35, 1.35); c.translate(-540, -1700); ve_nen(c, "phong", mo=8, dat=1500); c.restore()
    with m.lop(1):
        J = nv(c, "T", 440, 1250, 960, t, "len_phai", mat="soc" if t < s1 else "nghi", nx=1.4, ny=-1.6 if t < s1 + .5 else 1.4, dau=-5, bong=False); X, Y = J["tay"][1]; dan(c, dien_thoai("#DDF3F0"), X + 10, Y - 60, .55, 8); song(c, X + 16, Y - 40, .5, 2, "#F08A3C", rot=8)
        bong_san(c, 420, 1905, 300, 34); dan(c, tu_lanh(), 420, 1900, 1.06, neo=(.5, .99)); sv(c, r_(-34, 0, 60, 130, "#5B82B8", 26) + r_(-40, 118, 84, 40, "#8A6A4A", 16), 330, 818, 1.15, 6 * math.sin(t * 3)); sv(c, r_(-34, 0, 60, 130, "#5B82B8", 26) + r_(-40, 118, 84, 40, "#8A6A4A", 16), 520, 818, 1.15, -6 * math.sin(t * 3 + 1))
        nv(c, "G", 830, 1960, 940, t, "chi_trai", mat="soc" if t < s1 else "nghi", nx=-1.2, ny=-1.8, quay=-.3, dau=-8, bong=False)
    dan_nhan(c, t, luc(0, "nóc"), 420, 1330, "NÓC TỦ LẠNH?!", mau=DO, co=94, den=s1); dan_nhan(c, t, v, 500, 1330, "HAI VẠCH SÓNG!", mau=XANH, co=88); toi_goc(c, .6)

def S1(c, t):      # bé sóng chui qua từng bức tường, xìu dần
    m = May(c, kf(t, (0, 1.12), (.3, 1.0), (9, 1.05, em)), kf(t, (0, 400), (.4, 500), (9, 560, em)), 960); T = luc(0, "mỗi") - .2
    with m.lop(.45): nen_mau(c, t, "#FFF1DC", "#F6C48B", .5, 200, 1000)
    with m.lop(1):
        dan(c, cuc_phat(), 130, 1240, 1.0); sv(c, p_("M-200 1326 H1300", s=MUC, v=10), bong=False)
        for i, x in enumerate((330, 560, 790)): sv(c, r_(-26, -620, 52, 620, "#D98B6A", 4) + "".join(p_(f"M-26 {-y} H26" + (f" M0 {-y} v-50" if (y // 50) % 2 else ""), s="#A9603F", v=5) for y in range(50, 620, 50)), x + 7 * tat(t, T + .38 * i + .3, .3) * math.sin(t * 70), 1326)
        for j in range(3):
            u = max(0, t - .1 - j * .75); X = 160 + 300 * u; q = (X > 330) + (X > 560) + (X > 790); 
            if t > .1 + j * .75 and X < 960: be_song(c, X, 1170 - 70 * (j % 2), (1.3, 1.0, .75, .5)[q], t + j, (0, .45, .7, 1)[q])
    dan_nhan(c, t, .12, 480, 540, "QUA MỖI BỨC TƯỜNG", mau="#D9704A", co=78, den=luc(0, "yếu")); dan_nhan(c, t, luc(0, "yếu"), 480, 540, "SÓNG YẾU ĐI", mau=DO, co=104); dan(c, dong_nho("Hình minh họa", 28), 480, 1420, 1); toi_goc(c, .5)

def S2(c, t):      # mẹo: dời cục phát ra giữa nhà, để cao
    g = luc(0, "giữa"); a = luc(0, "cao"); b = luc(0, "đừng"); 
    if t < a - .1:
        m = May(c, kf(t, (0, 1.12), (.25, 1.0), (9, 1.05, em)), 480, 1000)
        with m.lop(.45): nen_mau(c, t, "#E3F5E8", "#8FD3A6", 0, 480, 960)
        with m.lop(1): x = kf(t, (0, 170), (g - .2, 170), (g + .25, 480, lambda q: nay(q, 1.2))); nha_ong(c, t, x, None, -40 * math.sin(math.pi * _01((t - g + .2) / .45)), [(740, 0 if t < g else 2)])
        dan_nhan(c, t, .1, 480, 540, "RA GIỮA NHÀ", "DỜI CỤC PHÁT", mau=XANH, co=100)
    else:
        u = t - a + .1; m = May(c, kf(u, (0, 1.15), (.2, 1.0), (9, 1.05, em)), 480, 1000); nen(c, m, "phong", 1500, 8)
        with m.lop(1):
            nv(c, "G", 230, 2010, 1050, t, "len_phai", mat="vui" if t < b else "nghi", nx=.6, ny=-1.4 if t < b else .3, bong=False)
            sv(c, r_(90, 800, 330, 34, "#C98B57", 8) + p_("M130 834 V890 M380 834 V890", s="#A96F40", v=16)); dan(c, cuc_phat(), 255, 730, 1.2); song(c, 255, 640, .8, 3); dan(c, dau_tich(), 430, 720, 1.3 * nay((u - .15) / .25, 2.6))
            if t > b - .05: q = nay((t - b + .05) / .25, 1.6); c.save(); c.translate(690, 1190); c.scale(q, q); sv(c, r_(-190, -210, 380, 420, "#B97A48", 14) + r_(-166, -186, 332, 372, "#7A4A26", 8, 5) + r_(-166, -186, 150, 372, "#C98B57", 8, 6) + c_(-36, 0, 12, VANG, 5)); dan(c, cuc_phat(), 70, 90, .85); song(c, 70, 10, .5, 0); c.restore(); dan(c, dau_tich(False), 690, 960, 1.5 * nay((t - b - .2) / .25, 2.6))
        dan_nhan(c, u, .05, 480, 520, "ĐỂ CAO, ĐỪNG NHÉT TỦ", mau=XANH, co=66)
    toi_goc(c, .5)

def S3(c, t):
    b = luc(0, "sáu"); d = luc(0, "đứng")
    if t < d: canh_buc(c, t, lambda c, y, q: hang(c, "wifi", 490, 690 + y, 390, 0, sx=1 - q * .5, sy=1 + q, neo=(.5, .5)), b, "#E8F4FF", "#8FC4F0", buc("#5C6BC0", "#39458C", 300)); dan_nhan(c, t, b, 480, 1360, "6 RÂU, 2 BĂNG TẦN", mau=DO, co=84); dan_nhan(c, t, .35, 480, 1360, "BẠN CHUYỀN SÓNG", mau=NGOC, co=84, den=b)
    else:
        u = t - d; m = May(c, kf(u, (0, 1.2), (.2, 1.0), (9, 1.04, em)))
        with m.lop(.45): nen_mau(c, t, "#E8F4FF", "#8FC4F0", .8, 480, 1000)
        with m.lop(1):
            dan(c, cuc_phat(), 160, 1190, 1.1); hang(c, "wifi", 480, 1050, 230 + 14 * math.sin(t * 9)); dan(c, dien_thoai("#DDF3F0"), 800, 1140, .72); song(c, 800, 1160, .62, 3)
            for i in range(2): q = (u * 1.1 + i * .5) % 1; X = 230 + 500 * q; be_song(c, X, 1290 - 150 * abs(math.sin(q * 2 * math.pi)), .75, t + i, 0)
        dan_nhan(c, u, .05, 480, 540, "CHUYỀN SÓNG TIẾP", mau=NGOC, co=92)
    toi_goc(c, .4)

def S4(c, t):      # Đời cắm trong góc không có sóng, Nợ la
    s1 = luc(1, 0) - .05; m = May(c, kf(t, (0, 1.14), (s1, 1.22, em), (s1 + .2, 1.0), (9, 1.06, em)), kf(t, (0, 480), (s1, 480), (s1 + .2, 540)), 960, 0, lac(t, s1 + .02, .3, 16)); nen(c, m, "phong", 1500, 8, toi=60)
    with m.lop(1):
        nv(c, "T", 300, 1960, 1300, t, "chi_phai" if t < s1 else "xoe", ("chi_phai", s1), mat="cuoi" if t < s1 else "soc", nx=1.4, quay=.4, bong=False)
        hang(c, "wifi", 660 if t < s1 else kf(t, (s1, 660), (s1 + .2, 520)), 900, 230, 3 * math.sin(t * 40) * (t < .4)); song(c, 660 if t < s1 else 660, 600, .8 if t < s1 else 0.01, 0, rot=4 * math.sin(t * 5))
        if t > s1 - .02: h = nay((t - s1) / .28, 1.3); nv(c, "G", 810 + 460 * (1 - h), 1990, 1200, t, "chi_trai", mat="gian", nx=-1.4, quay=-.5, than=-5, bong=False)
    dan_nhan(c, t, luc(0, "góc"), 330, 520, "GÓC 0 VẠCH", mau="#5C6BC0", co=84, den=s1); dan_nhan(c, t, s1 + .1, 400, 560, "SAI CHỖ RỒI!", mau=DO, co=96); toi_goc(c, .7)

def S5(c, t):
    g = luc(0, "giữa"); b = luc(0, "hai"); m = May(c, kf(t, (0, 1.12), (.25, 1.0), (b, 1.04, em), (b + .2, 1.3), (9, 1.34, em)), 480, kf(t, (0, 1000), (b, 1000), (b + .2, 1040)))
    with m.lop(.45): nen_mau(c, t, "#E3F5E8", "#8FD3A6", 0, 480, 960)
    with m.lop(1): nha_ong(c, t, 170, kf(t, (0, 790), (g - .15, 790), (g + .2, 480, lambda q: nay(q, 1.2))), 0, [(480, 2)] if t < b else [(480, 3), (760, 3)]); tay_minh(c, kf(t, (0, 850), (g - .15, 850), (g + .2, 540)), 1100 + 500 * em((t - g - .3) / .3), 1.7, -14, "chi", "T")
    dan_nhan(c, t, .1, 480, 540, "CẮM KHOẢNG GIỮA", mau=XANH, co=88, den=b); dan_nhan(c, t, b, 480, 540, "CHỖ CÒN 2-3 VẠCH", mau=XANH, co=80); dan(c, dau_tich(), 480, 890, 1.2 * nay((t - b - .1) / .25, 2.6)); toi_goc(c, .5)

def rua(c, x, y, k, t): sv(c, p_("M-120 0 C-120 -120 120 -120 120 0 Z", "#57A86B") + p_("M-60 -8 L-34 -64 L30 -64 L58 -8", s="#3E8E57", v=8) + c_(158, -26, 40, "#9BD08A") + c_(170, -34, 6, MUC, 0) + p_("M160 -8 q14 8 26 0", v=6) + "".join(r_(a - 18, -6 + 7 * math.sin(t * 6 + a), 36, 34, "#9BD08A", 14) for a in (-80, 70)) + p_("M-120 -6 l-30 12", v=10), x, y, k)
def S6(c, t):      # rùa trên đường dài: đường nối dài chớ rùa vẫn là rùa
    b = luc(0, "gói"); m = May(c, kf(t, (0, 1.05), (b, 1.0, em), (b + .2, 1.25), (9, 1.3, em)), kf(t, (0, 540), (b, 540), (b + .2, 420)), 1040)
    with m.lop(.45): nen_mau(c, t, "#FFF3C9", "#FFD27A", .8, 480, 800)
    with m.lop(1):
        L = kf(t, (.1, 420), (b - .1, 1300, em)); sv(c, r_(-80, 1130, L, 170, "#5A607C", 20) + p_(f"M-40 1214 H{L-120:.0f}", s=VANG, v=14, them='stroke-dasharray="70 46"')); rua(c, 200 + 34 * t, 1170, 1.35, t); song(c, 200 + 34 * t, 930, .9 if t < b else .01, 3)
        if t > b: dan(c, bong_thoai("Tui vẫn vậy à!", co=54), 470, 900, nay((t - b - .1) / .25, 2))
    dan_nhan(c, t, .1, 480, 540, "KÉO SÓNG ĐI XA HƠN", mau=NGOC, co=78, den=b); dan_nhan(c, t, b, 480, 540, "GÓI MẠNG CHẬM VẪN CHẬM", mau="#F08A3C", co=62); toi_goc(c, .4)

def S7(c, t):      # có sóng rồi mà Đời vẫn không chịu xuống
    s1 = luc(1, 0) - .05; m = May(c, kf(t, (0, 1.0), (s1, 1.04, em), (s1 + .2, 1.34), (9, 1.4, em)), kf(t, (0, 540), (s1, 540), (s1 + .2, 470)), kf(t, (0, 960), (s1, 960), (s1 + .2, 740))); nen(c, m, "phong", 1500, 8)
    with m.lop(1):
        hang(c, "wifi", 800, 700, 150); song(c, 800, 500, .7, 3)
        nv(c, "T", 430, 1250, 960, t, "tay_hong", mat="soc" if t < s1 - .3 else "nghi", nx=1, ny=1.2 if t < s1 else 0, chop=.95 if t > luc(1, "mát") else 0, dau=4 * math.sin(t * 2), bong=False)
        bong_san(c, 420, 1905, 300, 34); dan(c, tu_lanh(), 420, 1900, 1.06, neo=(.5, .99))
        for i, x in enumerate((330, 520)): sv(c, r_(-34, 0, 60, 130, "#5B82B8", 26) + r_(-40, 118, 84, 40, "#8A6A4A", 16), x, 868, 1.1, 14 * math.sin(t * 4 + i * 2.5))
        nv(c, "G", 850, 1960, 900, t, "len_phai" if t < s1 else "tay_hong", ("len_phai", s1), mat="cuoi" if t < s1 else "gian", nx=-1.2, ny=-1.8, quay=-.3, dau=-8, bong=False)
        for i in range(3): u = (t * .8 + i / 3) % 1; sv(c, p_("M0 0 q24 -18 48 0 t48 0", s="#FFFFFF", v=9), 610 + 90 * u, 860 - 60 * i, .9 * math.sin(math.pi * u), bong=False)
    dan_nhan(c, t, .1, 440, 1330, "SÓNG TỚI PHÒNG RỒI", mau=XANH, co=74, den=s1); dan_nhan(c, t, luc(1, "mát"), 520, 1330, "MÁT QUEN RỒI", mau="#5C6BC0", co=92); toi_goc(c, .6)

def S8(c, t):
    canh_ket(c, t, lambda c, k: hang(c, "wifi", 480, 1010, 300 + 14 * k, 1.5 * math.sin(t * 2)), luc(0, "Bạn"), luc(0, "giỏ"), ("ĐI KHẮP NHÀ SĂN SÓNG", "GỬI ĐỨA"), "KÍCH SÓNG 6 RÂU", nen_="hem", co1=66, co2=84)
CANH = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
TIENG = [(0, 0, 0, "giat_minh", .8, .4), (0, 0, 0, "no_tram", .8), (0, 0, "nóc", "bong_no", .8), (0, 0, ("lạnh", .1), "vit", .5), (0, 1, (0, -.06), "vut", .8), (0, 1, .03, "hit_ha", .7), (0, 1, "hai", "ding", .9, .3), (0, 1, ("hai", .14), "ding", .9, .3), (0, 1, ("cuoi", 0), "de", .7),
         (1, 0, (0, -.04), "vut_ngan", .8), (1, 0, .12, "bop", .7), (1, 0, .6, "phet", .7, -.3), (1, 0, 1.1, "bich", .7, 0), (1, 0, "mỗi", "bich", .7, .2), (1, 0, "yếu", "~huyt_xuong", .7), (1, 0, ("yếu", .05), "bop2", .7), (1, 0, ("cuoi", -.1), "tho_dai", .7),
         (2, 0, (0, -.1), "vut", .8), (2, 0, .1, "bop", .7), (2, 0, ("giữa", -.15), "vut_hoat_hinh", .7), (2, 0, ("giữa", .15), "nem", .9), (2, 0, ("cao", -.05), "chup", .8), (2, 0, ("cao", .15), "len_not", .8, -.3), (2, 0, "đừng", "bich", .8, .3), (2, 0, ("đừng", .2), "ben", .6, .3),
         (3, 0, (0, -.12), "vut", .9), (3, 0, .34, "bich", .8), (3, 0, .38, "lap_lanh", .9), (3, 0, "sáu", "bop", .9), (3, 0, ("sáu", .15), "ding", .7), (3, 0, "đứng", "chup", .8), (3, 0, "chuyền", "~boing", .6), (3, 0, "sóng", "bong_bong", .8), (3, 0, ("cuoi", -.1), "len_not", .7, .4),
         (4, 0, .02, "vut_ngan", .8), (4, 0, "cắm", "tach", 1.0, .2), (4, 0, "góc", "bop2", .8), (4, 1, (0, -.05), "xuoc_dia", 1.0), (4, 1, .1, "ben", .7), (4, 1, "Chỗ", "chup", .6, .3), (4, 1, ("cuoi", -.05), "vit", .7),
         (5, 0, .02, "vut_ngan", .8), (5, 0, ("giữa", -.12), "vut_hoat_hinh", .7), (5, 0, ("giữa", .18), "tach", 1.0), (5, 0, "hai", "ding", .8), (5, 0, "ba", "ding", .9), (5, 0, ("vừa", 0), "dung_roi", .8),
         (6, 0, (0, -.1), "vut2", .8), (6, 0, "xa", "~huyt_len", .5), (6, 0, "gói", "bop", .8), (6, 0, ("gói", .15), "bong_bong", .6), (6, 0, "chậm", "bich", .5, -.3), (6, 0, "vẫn", "bich", .6, -.2), (6, 0, ("cuoi", -.02), "vit", .6),
         (7, 0, .03, "chup", .7), (7, 0, .12, "len_not", .7), (7, 0, "xuống", "bung_tay", .8), (7, 1, (0, -.05), "vut", .8), (7, 1, "mát", "bop", .9), (7, 1, ("mát", .15), "vai2", .6), (7, 1, ("cuoi", .05), "ken_buon", .9),
         (8, 0, (0, -.12), "vut", .9), (8, 0, .15, "bop", .8), (8, 0, "săn", "cuoi_khuc_khich", .6), (8, 0, ("Bạn", -.05), "chum_choe", .7), (8, 0, ("Bạn", .06), "bong_no", .8), (8, 0, ("giỏ", -.15), "bop", .8), (8, 0, "giỏ", "tien", 1.0), (8, 0, ("cuoi", .1), "cuoi_be", .7)]
NEN_TIENG = {0: ("nen_de", .3), 4: ("nen_de", .3), 7: ("nen_de", .3), 8: ("nen_pho", .5)}
NHAC = {0: "bua", 1: "vui", 4: "bua", 5: "vui", 7: "bua", 8: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC); print(TOTAL)
    else: chay()
