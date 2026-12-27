"""Cáp sạc bọc dù: Đời đòi chia tay, hóa ra chia tay sợi dây sạc cũ."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .1, (0, "cuoi"): .15, (1, 1): .1, (5, 1): .12, (6, 1): .5, (6, "cuoi"): .55, (7, "cuoi"): .6}
AN_PHU_DE = set()
CHUYEN = {2: ("chui", 420, 1000), 4: ("quet", 1), 7: ("quet", -1)}
exec(open(XUONG, encoding="utf-8").read()); exec(open(os.path.join(os.path.dirname(XUONG), "do_vat.py"), encoding="utf-8").read())

def day_cu(c, x, y, k=1.0, rot=0.0, gap=0.0, t=0.0):               # sợi dây cũ: cổ gập, quấn băng keo
    d = f"M0 0 C{20+gap*30} 70 {-60-gap*70} 90 {-40-gap*40} 170 S90 330 0 430 S-130 600 -20 700"
    sv(c, p_(d, s=MUC, v=32) + p_(d, s="#EDEAE4", v=19) + r_(-34, -118, 68, 100, "#F7F5F0", 14) + r_(-20, -164, 40, 50, "#C9CDD6", 5) + r_(-22, -26, 44, 50, "#DAD6CE", 8) + g_(r_(-30, -16, 60, 34, "#E7C766", 5, 5) + p_("M-22 -4 H22", s="#C7A238", v=4), f"translate({10+gap*8} 48) rotate({24+gap*30})") + p_(f"M{-60-gap*20} 118 l-26 -12 M{-52-gap*20} 140 l-30 6", s="#D98B4A", v=6), x, y, k, rot)
def cam_day(k=.8, gap=.4): return lambda c, x, y: day_cu(c, x, y - 40, k, 14 * math.sin(GT * 3), gap)

def day_dai(c, x, y, rong, rot=0.0, neo=(.5, .5)):                 # sợi xanh, vẽ nối đuôi ra khỏi khung cho khỏi thấy chỗ cắt ảnh
    s = rong / 1000; h = 2146 * s; c.save(); c.translate(x, y); c.rotate(rot); X, Y = (.905 - neo[0]) * rong, -neo[1] * h + .02 * h; d = f"M{X:.0f} {Y+20:.0f} C{X+10:.0f} {Y-260*s:.0f} {X+200*s:.0f} {Y-700*s:.0f} {X+900*s:.0f} {Y-900*s:.0f} S{X+2600*s:.0f} {Y-900*s:.0f} {X+3600*s:.0f} {Y-1500*s:.0f}"
    sv(c, p_(d, s="#FFFFFF", v=122 * s) + p_(d, s="#6DB994", v=100 * s) + p_(d, s="#9FDDBB", v=70 * s, them='stroke-dasharray="7 5"'), bong=False); c.restore(); hang(c, "day_xanh", x, y, rong, rot, neo=neo)
def S0(c, t):      # mưa đêm, cận mặt Đời đòi chia tay; Nợ thò vô hết hồn
    s1 = luc(1, 0) - .06; m = May(c, kf(t, (0, 1.12), (s1, 1.3, em), (s1 + .2, 1.0), (9, 1.05, em)), kf(t, (0, 560), (s1, 600, em), (s1 + .2, 540)), kf(t, (0, 900), (s1, 860, em), (s1 + .2, 960)), 0, lac(t, s1 + .05, .35, 16))
    nen(c, m, "hem", 1500, 10, toi=105)
    with m.lop(1): nv(c, "T", 640 if t < s1 else kf(t, (s1, 640), (s1 + .2, 800)), 2060, 1560 if t < s1 else 1430, t, "om" if t < s1 else "xoe_trai", ("om", s1), mat="buon" if t < s1 else "nghi", nx=-1.4, ny=.8 if t < s1 else 0, quay=-.6, dau=-6, bong=False)
    if t > s1 - .02:
        with m.lop(1.15): h = nay((t - s1) / .28, 1.3); nv(c, "G", 255, 1960 + 700 * (1 - h), 1080, t, "la_lang", mat="soc", than=4, nx=1.5, quay=.6, bong=False)
    mua_roi(c, t); dan(c, chu_to("CHIA TAY ĐI!", "#FFFFFF", 138), 480, 560, nay((t + .12) / .3, 2.0), -4 + 1.5 * math.sin(t * 3)) if t < s1 else None
    if t < s1: [dan(c, tim("#6C7391"), 250 + 40 * math.sin(t * 2), 760 + 30 * t, 1.5, -12)] and sv(c, p_("M0 -50 L-16 -14 L14 6 L-8 44", s="#22264B", v=9), 250 + 40 * math.sin(t * 2), 760 + 30 * t, 1.5, -12, bong=False)
    no_sao(c, t, s1 + .12, 300, 560, "HẢ?!", r=150, mau=DO); toi_goc(c, 1)

def S1(c, t):      # lật: người bị chia tay là sợi dây sạc
    s1 = luc(1, 0) - .05; g = luc(1, "giựt"); m = May(c, kf(t, (0, 1.32), (.2, 1.12), (s1, 1.16, em), (s1 + .22, .94), (g, .97, em), (g + .15, 1.12), (9, 1.15, em)), kf(t, (0, 560), (s1, 560), (s1 + .22, 540)), kf(t, (0, 1000), (s1, 1000), (s1 + .22, 960)), 0, lac(t, g, .35, 18))
    nen(c, m, "phong", 1450, 8)
    ke = tat(t, g, .4)
    with m.lop(1):
        J = nv(c, "T", kf(t, (0, 540), (s1, 540), (s1 + .25, 285)), 1950, 1350, t, "len_phai", mat="buon" if t < s1 else "soc", nx=1.4 if t < s1 else 1.5, quay=.4, dau=5, bong=False); X, Y = J["tay"][1]
        day_cu(c, X, Y + 20, 1.0, 10 * math.sin(t * 4) + 24 * ke, .4 + .6 * ke, t)
        if t > s1 - .02: h = nay((t - s1) / .28, 1.3); nv(c, "G", 860 + 500 * (1 - h), 1940, 960, t, "chi_trai", mat="gian", than=-5, quay=-.5, nx=-1.4, bong=False)
    dan_nhan(c, t, luc(0, "dây"), 480, 520, "SỢI DÂY SẠC", "NGƯỜI BỊ CHIA TAY:", mau="#5C6BC0", co=92, den=s1); dan_nhan(c, t, luc(1, "nắm"), 480, 520, "NẮM DÂY MÀ GIỰT!", mau=DO, co=80); no_sao(c, t, g + .02, 560, 800, "XẸT!", r=125, mau=VANG); toi_goc(c, .7)

def S2(c, t):      # chui vô trong cổ dây: năm lõi đồng đứt dần theo từng lần gập
    d = luc(0, "đứt"); u = math.sin(t * 6.2) * (1 - em((t - d - .5) / .6)); m = May(c, kf(t, (0, 1.35), (.3, 1.0), (d, 1.1, em), (d + .2, 1.24), (9, 1.3, em)), 480, 960)
    with m.lop(.45): nen_mau(c, t, "#E8ECFF", "#8C9AE8", .6, 480, 960)
    with m.lop(1):
        g = 34 + 26 * u; r = math.radians(g); x0, y0 = 470, 960
        sv(c, r_(-620, -120, 620, 240, "#F7F5F0", 40) + r_(-620, -78, 100, 156, "#C9CDD6", 10) + r_(-60, -86, 150, 172, "#DAD6CE", 30), x0, y0)
        vo_ = p_(f"M60 0 C190 0 {240} {60*math.sin(r)} {300+220*math.cos(r)} {520*math.sin(r)}", s=MUC, v=176) + p_(f"M60 0 C190 0 240 {60*math.sin(r)} {300+220*math.cos(r)} {520*math.sin(r)}", s="#FFFFFF", v=162) + p_(f"M60 0 C190 0 240 {60*math.sin(r)} {300+220*math.cos(r)} {520*math.sin(r)}", s="#FFE8D2", v=136)
        for i in range(5):
            o = -52 + 26 * i; dut = t > luc(0, "lõi") + .28 * i; q = p_(f"M50 {o} C190 {o} {240-o*.4} {60*math.sin(r)+o} {300+220*math.cos(r)-o*math.sin(r)} {520*math.sin(r)+o*math.cos(r)}", s=MUC, v=22, them='stroke-dasharray="150 46 900"' if dut else "") + p_(f"M50 {o} C190 {o} {240-o*.4} {60*math.sin(r)+o} {300+220*math.cos(r)-o*math.sin(r)} {520*math.sin(r)+o*math.cos(r)}", s=("#E9853B", "#F0A24E")[i % 2], v=13, them='stroke-dasharray="150 46 900"' if dut else ""); vo_ += q
        sv(c, vo_, x0, y0)
        for i in range(5):
            tt = t - luc(0, "lõi") - .28 * i
            if 0 < tt < .3: dan(c, sao4(), x0 + 225, y0 - 40 + 24 * i, 1.6 * (1 - tt / .3), 60 * tt)
        if t < d: mui_ten_cong(c, 560, 690, 1.2 + .06 * math.sin(t * 9), 20, DO)
    dan_nhan(c, t, .15, 480, 530, "CỔ DÂY BỊ GẬP", mau=DO, co=88, den=d - .05); dan_nhan(c, t, d, 480, 530, "ĐỨT TỪ TỪ", "LÕI ĐỒNG BÊN TRONG", mau="#E9853B", co=96); dan(c, dong_nho("Hình minh họa", 28), 480, 1400, em(t / .2)); toi_goc(c, .5)

@lru_cache(None)
def _may_nam(): return lop_svg(r_(8, 8, 640, 330, "#2B2F45", 46) + r_(30, 30, 596, 286, "#BFE3EA", 28, 4) + p_("M300 196 l46 -84 v60 h40 l-46 84 v-60 Z", VANG, 6) + r_(626, 140, 18, 66, "#12152A", 6, 0), 656, 346)
def _dau_moi(c, x, y, keo=0): sv(c, p_("M150 0 C260 0 330 40 420 200 S560 420 760 430", s=MUC, v=40) + p_("M150 0 C260 0 330 40 420 200 S560 420 760 430", s="#7FB4E3", v=27) + r_(-44, -26, 60, 52, "#C9CDD6", 6) + r_(6, -50, 130, 100, "#F7F5F0", 18) + r_(130, -30, 44, 60, "#DAD6CE", 10), x, y)
def S3(c, t):      # góc nhìn của mình: nắm đầu cắm rút ra, cuốn vòng lỏng
    r = luc(0, "rút"); q = luc(0, "đừng"); m = May(c, kf(t, (0, 1.1), (.3, 1.0), (r, 1.05, em), (r + .2, 1.16), (q - .1, 1.18), (q + .15, 1.0), (9, 1.04, em)), 540, 960)
    with m.lop(.8): nen_mau(c, t, "#FFE9C7", "#F3B77A", 0, 500, 900)
    with m.lop(1):
        if t < q:
            k = nay((t - r) / .25, 1.6) * 130; dan(c, _may_nam(), 250, 900, 1.0); _dau_moi(c, 600 + k, 900); tay_minh(c, 690 + k + 260 * (1 - ra(t / .3)), 960 + 300 * (1 - ra(t / .3)), 2.5, -28, "nam", "T")
            if t > r: dan(c, dau_tich(), 250, 1210, 1.7 * nay((t - r - .1) / .25, 2.6))
        else:
            u = t - q; n = ra(u / .5); o = "".join(p_(f"M{-215-i*16} 0 A{215+i*16} {190+i*14} 0 1 1 {215+i*16} 0 A{215+i*16} {190+i*14} 0 1 1 {-215-i*16} 0", s=MUC if j else ("#7FB4E3"), v=38 if j else 25) for i in range(3) for j in (1, 0)); sv(c, o + r_(-262, -40, 78, 80, "#FFFFFF", 16) + r_(180, -40, 78, 80, "#FFFFFF", 16), 490, 960, nay(u / .3, 1.6), 200 * (1 - n))
            tay_minh(c, 170, 1330 + 400 * (1 - ra(u / .3)), 2.1, 16, "xoe", "T"); tay_minh(c, 830, 1330 + 400 * (1 - ra(u / .3)), 2.1, -16, "xoe", "T"); dan(c, dau_tich(), 490, 960, 1.6 * nay((u - .4) / .25, 2.6))
    dan_nhan(c, t, .12, 480, 530, "RÚT ĐẦU CẮM", "MẸO KHỎI MUA", mau=XANH, co=92, den=q); dan_nhan(c, t, q + .05, 480, 530, "CUỐN VÒNG LỎNG", mau=XANH, co=88); toi_goc(c, .5)

def S4(c, t):      # lộ hàng: bốn sợi dây thả từ trên xuống, lao vô từng chỗ đáng khoe
    a, b, d = luc(0, "bọc"), luc(0, "năm"), luc(0, "hai"); m = May(c, kf(t, (0, 1.0), (a - .1, 1.05, em), (a + .15, 1.75), (b - .05, 1.8), (b + .18, 1.5), (d - .05, 1.55), (d + .2, 1.0), (9, 1.04, em)), kf(t, (0, 540), (a - .1, 540), (a + .15, 700), (b, 700), (b + .18, 430), (d, 430), (d + .2, 540)), kf(t, (0, 960), (a - .1, 960), (a + .15, 760), (b, 760), (b + .18, 1130), (d, 1130), (d + .2, 960)))
    with m.lop(.45): nen_mau(c, t, "#FFFFFF", "#86C9F2", 1, 540, 900)
    with m.lop(1):
        y, q = rot_nay(t, .02, -1500, .28); hang(c, "day4", 520 + 5 * math.sin(t * 2), -60 + min(0, y), 1120, 1.2 * math.sin(t * 2.4), sy=1 + q * .3, neo=(.5, 0)); lap_lanh(c, t, ((140, 1080, 1.1), (820, 1330, 1), (300, 700, .8)))
    giay_mau(c, t, .5, 500, 1100, 36); z = kf(t, (a - .1, 0), (a + .1, 1)); 
    dan_nhan(c, t, .3, 480, 530, "NGƯỜI MỚI NÈ!", mau=DO, co=92, den=a); dan_nhan(c, t, a, 470, 530, "BỌC DÙ", mau=NGOC, co=110, den=b); dan_nhan(c, t, b, 470, 530, "5 LÕI", "SHOP GHI", mau="#5C6BC0", co=112, den=d); dan_nhan(c, t, d, 470, 530, "20W", mau="#F08A3C", co=130); toi_goc(c, .4)

def S5(c, t):      # Đời mê tít; Nợ kéo về thực tế, coi đầu cắm
    s1 = luc(1, 0) - .05
    if t < s1:
        m = May(c, kf(t, (0, 1.2), (s1, 1.32, em)), 540, 940)
        with m.lop(.45): nen_mau(c, t, "#FFE3E8", "#FF9FB2", 1, 540, 800)
        with m.lop(1): nv(c, "T", 540, 1960, 1420, t, "om", mat="yeu", dau=8 * math.sin(t * 5), cam=lambda c, x, y: day_dai(c, x + 60, y - 190, 330, 8), bong=False, dt="nhun"); tim_bay(c, t, 480, 1150, 9, 820, 1.2)
        dan_nhan(c, t, luc(0, "Cưới"), 480, 520, "CƯỚI LIỀN!", mau="#F2668B", co=110)
    else:
        u = t - s1; m = May(c, kf(u, (0, 1.12), (.2, 1.0), (9, 1.05, em)), 540, 960, 0, lac(t, s1, .25, 10)); nen(c, m, "phong", 1450, 8)
        with m.lop(1): nv(c, "G", 250, 2010, 1280, t, "chi_phai", mat="nghi", nx=1.5, quay=.4, bong=False); hang(c, "day_tim", 500, 1330 - 500 * (1 - ra(u / .25)), 1000, 1.5 * math.sin(t * 2), neo=(0, 1)); vong_song(c, t, s1 + .3, 610, 1230, 150, DO, 18, .6)
        muc(c, u, .15, 330, 560, "Một đầu Type C", 50); muc(c, u, .45, 330, 665, "Một đầu cho IP 14 trở xuống", 40); muc(c, u, .75, 330, 770, "Dài 1 mét hoặc 2 mét", 46)
    toi_goc(c, .5)

def S6(c, t):      # tối: Đời thề thốt với dây mới, chuông reo là giựt liền
    s1 = luc(1, 0) - .48; m = May(c, kf(t, (0, 1.15), (s1, 1.3, em), (s1 + .15, 1.0), (luc(1, 0), 1.0), (luc(1, 0) + .2, 1.1), (9, 1.14, em)), 540, 960, 0, lac(t, s1 + .06, .5, 30))
    nen(c, m, "phong", 1450, 8, toi=70 if t < s1 else 0); z = t > s1
    with m.lop(1):
        J = nv(c, "T", 330, 1980, 1380, t, "om" if not z else "len_phai", ("om", s1), mat="yeu" if not z else "cuoi", nx=1 if not z else 1.6, ny=1.4 if not z else -1, dau=9 if not z else -8, than=0 if not z else -8, bong=False, cam=lambda c, x, y: day_dai(c, x + 40, y - 170, 300, 8) if not z else None)
        if z: k = nay((t - s1) / .2, 2); X, Y = J["tay"][1]; day_dai(c, X + 20, Y + 60, 380, -40 * k + 14 * tat(t, s1 + .1, .6) * math.sin(t * 40), neo=(.2, .8)); dan(c, dien_thoai("#BFE3EA", p_("M110 170 q0 -30 30 -30 l20 40 -16 16 q10 30 40 44 l16 -16 40 22 q0 30 -30 30 q-94 -20 -100 -106 Z", XANH, 5)), X + 250, Y - 60, .8, 14 + 16 * tat(t, s1, .8) * math.sin(t * 50))
        if t > luc(1, 0) - .1: h = nay((t - luc(1, 0) + .1) / .25, 1.3); nv(c, "G", 850, 2000 + 500 * (1 - h), 1130, t, "chi_trai", mat="soc", nx=-1.4, quay=-.4, bong=False)
    if not z: tim_bay(c, t, 480, 1000, 5, 700); dan_nhan(c, t, luc(0, "hông"), 480, 520, "ANH HỨA!", mau="#F2668B", co=104, den=s1)
    no_sao(c, t, s1 + .05, 500, 640, "GIỰT!", r=190, mau=DO); toi_goc(c, .7)

def S7(c, t):
    def ve(c, k): tam_hinh(c, "hinh", 480, 1160, 500, -3 + 2 * math.sin(t * 2), 1 + .06 * k)
    canh_ket(c, t, ve, luc(0, "ở") - .2, luc(0, "giỏ"), ("NHƯ NGƯỜI YÊU CŨ", "GỬI ĐỨA XÀI DÂY SẠC"), "DÂY BỌC DÙ 20W", nen_="benthanh", co1=78, co2=88)
CANH = [S0, S1, S2, S3, S4, S5, S6, S7]
TIENG = [(0, 0, 0, "no_tram", .9), (0, 0, .05, "tho_dai", .8), (0, 0, "chập", "~vi_cam", .5), (0, 1, (0, -.08), "xuoc_dia", 1.0), (0, 1, .02, "giat_minh", .9, -.4), (0, 1, .14, "bong_no", .8, -.3), (0, 1, ("cuoi", -.1), "de", .5),
         (1, 0, (0, -.05), "chup", .9), (1, 0, "dây", "bop", .9), (1, 0, ("nè", .1), "chit", .6, .3), (1, 1, (0, -.05), "vut", .8, .5), (1, 1, "nắm", "bop2", .8), (1, 1, "giựt", "bat_nay", 1.0), (1, 1, ("giựt", .06), "xe_giay", .8), (1, 1, ("cuoi", -.05), "vit", .6),
         (2, 0, (0, -.12), "vut_cao", .8), (2, 0, .15, "bop", .7), (2, 0, "gập", "rac", .7), (2, 0, "lõi", "tach", .9, -.3), (2, 0, ("lõi", .28), "tach", .9, 0), (2, 0, ("lõi", .56), "tach", .9, .3), (2, 0, "đứt", "rac", 1.0), (2, 0, ("đứt", .05), "no_tram", .7), (2, 0, ("cuoi", -.1), "tho_dai", .6),
         (3, 0, .02, "vut_ngan", .9, .5), (3, 0, .12, "bop2", .7), (3, 0, "rút", "bung_tay", 1.0), (3, 0, ("rút", .12), "len_not", .8), (3, 0, "đừng", "vut_hoat_hinh", .7), (3, 0, ("đừng", .05), "bop", .8), (3, 0, ("đừng", .42), "len_not", .8), (3, 0, ("cuoi", -.05), "bung_tay2", .6),
         (4, 0, (0, -.1), "vut", .9), (4, 0, .2, "lap_lanh", 1.0), (4, 0, .42, "bop", .8), (4, 0, ("bọc", -.08), "vut_ngan", .9), (4, 0, "bọc", "chup", 1.0), (4, 0, "năm", "chup", 1.0, -.3), (4, 0, "hai", "vut2", .7), (4, 0, ("hai", .08), "ding", .9), (4, 0, ("cuoi", -.1), "chuong_gio", .7),
         (5, 0, (0, -.04), "giat_minh", .7), (5, 0, .1, "chuong_gio", .8), (5, 0, "Cưới", "chuong_ban", 1.0), (5, 0, ("Cưới", .1), "vo_tay", .5), (5, 1, (0, -.08), "xuoc_dia", .9), (5, 1, .1, "chup", .8, .2), (5, 1, .4, "chup", .8, .2), (5, 1, .7, "chup", .8, .2), (5, 1, ("cuoi", -.02), "len_not", .7),
         (6, 0, .05, "chuong_gio", .6), (6, 0, ("nữa", -.1), "hit_ha", .7), (6, 1, (0, -.62), "ding", .8, .3), (6, 1, (0, -.5), "ding", .9, .3), (6, 1, (0, -.42), "bat_nay", 1.2), (6, 1, (0, -.4), "bong_no", .9), (6, 1, (0, -.05), "vut_ngan", .8, .5), (6, 1, ("cuoi", .02), "vit", .9), (6, 1, ("cuoi", .2), "ken_buon", .9),
         (7, 0, (0, -.12), "vut", .9), (7, 0, .15, "bop", .8), (7, 0, ("cũ", .05), "cuoi_khuc_khich", .6), (7, 0, ("ở", -.25), "chum_choe", .7), (7, 0, ("ở", -.14), "bong_no", .8), (7, 0, ("giỏ", -.15), "bop", .8), (7, 0, "giỏ", "tien", 1.0), (7, 0, ("cuoi", .1), "cuoi_be", .7)]
NEN_TIENG = {0: ("nen_de", .6), 1: ("nen_de", .2), 6: ("nen_de", .5), 7: ("nen_pho", .4)}
NHAC = {0: "im", 1: "bua", 2: "cang", 3: "vui", 5: "bua", 7: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC, [(moc(6, 1, 0) - .5, moc(6, 1, 0))]); print(TOTAL)
    else: chay()
