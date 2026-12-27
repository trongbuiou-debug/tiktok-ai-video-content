"""Khẩu trang 5D: "Trò chơi của hạt bụi". Cả phim là một trò chơi điện tử ô vuông, người chơi là hạt bụi mịn tìm đường vô mũi."""
import os
NGHI = {(0, "cuoi"): .3, (1, "cuoi"): .25, (2, "cuoi"): .7, (3, "cuoi"): .5, (4, 1): .05, (4, "cuoi"): .3, (5, "cuoi"): .35, (6, "cuoi"): .5, (7, "cuoi"): .3, (8, "cuoi"): .35, (9, 1): .15, (9, "cuoi"): .7}
exec(open(os.environ.get("DAU_PHIM", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/dau_phim.py"), encoding="utf-8").read())
CHUYEN.update({1: ("pha", vo_o, .2, .25), 3: ("doc", 1), 5: ("pha", lambda A, B, p: nhieu_song(A, B, p), .2, .3), 6: ("tron", 480, 900, "#FFD84A"), 8: ("pha", lambda A, B, p: cua_cuon(A, B, p, True), .1, .35), 9: ("pha", vo_o, .2, .3)})
def nhieu_song(A, B, p):                                              # màn hình nhiễu sóng
    a = np.asarray(A if p < .5 else B).copy(); q = 1 - abs(2 * p - 1); rd = np.random.RandomState(int(p * 40))
    for _ in range(int(26 * q)): y = rd.randint(0, 1860); h = rd.randint(10, 90); a[y:y + h] = np.roll(a[y:y + h], rd.randint(-260, 260), 1); a[y:y + h, :, rd.randint(3)] = 255 if rd.rand() < .3 else a[y:y + h, :, 0]
    return Image.fromarray(a)
# ---------- vẽ ô vuông: mọi thứ trong lớp này vẽ ở 1/9 cỡ rồi phóng to không làm mượt ----------
O = 9
def o_vuong(c, f, o=O, x=0, y=0, w=1080, h=1920):
    s = skia.Surface(w // o, h // o); q = s.getCanvas(); q.clear(0); q.scale(1 / o, 1 / o); f(q); c.drawImageRect(s.makeImageSnapshot(), skia.Rect.MakeXYWH(x, y, w // o * o, h // o * o), skia.SamplingOptions(skia.FilterMode.kNearest), None)
def hinh_so(khoa, dong, mau, k=9):                                    # hình vẽ bằng chữ: mỗi ký tự một ô
    def f(q):
        for j, d in enumerate(dong):
            for i, a in enumerate(d):
                if a in mau: q.drawRect(skia.Rect.MakeXYWH(i * k, j * k, k + .3, k + .3), skia.Paint(Color4f=_c4(mau[a])))
    return ve_lop(("so", khoa), len(dong[0]) * k, len(dong) * k, f, k=1)
@lru_cache(None)
def _cs(s, co, mau, vien): k = 1; f = pfont(co / 4); w = int(f.getlength(s) + 12); a = Image.new("L", (w, int(co / 4 * 1.6)), 0); ImageDraw.Draw(a).text((w / 2, a.height / 2), s, font=f, fill=255, anchor="mm"); a = a.point(lambda v: 255 if v > 112 else 0); v = a.filter(ImageFilter.MaxFilter(3)); o = Image.new("RGBA", a.size, _hex(vien)); o.putalpha(v); q = Image.new("RGBA", a.size, _hex(mau)); q.putalpha(a); d = Image.new("RGBA", (a.width, a.height + 2), (0, 0, 0, 0)); d.alpha_composite(o, (0, 2)); d.alpha_composite(o); d.alpha_composite(q); im = d.resize((d.width * 8, d.height * 8), Image.NEAREST); return Lop(_sk(im), d.width * 4, d.height * 4)
def cso(c, s, x, y, co=90, mau="#FFFFFF", vien="#1B1240", k=1.0, rot=0, mo=1.0): dan(c, _cs(s, co, mau, vien), x, y, k, rot, mo=mo)
def bang(c, t, t0, s, y=520, mau="#FF3D6E", co=100, den=9e9):        # bảng thông báo kiểu máy trò chơi
    if not t0 <= t < den: return
    k = min(1, int((t - t0) / .05 + 1) / 4); w = _cs(s, co, "#FFFFFF", "#1B1240").w + 84; h = co * 1.66
    for d, m in ((0, "#1B1240"), (12, "#FFFFFF"), (24, mau)): c.drawRect(skia.Rect.MakeLTRB(480 - w / 2 * k + d, y - h / 2 + d, 480 + w / 2 * k - d, y + h / 2 - d), skia.Paint(Color4f=_c4(m)))
    if k == 1: cso(c, s, 480, y, co)
# bụi mịn: cục gai tròn, mắt láu
def bui(c, x, y, k, t, mat="lau", noi=None, rot=0):
    def f(q):
        q.save(); q.translate(200, 200); g = 6 * math.sin(int(t * 8) / 8 * 9); [sv(q, p_("M0 -118 L26 -166 L-26 -166 Z", "#6B5B95", 14), rot=a + g, bong=False) for a in range(0, 360, 36)]; sv(q, c_(0, 0, 126, "#8E7CC3", 16) + c_(-46, -50, 26, "#B9A9E6", 0, 18), bong=False)
        n = noi_muc("T", GT) if noi is None else noi
        for s in (-1, 1):
            if mat == "thua": sv(q, p_(f"M{s*48-20} -34 L{s*48+20} 6 M{s*48+20} -34 L{s*48-20} 6", s="#1B1240", v=16), bong=False)
            elif mat == "so": sv(q, c_(s * 48, -16, 36, "#FFFFFF", 10) + c_(s * 48, -8, 10, "#1B1240", 0), bong=False)
            else: sv(q, c_(s * 48, -12, 32, "#FFFFFF", 10) + c_(s * 48 + 10, -6, 14, "#1B1240", 0) + p_(f"M{s*48-36} {-38-s*8} L{s*48+36} {-38+s*8}", s="#1B1240", v=18), bong=False)
        sv(q, p_(f"M-40 42 H40 L26 {58+50*n:.0f} H-26 Z", "#FF5C8A", 12) if n > .15 else p_("M-34 52 Q6 78 40 46" if mat == "lau" else "M-30 66 Q0 40 30 66", s="#1B1240", v=14), bong=False); q.restore()
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); o_vuong(c, f, 10, -200, -200, 400, 400); c.restore()
def nen_so(c, t, tren, duoi, dat=None, mdat="#3B2A6B", troi=1.0):    # nền xếp dải màu, nhà cửa ô vuông trôi ngang
    n = 14
    for i in range(n): a, b = _hex(tren), _hex(duoi); u = i / (n - 1); c.drawRect(skia.Rect.MakeXYWH(-600, -300 + i * 160, 2400, 162), skia.Paint(Color=skia.Color(*[int(a[z] + (b[z] - a[z]) * u) for z in range(3)])))
    rd = random.Random(5)
    for lop, (mm, v, h0) in enumerate((("#5B4B9A", 40, 700), ("#43357C", 90, 480))):
        for i in range(12): w = 9 * rd.randint(12, 24); h = 9 * rd.randint(h0 // 18, h0 // 9); x = (i * 190 - t * v * troi) % 2280 - 400; y = (dat or 1500) - h; c.drawRect(skia.Rect.MakeXYWH(int(x / 9) * 9, y, w, h), skia.Paint(Color4f=_c4(mm))); [c.drawRect(skia.Rect.MakeXYWH(int(x / 9) * 9 + 18 + 45 * a, y + 27 + 63 * b, 18, 27), skia.Paint(Color4f=_c4("#FFD84A" if (a * 7 + b * 3 + i) % 4 == 0 else "#2D2360"))) for a in range(int(w / 45)) for b in range(min(9, int(h / 63)))]
    if dat:
        c.drawRect(skia.Rect.MakeLTRB(-600, dat, 1800, 2600), skia.Paint(Color4f=_c4(mdat)))
        for i in range(24): x = int(((i * 108 - t * 240 * troi) % 2592 - 600) / 9) * 9; c.drawRect(skia.Rect.MakeXYWH(x, dat, 99, 36), skia.Paint(Color4f=_c4("#7BE07B"))); c.drawRect(skia.Rect.MakeXYWH(x, dat + 90 + 54 * (i % 3), 45, 18), skia.Paint(Color4f=_c4("#5B4B9A")))
def thanh_tren(c, t, man, mang=3, diem=0):                            # thanh thông tin trò chơi, nằm dưới phụ đề
    cso(c, man, 190, 1420, 58, "#FFD84A"); [dan(c, _tim_o(), 660 + 74 * i, 1420, .9, mo=1 if i < mang else .22) for i in range(3)]
@lru_cache(None)
def _tim_o(): return hinh_so("tim", [".##.##.", "#o##ooo", "#oooooo", "#oooooo", ".#oooo.", "..#oo..", "...o..."], {"#": "#FF7A9C", "o": "#FF3D6E"}, 9)
def quet_dong(c, a=.10):                                              # vạch quét màn hình cũ
    q = skia.Paint(Color4f=_c4("#000000", a)); [c.drawRect(skia.Rect.MakeXYWH(0, y, 1080, 4), q) for y in range(0, 1920, 12)]
# gương mặt to nhìn thẳng (Nợ) vẽ bằng nv rồi ép ô vuông mịn
def mat_no(c, t, x, y, cao, mat="vui", o=6, who="G", dang="", **k): o_vuong(c, lambda q: nv(q, who, x, y, cao, t, dang, mat=mat, bong=False, vien_bong=False, **k), o)

def S0(c, t):                       # bụi áp sát ống kính, lùi ra thấy sợi tóc khổng lồ
    a = luc(0, "nhỏ", 0) - .1; g = luc(0, "ba", 0) - .1; z = kf(t, (0, 2.5), (a - .15, 2.3, em), (a + .3, 1.0), (9, 1.03, em)); m = May(c, z, 480 + 60 / z, kf(t, (0, 870), (a - .15, 870), (a + .3, 960)))
    with m.lop(.6): nen_so(c, t, "#20184F", "#7B3FA0", 1560, troi=1)
    with m.lop(1):
        q = em((t - a) / .3)
        if q > 0:
            X = 1300 - 600 * ra((t - a) / .4); o_vuong(c, lambda q_: sv(q_, p_(f"M{X} -200 C{X+90} 500 {X-70} 1100 {X+30} 2200 L{X+470} 2200 C{X+370} 1100 {X+530} 500 {X+440} -200 Z", "#5A3A2A", 18) + "".join(p_(f"M{X+30} {y} Q{X+230} {y+90} {X+430} {y-10}", s="#7A5238", v=16) for y in range(-60, 2100, 170)), bong=False), 9)
        bui(c, 480 - 210 * q, 870 + 60 * q + 16 * math.sin(t * 5), 1.35 - .55 * q, t); [bui(c, 480 - 210 * q + dx, 930 + dy + 20 * math.sin(t * 4 + dx), .22, t + dx, noi=0) for dx, dy in ((-190, 260), (30, 330), (-90, -270), (150, -230))] if q > .5 else None
    if t < a - .1: cso(c, "BẤM ĐỂ CHƠI", 480, 1330, 84, "#FFD84A") if t % .5 < .34 else None
    if t > a: cso(c, "SỢI TÓC", 800, 640, 66, "#FFFFFF", k=nay((t - a - .2) / .2)); cso(c, "BỤI MỊN", 250, 1180, 70, "#FFD84A", k=nay((t - a - .1) / .2))
    bang(c, t, g, "NHỎ HƠN 30 LẦN", 1330, "#FF3D6E", 78); quet_dong(c)
def lo_mui(c, t, x, y, k=1.0):                                        # hai lỗ mũi như hai cửa hang
    b = p_("M-400 200 C-420 -40 -220 -120 -130 -200 C-80 -330 80 -330 130 -200 C220 -120 420 -40 400 200 C300 330 150 300 0 250 C-150 300 -300 330 -400 200 Z", "#FFD9BE", 18) + p_("M-60 -230 Q-20 -290 40 -280", s="#FFF3E6", v=22) + "".join(c_(s * 200, 120, 112, "#5B2B3A", 14, 78) + c_(s * 200, 140, 74, "#2E1220", 0, 46) for s in (-1, 1)); o_vuong(c, lambda q: sv(q, b, x, y, k, bong=False), 9)
def S1(c, t):                       # bản đồ nhiệm vụ: cái mũi là hang cuối
    e = luc(0, "mũi") - .1; m = May(c, kf(t, (0, 1.05), (e, 1.0, em), (9, 1.12, em)), 540, 960)
    with m.lop(1):
        nen_so(c, t, "#FF9A6B", "#FFD98A", None); lo_mui(c, t, 480, 1010, 1.05 + .03 * math.sin(t * 5))
        P = [(140, 1380), (250, 1300), (330, 1200), (300, 1130)]
        for i in range(12): u = i / 11; x = 120 + 170 * u + 60 * math.sin(u * 4); y = 1450 - 320 * u; c.drawRect(skia.Rect.MakeXYWH(int(x / 9) * 9, int(y / 9) * 9, 27, 27), skia.Paint(Color4f=_c4("#FFFFFF"))) if t * 14 > i else None
        u = em((t - .4) / 1.3); bui(c, 120 + 170 * u + 60 * math.sin(u * 4), 1430 - 300 * u, .42, t)
    if t > e: k = 1 + .1 * math.sin(t * 14); sv(c, p_("M-30 -90 H30 V0 H76 L0 86 L-76 0 H-30 Z", "#FF3D6E", 14), 290, 930 + 20 * math.sin(t * 9), k)
    bang(c, t, .1, "NHIỆM VỤ: LỖ MŨI", 520, "#7B3FA0", 78); quet_dong(c)
def chay_ngang(c, t, v): nen_so(c, t, "#58C6F2", "#BDEBFF", 1330, "#7A4A2A", v)
def S2(c, t):                       # màn 1: bay thẳng vô
    k = luc(0, "không") - .1; b = luc(0, "bay") - .1; h = luc(0, "luôn"); L = lac(t, h + .1, .3, 12); m = May(c, 1, 540, 960, 0, L)
    with m.lop(1):
        chay_ngang(c, t if t < h else h, 1.6); mat_no(c, t, 690, 1910, 1250, "vui" if t < h + .1 else "soc", dang="xoe" if t > h else "", nx=-1.5)
        x = kf(t, (0, -200), (k, 170), (b, 190, em), (h + .1, 610, vo)); y = 900 + 26 * math.sin(t * 6) * (t < b) + 20 * em((t - b) / .5)
        if t < h + .12: bui(c, x, y, .62 - .42 * vo((t - b) / max(.1, h - b)), t); [c.drawRect(skia.Rect.MakeXYWH(x - 130 - 60 * j, y - 40 + 36 * j, 60, 9), skia.Paint(Color4f=_c4("#FFFFFF"))) for j in range(3)] if t > b else None
    if t < h + .1: bang(c, t, .05, "MÀN 1: KHÔNG CHE", 520, "#2FAE66", 78)
    else: bang(c, t, h + .1, "VÔ TỚI NƠI! +100", 520, "#FFB020", 78)
    thanh_tren(c, t, "MÀN 1", 3); quet_dong(c)
def khau_trang(x, y, k, ho=1.0, mau="#7FC4E8"):                       # khẩu trang vẽ phủ lên mặt nhìn thẳng; ho: độ hở
    d = 46 * ho; return g_(p_(f"M{-232} {-20-d*.2} Q0 {-130+d*1.3} 232 {-20-d*.2} L{214+d*.6} 118 Q0 {232} {-214-d*.6} 118 Z", mau, 12) + p_("M-190 26 Q0 -20 190 26 M-184 70 Q0 40 184 70 M-160 116 Q0 110 160 116", s="#FFFFFF", v=9), f"translate({x} {y}) scale({k})")
def mat_deo(c, t, ho, mat="vui", x=480, y=2150, cao=1700, nx=0):       # Nợ đeo khẩu trang, nhìn thẳng
    J = {}
    def f(q): J.update(nv(q, "G", x, y, cao, t, "", mat=mat, bong=False, vien_bong=False, nx=nx, noi=0))
    o_vuong(c, f, 6); X, Y = J["dau"]; k = cao / 1700; o_vuong(c, lambda q: sv(q, khau_trang(X, Y + 118 * k, 1.0 * k, ho) + p_(f"M{X-226*k} {Y+96*k} Q{X-300*k} {Y+60*k} {X-318*k} {Y+10*k} M{X+226*k} {Y+96*k} Q{X+300*k} {Y+60*k} {X+318*k} {Y+10*k}", s="#FFFFFF", v=12), bong=False), 6); return X, Y
def S3(c, t):                       # màn 2: đập vô vải thì văng, rồi lách cửa hông
    d = luc(0, "dày") - .2; h = luc(0, "cửa") - .1; e = luc(0, "hông"); m = May(c, kf(t, (0, 1.0), (h, 1.02, em), (h + .25, 1.45), (9, 1.5, em)), kf(t, (h, 540), (h + .25, 760)), kf(t, (h, 960), (h + .25, 1010)))
    with m.lop(1):
        nen_so(c, t, "#7A4BD8", "#F29AC4", None, troi=.6); X, Y = mat_deo(c, t, 1.0, "vui" if t < h else "soc", y=2120, cao=1550, nx=1.2 if t > h else 0); k = 1550 / 1700
        if t < h: q = abs(math.sin((t - d) * 7)) if t > d else 1; x, y = X + 30, 1390 - 60 + 260 * q * (t > d) - 0; bui(c, X, Y + 270 + 170 * q, .55, t, mat="lau"); (no_sao(c, t % .449, 0, X + 150, Y + 250, "BỤP", VANG, 90) if t > d and q < .35 else None)
        else: u = em((t - h) / max(.3, e - h + .15)); x = X + 560 - 330 * u; bui(c, x, Y + 250 - 150 * u, .46 - .20 * u, t); [c.drawRect(skia.Rect.MakeXYWH(X + 250 + 40 * i, Y + 90 + 34 * i, 27, 27), skia.Paint(Color4f=_c4("#FFFFFF", .9))) for i in range(5)] if int(t * 8) % 2 else None
    bang(c, t, .05, "MÀN 2: ĐEO HỞ", 520, "#7B3FA0", 84, den=h); bang(c, t, h, "ĐI CỬA HÔNG!", 520, "#FF3D6E", 92); thanh_tren(c, t, "MÀN 2", 2); quet_dong(c)
def S4(c, t):                       # soi hai chỗ hở, rồi ví cửa sổ
    s = luc(1, "sống") - .1; b = luc(1, "hai") - .1; k = luc(1, "Khóa") - .1; c_so = gio(4, 1, "cửa", 2) - .1
    if t < k:
        m = May(c, kf(t, (0, 1.35), (s, 1.35), (s + .2, 1.5), (b, 1.5), (b + .2, 1.2), (9, 1.22)), 540, kf(t, (0, 900), (s, 880), (b, 880), (b + .2, 1000)))
        with m.lop(1):
            nen_so(c, t, "#7A4BD8", "#F29AC4", None, troi=.2); X, Y = mat_deo(c, t, 1.0 + .1 * math.sin(t * 5), "soc", y=2120, cao=1550)
            for t0, P in ((s, ((0, 34),)), (b, ((-235, 120), (235, 120)))):
                if t > t0: [sv(c, f'<circle r="74" fill="none" stroke="#FF3D6E" stroke-width="18" stroke-dasharray="36 18"/>', X + x, Y + y, nay((t - t0) / .25, 2.4), t * 90, bong=False) for x, y in P]
        bang(c, t, s, "HỞ SỐNG MŨI", 520, "#FF3D6E", 88, den=b); bang(c, t, b, "HỞ HAI BÊN MÁ", 520, "#FF3D6E", 88); quet_dong(c); return
    u = t - k; m = May(c, kf(t, (k, 1.0), (c_so, 1.02, em), (c_so + .2, 1.12), (9, 1.15)), kf(t, (c_so, 540), (c_so + .2, 600)), 960)
    with m.lop(1):
        nen_so(c, t, "#58C6F2", "#BDEBFF", 1420, "#7A4A2A", .1)
        nha = p_("M60 760 L480 470 L900 760 Z", "#E8553F", 18) + r_(120, 750, 720, 680, "#FFE9BE", 0, 18) + r_(230, 960, 230, 470, "#9A5A32", 0, 18) + r_(560, 900, 220, 230, "#5FB8E0", 0, 18); o_vuong(c, lambda q: sv(q, nha, bong=False), 9)
        o_vuong(c, lambda q: sv(q, r_(300, 1140, 90, 80, "#FFD84A", 0, 14) + p_("M320 1140 V1110 Q345 1080 370 1110 V1140", s="#1B1240", v=14) if t < 99 else "", bong=False), 9)
        g = ra((t - c_so) / .25); o_vuong(c, lambda q: sv(q, r_(560 - 112 * g, 900, 110, 230, "#C98B57", 0, 14) + r_(670 + 112 * g, 900, 110, 230, "#C98B57", 0, 14), bong=False), 9)
        if t > c_so: [bui(c, 1250 - 580 * em((t - c_so - .12 * i) / .6), 700 + 300 * em((t - c_so - .12 * i) / .6) + 20 * i, .30, t + i, noi=0) for i in range(3)]
    cso(c, "ĐÃ KHÓA", 345, 880, 58, "#2FAE66", "#FFFFFF", nay((u - .2) / .2)); bang(c, t, c_so, "QUÊN CỬA SỔ!", 520, "#FF3D6E", 92); quet_dong(c)
def S5(c, t):                       # còi báo trùm cuối
    k = luc(0, "Khoan") - .1; r = luc(0, "trùm") - .1; L = lac(t, r, .9, 14); m = May(c, kf(t, (0, 1), (k, 1), (k + .15, 1.12), (9, 1.18, em)), 540, 960, 0, L)
    with m.lop(1):
        nen_so(c, t if t < k else k, "#2A0F2E", "#C22B4E", 1480, "#1B1240", 1.5 if t < k else 0)
        if t > r:
            q = em((t - r) / 1.2); c.save(); c.translate(700, 1480); im = anh_that("34"); s = 780 / 1000 * (.75 + .25 * q); c.translate(0, 0); p = skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(10, 6, 24, 255), skia.BlendMode.kSrcIn), Alphaf=.96); c.scale(s, s); c.drawImageRect(im.im, skia.Rect.MakeXYWH(-im.w / 2 - 60, -im.h, im.w, im.h), LAY_, p); [c.drawRect(skia.Rect.MakeXYWH(x, -620, 110, 36), skia.Paint(Color4f=_c4("#FFD84A"))) for x in (-230, 20)] if t % .4 < .3 else None; c.restore()
        bui(c, 230 - 40 * em((t - r) / .4), 1290 + (0 if t < k else -30 * abs(math.sin(t * 12))), .72, t, mat="lau" if t < k else "so")
    if t < r: bang(c, t, .05, "MÀN 3", 520, "#7B3FA0", 110)
    elif t % .36 < .25: bang(c, r, r - .5, "! TRÙM CUỐI !", 520, "#FF3D6E", 104)
    c.drawRect(skia.Rect.MakeWH(1080, 1920), skia.Paint(Color4f=_c4("#FF1E3C", .22 * (math.sin(t * 14) > 0) * (t > r)))); quet_dong(c)
def S6(c, t):                       # món hàng thật rớt xuống, thẻ thông số
    l = luc(0, "ba") - .1; o = luc(0, "ôm") - .15; d = luc(0, "Đóng") - .1; L = lac(t, .3, .35, 16); m = May(c, kf(t, (0, 1.0), (o, 1.03, em), (o + .2, 1.0), (d, 1.02, em)), 540, 960, 0, L)
    with m.lop(1):
        nen_so(c, t, "#1C2C7A", "#58C6F2", 1500, "#1B1240", .3)
        for i in range(16): a = i * math.pi / 8 + int(t * 6) * .13; p = skia.Path(); p.moveTo(480, 940); p.lineTo(480 + 1500 * math.cos(a), 940 + 1500 * math.sin(a)); p.lineTo(480 + 1500 * math.cos(a + .19), 940 + 1500 * math.sin(a + .19)); p.close(); c.drawPath(p, skia.Paint(Color4f=_c4("#FFFFFF", .13)))
        y, q = rot_nay(t, 0, -1500, .3)
        if t < d: hang(c, "34", 480, 1500 + y, 830, sy=1 - .5 * abs(q) * (q < 0), neo=(.5, 1))
        else:
            u = t - d; X, Y = 480, 0; J = {}
            o_vuong(c, lambda q_: J.update(nv(q_, "G", 480, 2120, 1550, t, "", mat="vui", bong=False, vien_bong=False, noi=0)), 6); X, Y = J["dau"]; o_vuong(c, lambda q_: sv(q_, p_(f"M{X-210} {Y+96} Q{X-280} {Y+60} {X-292} {Y+10} M{X+210} {Y+96} Q{X+280} {Y+60} {X+292} {Y+10}", s="#E6EDF2", v=12) + g_(p_("M0 -92 C70 -70 160 -20 214 40 C216 110 170 170 90 206 Q0 236 -90 206 C-170 170 -216 110 -214 40 C-160 -20 -70 -70 0 -92 Z", "#FFFFFF", 12) + p_("M0 -84 V214", s="#C9D6DF", v=9) + p_("M-196 60 Q-110 110 -84 196 M196 60 Q110 110 84 196", s="#DCE5EC", v=8), f"translate({X} {Y+112}) scale({.92 * nay(u / .25):.3f})"), bong=False), 6)
            for i, (dx, dy) in enumerate(((-420, 60), (430, 120), (-400, 330), (400, 350))): v = (t * 1.3 + i * .23) % 1; bui(c, X + dx * (1.25 - .55 * min(1, v * 1.6)) if v < .6 else X + dx * (.7 + (v - .6) * 1.6), Y + dy + 90 * (v > .6) * (v - .6), .26, t + i, "so", 0)
    if t < d: bang(c, t, l, "3 LỚP", 1390, "#2FAE66", 88, den=o); bang(c, t, o, "DÁNG ÔM MẶT", 1390, "#2FAE66", 84)
    else: bang(c, t, d, "ĐÓNG CỬA HÔNG!", 520, "#2FAE66", 88)
    dan(c, dong_nho("Ảnh thật, thông tin theo bao bì" if t < d else "Hình minh họa", 26), 480, 1490, em((t - .5) / .2)); quet_dong(c, .06)
def S7(c, t):                       # hướng dẫn: ba bước trên mặt Đời rồi thử thổi
    a, b, d, e = luc(0, "phủ") - .15, luc(0, "móc") - .1, luc(0, "vuốt") - .1, luc(0, "Thổi") - .1; m = May(c, kf(t, (0, 1.12), (.3, 1.0), (e, 1.0), (e + .2, 1.14), (9, 1.17, em)), 540, kf(t, (0, 960), (e, 960), (e + .2, 1030)))
    with m.lop(1):
        nen_so(c, t, "#2FB6A0", "#D6F7C8", None, troi=.2); J = {}; mm = "vui" if t < e else "nghi"; o_vuong(c, lambda q: J.update(nv(q, "T", 480, 2150, 1560, t, "", mat=mm, bong=False, vien_bong=False, noi=0)), 6); X, Y = J["dau"]
        q = ra((t - a) / .35); yk = Y + 112 + 700 * (1 - q); g = em((t - b) / .25); sv_ = lambda qz: sv(qz, (p_(f"M{X-205} {yk-16} Q{X-205-90*g} {yk-50*g} {X-205-96*g} {yk-100*g} M{X+205} {yk-16} Q{X+205+90*g} {yk-50*g} {X+205+96*g} {yk-100*g}", s="#E6EDF2", v=12)) + g_(p_("M0 -92 C70 -70 160 -20 214 40 C216 110 170 170 90 206 Q0 236 -90 206 C-170 170 -216 110 -214 40 C-160 -20 -70 -70 0 -92 Z", "#FFFFFF", 12) + p_("M0 -84 V214", s="#C9D6DF", v=9), f"translate({X} {yk}) scale({.92 + .03 * math.sin(t * 9) * (t > e)})"), bong=False); o_vuong(c, sv_, 6) if t > a else None
        if d < t < e: u = em((t - d) / .6); [tay_minh(c, X + s * (300 - 30 * u), Y + 160 + 90 * u, 1.45, s * 62 - s * 90 if False else -s * 70, "xoe", "T") for s in (-1, 1)]
        if t > e: [c.drawRect(skia.Rect.MakeXYWH(X + s * (240 + 40 * i + 60 * ((t * 2) % 1)), Y + 40 + 30 * i, 45, 12), skia.Paint(Color4f=_c4("#FFFFFF"))) for s in (-1, 1) for i in range(4)] if t % .4 < .3 else None
    for i, (t0, s) in enumerate(((a, "PHỦ MŨI, CẰM"), (b, "MÓC QUAI"), (d, "VUỐT SÁT MÁ"))): bang(c, t, t0, f"{i+1}. {s}", 520, "#1C2C7A", 84, den=(b, d, e)[i])
    bang(c, t, e, "THỔI THỬ XEM LỌT?", 520, "#FF3D6E", 76); quet_dong(c)
def S8(c, t):                       # đồng hồ hạn dùng, và cánh cửa hóa chất khóa
    b = luc(1, 0) - .05; d = luc(1, "Còn") - .1
    if t < b:
        m = May(c, 1 + .03 * t)
        with m.lop(1): nen_so(c, t, "#FFB55A", "#FFE9A8", 1500, "#7A4A2A", .1); [(c.drawRect(skia.Rect.MakeXYWH(90 + 117 * i, 640, 99, 117), skia.Paint(Color4f=_c4("#FFFFFF" if t * 5 < i + .5 else "#B5D3A0"))), cso(c, ("T2", "T3", "T4", "T5", "T6", "T7", "CN")[i], 140 + 117 * i, 700, 46, "#1B1240", "#FFFFFF")) for i in range(7)]; bui(c, 480, 1130 + 30 * abs(math.sin(t * 7)) * -1, 1.0, t)
        bang(c, t, .1, "1 CÁI = 1 TUẦN?", 520, "#FFB020", 88); quet_dong(c); return
    if t < d:
        m = May(c, kf(t, (b, 1.15), (b + .2, 1.0), (d, 1.03, em)), 540, 960, 0, lac(t, b, .3, 12))
        with m.lop(1): nen_so(c, t, "#FF7A9C", "#FFD0DC", 1500, "#7B3FA0", .1); mat_no(c, t, 560, 1960, 1250, "gian", dang="chi_trai"); o_vuong(c, lambda q: sv(q, g_(p_("M0 -92 C70 -70 160 -20 214 40 C216 110 170 170 90 206 Q0 236 -90 206 C-170 170 -216 110 -214 40 C-160 -20 -70 -70 0 -92 Z", "#D9D2B0", 12) + c_(-80, 60, 34, "#A89B6A", 0, 24) + c_(70, 120, 44, "#A89B6A", 0, 28) + c_(20, 10, 20, "#A89B6A", 0) + p_("M-60 250 q14 40 0 70 M60 250 q14 40 0 70", s="#5FB8E0", v=16), "translate(200 1010) scale(.72) rotate(-14)"), bong=False), 9)
        bang(c, t, b, "ẨM, DƠ = THAY!", 520, "#FF3D6E", 96); quet_dong(c); return
    m = May(c, kf(t, (d, 1.0), (9, 1.05, em)))
    with m.lop(1):
        nen_so(c, t, "#33401A", "#A8C23A", 1500, "#1B1240", 0); o_vuong(c, lambda q: sv(q, r_(190, 640, 580, 860, "#6B7488", 0, 20) + r_(250, 700, 460, 800, "#495066", 0, 16) + p_("M480 780 L640 1050 H320 Z", "#FFD84A", 20) + p_("M480 860 V960 M480 1000 V1006", s="#1B1240", v=34) + r_(640, 1130, 45, 130, "#FFD84A", 0, 12), bong=False), 9)
        for i in range(6): u = (t * .5 + i / 6) % 1; o_vuong(c, lambda q, i=i, u=u: q.drawCircle(220 + 110 * i, 1450 - 700 * u, 60 + 60 * u, skia.Paint(Color4f=_c4("#D4EE5A", .5 * (1 - u)))), 9)
        bui(c, 800, 1330 + 14 * math.sin(t * 6), .5, t, "lau", 0)
    bang(c, t, d + .1, "KHÓI HÓA CHẤT", 520, "#1B1240", 84); bang(c, t, luc(1, "chuyên") - .1, "LOẠI CHUYÊN DỤNG", 1390, "#FF3D6E", 72); quet_dong(c)
def S9(c, t):                       # hết trò: bụi khóc, rồi hiện nút giỏ hàng, chọn màn
    b = luc(1, 0) - .08; n = luc(1, "Còn") - .1; e = SC_LEN[9]; z0 = e - .42
    if t < b:
        full(c, "#120B2E"); bui(c, 480, 960, 1.15, t, "thua"); [c.drawRect(skia.Rect.MakeXYWH(480 + s * 60 - 9, 960 + 400 * ((t * 1.2 + (s > 0) * .4) % 1), 18, 36), skia.Paint(Color4f=_c4("#58C6F2"))) for s in (-1, 1)]; cso(c, "THUA RỒI", 480, 560, 150, "#FF3D6E"); cso(c, "CHƠI LẠI?", 480, 1360, 84, "#FFD84A") if t % .5 < .35 else None; quet_dong(c); return
    if t > z0: q = _01((t - z0) / .4); S0(c, 0.0) if q > .4 else full(c, "#20184F"); o = max(1, int(60 * (1 - abs(2 * q - 1)))); return
    m = May(c, kf(t, (b, 1.2), (b + .3, 1.0), (9, 1.03, em)))
    with m.lop(1):
        nen_so(c, t, "#1C2C7A", "#7B3FA0", 1500, "#1B1240", .4)
        if t < n: hang(c, "34", 480, 1290, 720, neo=(.5, 1), k=nay((t - b) / .3)); cso(c, "COMBO 200 CÁI", 480, 520, 100, "#FFD84A", k=nay((t - b - .3) / .2))
        else:
            for i, (s, mm) in enumerate((("MÀN 1: KHÔNG ĐEO", "#FF3D6E"), ("MÀN 2: ĐEO HỞ", "#FFB020"), ("MÀN 3: ĐEO KÍN", "#2FAE66"))): bang(c, t, n + .1 * i, s, 760 + 200 * i, mm, 78)
            y = 760 + 200 * (int((t - n) * 3) % 3); cso(c, ">", 80, y, 100, "#FFD84A"); cso(c, "BẠN Ở MÀN MẤY?", 480, 560, 84, "#FFFFFF")
    keu_mua(c, t, luc(1, "giỏ") - .1, 430, 1390) if t < n else None; quang_cao(c); quet_dong(c)
het([S0, S1, S2, S3, S4, S5, S6, S7, S8, S9])
