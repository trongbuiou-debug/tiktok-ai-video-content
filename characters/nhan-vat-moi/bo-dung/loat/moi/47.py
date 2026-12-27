"""Bút Hồng Hà ngòi kim: "Chữ bò ra khỏi vở". Thế giới vở ô ly, con chữ có chân bỏ trốn. Chỉ dùng ảnh thật của cây bút, không vẽ nhân vật in trên bút."""
import os
NGHI = {(0, 1): .05, (0, 'cuoi'): .25, (1, 'cuoi'): .5, (2, 'cuoi'): .4, (3, 'cuoi'): .3, (4, 'cuoi'): .35, (5, 'cuoi'): .3, (6, 'cuoi'): .3, (7, 'cuoi'): .3, (8, 1): .05, (8, 'cuoi'): .6}
#---
TEM = ("BÚT HỒNG HÀ NGÒI KIM", "47c", "#D9261C")
CHUYEN.update({1: ("tron", 480, 1000, "#FFD84A"), 2: ("pha", lambda A, B, p: lat_trang(A, B, p), .1, .35), 3: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#1B2A5C"), .2, .4), 4: ("chui", 480, 1000), 5: ("quet", 1), 6: ("pha", lambda A, B, p: xe_doi(A, B, p), .05, .4), 7: ("pha", lambda A, B, p: dai_cheo(A, B, p, ("#1F4FB8", "#22264B", "#7A4FC0")), .1, .45), 8: ("pha", lambda A, B, p: lat_trang(A, B, p), .1, .35)})
MU = "#1F4FB8"
def vo_ly(c, dx=0.0): giay_ke(c, -600, -92, 2300, 2500, b=184, x_le=700 - 0, oly=True)
def but(c, ten, x, y, cao, rot=0.0, k=1.0): L = anh_that(ten); dan(c, L, x, y, cao / L.h * k, rot, neo=({"47a": .93, "47b": .06, "47c": .08}[ten], .995))   # ngòi ở (x, y)
@lru_cache(None)
def _chu_dam(s, co, mau, day=0): k = 2; F = ImageFont.truetype("/mnt/project-files/characters/nhan-vat-moi/bo-dung/font/Mali-SemiBold.ttf", int(co * k)); w = int(F.getlength(s) + 60 * k + 2 * day * k); a = Image.new("RGBA", (w, int(co * 1.9 * k) + 2 * day * k), (0, 0, 0, 0)); ImageDraw.Draw(a).text((w / 2, a.height / 2), s, font=F, fill=_hex(mau), anchor="mm", stroke_width=int((3 + day) * k), stroke_fill=_hex(mau)); return Lop(_sk(a), a.width / k, a.height / k)
def con_chu(c, s, x, y, co, t, i=0, mat="soc", chay=1.0, mau=MU, rot=0.0, lat=1, day=0):      # con chữ có chân, chân chạm (x, y)
    w = 15 * (1 if chay else 0); n = 20 * abs(math.sin(t * 15 + i)) * chay; L = _chu_dam(s, co, mau, day); g = lambda q: math.sin(t * 15 + i + q) * chay; c.save(); c.translate(x, y - n); c.scale(lat, 1); c.rotate(rot + 6 * math.sin(t * 15 + i) * chay); h = co * .5
    sv(c, "".join(p_(f"M{X} {-h*.36:.0f} L{X+30*g(q):.0f} {-4-14*max(0,g(q+1.5)):.0f} h{18*lat*lat}", s=mau, v=max(9, co * .055)) for X, q in ((-co * .13, 0), (co * .13, 3.14))) + "".join(p_(f"M{sgn*co*.24:.0f} {-h*.9:.0f} Q{sgn*co*.42:.0f} {-h*1.0-22*g(q)-20:.0f} {sgn*co*.46:.0f} {-h*1.2-30*g(q)-24:.0f}", s=mau, v=max(8, co * .05)) for sgn, q in ((-1, 1), (1, 4))), bong=False)
    dan(c, L, 0, -h * .92 - co * .1); sv(c, g_(mat_vat(mat, nx=.6, mieng=True), f"translate(0 {-h*1.02:.0f}) scale({co/300:.2f})"), bong=False); c.restore()
def M0(c, t):
    b = luc(1, 0, 0) - .08; m = May(c, kf(t, (0, 1.22), (.5, 1.02, em), (b, 1.04), (b + .2, 1.12), (6, 1.18, em)), 480, 980, 0, rung_(t, (0, .35, 12), (b, .3, 14)))
    with m.lop(1):
        vo_ly(c); [c.drawRoundRect(skia.Rect.MakeXYWH(120 + i * 150, 632 + 184 * j, 104, 78), 12, 12, skia.Paint(AntiAlias=True, Color4f=_c4("#C9DBF2", .8), Style=skia.Paint.kStroke_Style, StrokeWidth=5, PathEffect=skia.DashPathEffect.Make([16, 12], 0))) for i in range(5) for j in (0, 1)]
        D = (("a", 210, 1040, 430, -8), ("o", 660, 930, 380, 9), ("g", 850, 1290, 380, 12), ("h", 60, 1470, 380, -14), ("e", 450, 1490, 600, 4))
        for i, (s, x, y, co, r) in enumerate(D): u = max(0, t - .5) * (.5 + .1 * i); con_chu(c, s, x + (x - 400) * .5 * u + 26 * math.sin(t * 6 + i), y + (60 if i in (3, 4) else -40) * u * .5, co, t + .1, i, "soc" if i % 2 else "cuoi", 1, MU if i != 4 else "#D9261C", r)
        if t > b: X = kf(t, (b, 1300), (b + .35, 720)); nv(c, "T", X, 1780, 820, t, "gay_co", mat="gian", nx=-1.2, dt="dung"); sv(c, p_("M0 0 V-420", s=MUC, v=26) + p_("M0 0 V-420", s="#C98B57", v=13) + c_(0, -520, 120, "none", 11, 104) + p_("M-112 -500 Q-60 -330 10 -340 Q80 -340 112 -500", "#FFFFFF", 8, them='fill-opacity=".55"') + "".join(p_(f"M{q} -430 L{q*.4} -350", s="#8A95A3", v=4) for q in (-70, -30, 10, 50)), X - 200, 1420, 1, -24 + 16 * math.sin(t * 12))
    dan_nhan(c, t, -.3, 480, 480, "CHỮ BÒ RA KHỎI VỞ!", mau=DO, co=92, den=b); dan_nhan(c, t, b, 480, 480, "ĐỨNG LẠI!!!", mau=DO, co=130); toi_goc(c, .4)
def S1(c, t):
    d = luc(0, "Bút") - .1; m = May(c, kf(t, (0, 1.14), (.35, 1), (9, 1.05, em)), 480, 960, 0, rung_(t, (.28, .3, 16)))
    with m.lop(1):
        nen_doc(c, "#FFF2B0", "#FFC93C"); tia_xoay(c, t, "#FFF9DC", 480, 930, 16, 12, .85); quang(c, 480, 930, 560, "#FFFFFF", .9)
        for i, (n_, x, y, h, r) in enumerate((("47a", 300, 1290, 830, 6), ("47b", 440, 1310, 860, 0), ("47c", 600, 1290, 830, 4))): q = kf(t, (.06 * i, -1300), (.06 * i + .26, 30, rot_v), (.06 * i + .42, 0, em)); but(c, n_, x, y + q, h, r + 1.2 * math.sin(t * 2.2 + i))
        tan_ra(c, t, .3, 480, 930, 18, 440, 780, "#FFFFFF", 22); giay_mau(c, t, .3, 480, 900, 40); [con_chu(c, s, x, 1640, 170, t, i, "soc", .3) for i, (s, x) in enumerate((("a", 120), ("e", 860)))]
    dan_nhan(c, t, d, 480, 1410, "BÚT HỒNG HÀ 2760", "Bản in Minions, ngòi kim 0.5", mau="#D9261C", co=96); anh_shop(c, t, .5, 1520); lap_lanh(c, t, ((180, 620, 1.1), (820, 700, 1)))
def rot_v(x): return _01(x) ** 2
def S2(c, t):
    n = luc(0, "nên") - .1; d = luc(0, "đứng") - .1; m = May(c, kf(t, (0, 1.9), (n - .05, 2.0), (n + .3, 1.0, em), (9, 1.05, em)), kf(t, (0, 480), (n, 480), (n + .3, 480)), kf(t, (0, 930), (n, 930), (n + .3, 960)), 0, lac(t, d + .1, .25, 12))
    with m.lop(1):
        vo_ly(c)
        if t < n: sv(c, p_("M-80 1010 H500", s=MU, v=6), bong=False); but(c, "47c", 500 + 26 * math.sin(t * 3), 1008, 900, 0)
        else:
            for i, s in enumerate("anvuotru"[:0] or ("n", "g", "o", "a", "n")): q = _01((t - n - .1 - .1 * i) / .3); x = 130 + 176 * i; con_chu(c, s, x + (1 - em(q)) * 700, 1194, 250, t, i, "vui" if t > d else "thuong", (1 - q) if q < 1 else 0)
            for i, s in enumerate(("q", "u", "á")): q = _01((t - d - .1 * i) / .3); con_chu(c, s, 300 + 180 * i + (1 - em(q)) * 700, 1194 + 276, 220, t, i, "vui", (1 - q) if q < 1 else 0) if q > 0 else None
            but(c, "47c", 850, 1000, 460, 10 + 3 * math.sin(t * 4))
    dan_nhan(c, t, .15, 480, 480, "NGÒI KIM 0.5 mm", mau="#D9261C", co=104, den=n); dan_nhan(c, t, n, 480, 480, "CHỮ NÀO RA CHỮ ĐÓ", mau=MU, co=88, den=d); dan_nhan(c, t, d, 480, 480, "NGAY HÀNG THẲNG LỐI", mau=XANH, co=84)
def S3(c, t):
    a, b = luc(0, "dính") - .15, luc(0, "cô") - .1; q = em((t - a + .3) / .5); m = May(c, kf(t, (0, 1.08), (.3, 1), (b, 1.02), (b + .22, 1.12), (9, 1.16, em)), 480, 960, 0, lac(t, a, .3, 10))
    with m.lop(1):
        if t < b: giay_ke(c, -600, -92, 2300, 2500, b=184, nen_="#F3EEDD", oly=True, x_le=700); [con_chu(c, s, x + (480 - x) * .62 * q, 1300, 400, t, i, "met" if t > a else "buon", 0, "#1B1D2E", (-10, 0, 10)[i] * q, 1, int(4 + 24 * q)) for i, (s, x) in enumerate((("e", 160), ("o", 480), ("e", 800)))]
        else:
            full(c, "#2F6B58"); [c.drawRect(skia.Rect.MakeXYWH(-200, y, 1500, 4), skia.Paint(Color4f=_c4("#FFFFFF", .08))) for y in range(100, 1900, 130)]; nv(c, "G", 480, 1900, 1150, t, "om", mat="la_lang" if False else "soc", ny=1); c.save(); c.translate(480, 1360); c.rotate(-3 + 2 * math.sin(t * 6)); giay_ke(c, -300, -150, 600, 420, b=92, x_le=70); [dan(c, _chu_dam(s, 74, "#1B1D2E", 14), -110 + 210 * (i % 2), -70 + 130 * (i // 2)) for i, s in enumerate(("ee", "oeo", "aoe", "ee"))]; c.restore(); [dan(c, chu_to("?", VANG, 190, 16), 190 + 580 * i, 760 + 20 * math.sin(t * 5 + i), nay((t - b - .15 * i) / .3), -14 + 28 * i) for i in (0, 1)]
    dan_nhan(c, t, .1, 480, 480, "NGÒI TO", mau="#5A4A3A", co=120, den=a); dan_nhan(c, t, a, 480, 480, "DÍNH CHÙM!", mau=DO, co=118, den=b); dan_nhan(c, t, b, 480, 480, "TIẾNG NƯỚC NÀO?", mau=DO, co=98)
CHU_E = "M-86 6 H88 Q86 -92 0 -92 Q-96 -90 -96 6 Q-92 98 6 98 Q60 96 88 58"
def S4(c, t):
    a, b = luc(0, "lấp") - .5, luc(0, "Nét", ) if False else gio(SC, 0, "nhỏ", 1) - .35; m = May(c, kf(t, (0, 1.06), (.3, 1), (b, 1.0), (9, 1.04, em)), 480, 960); q = em((t - .5) / max(.4, a + .4 - .5))
    with m.lop(1):
        c.drawRect(skia.Rect.MakeLTRB(-600, -200, 1700, 1000), skia.Paint(Color4f=_c4("#FFDAD0"))); c.drawRect(skia.Rect.MakeLTRB(-600, 1000, 1700, 2600), skia.Paint(Color4f=_c4("#D6F0DF"))); c.drawRect(skia.Rect.MakeLTRB(-600, 994, 1700, 1006), skia.Paint(Color4f=_c4(MUC)))
        k = 1.75; sv(c, p_(CHU_E, s="#1B1D2E", v=26 + 70 * q), 400, 780, k, bong=False); [sv(c, c_(0, 0, 20, "#1B1D2E", 0), 400 + 330 * math.cos(i * 1.3) * (1 - _01((t * 1.2 + i * .3) % 1) * .6), 780 + 190 * math.sin(i * 2.1) * (1 - _01((t * 1.2 + i * .3) % 1) * .6), bong=False) for i in range(6)] if q < 1 else None
        if t > a + .3: sv(c, g_(mat_vat("met"), "scale(1.2)"), 400, 740, 1, bong=False); tich_x(c, 760, 800, 1.7 * nay((t - a - .3) / .3), False)
        e_ = nay((t - b) / .3) if t > b else 0
        if t > b: sv(c, p_(CHU_E, s=MU, v=24), 400, 1240, k * e_, bong=False); sv(c, g_(mat_vat("cuoi", mieng=False), "scale(.95)"), 396, 1170, e_, bong=False); tich_x(c, 760, 1240, 1.7 * nay((t - b - .3) / .3), True); but(c, "47c", 565, 1340, 300, 12) if False else None
        dan(c, nhan("NÉT TO", "", "#5A4A3A", "#FFFFFF", 62, -3), 780, 640); dan(c, nhan("NÉT NHỎ", "", MU, "#FFFFFF", 62, -3), 770, 1080, e_) if e_ > 0 else None
    dan_nhan(c, t, a + .1, 480, 480, "LẤP HẾT LỖ!", mau=DO, co=104, den=b); dan_nhan(c, t, b, 480, 480, "CÒN LỖ, MỚI ĐỌC RA", mau=XANH, co=86); dan(c, dong_nho("Hình minh họa", 26), 480, 1490)
def nap(c, x, y, k=1.0, rot=0.0): sv(c, r_(-44, -330, 88, 330, "#F7FAFF", 40) + p_("M30 -300 V-90", s="#B9D4F5", v=12) + r_(-44, -60, 88, 26, "#BFE0FA", 0, 6), x, y, k, rot)
def S5(c, t):
    a, b, d = 0.0, luc(0, "viết") - .12, luc(0, "xong") - .1; k_ = luc(0, "cụp") - .05; m = May(c, kf(t, (0, 1.05), (.3, 1), (9, 1.03, em)), 480, 960, 0, lac(t, k_, .25, 14))
    with m.lop(1):
        if t < b: full(c, "#D9ECFF"); cham_nen(c, "#BFDDF9", 130, 24); q = em((t - .35) / .35); but(c, "47c", 330, 1240, 800, 0); nap(c, 346 - 120 * q, 1110 + 330 * q, 1, 188 + 14 * q) ; tay_minh(c, 366 - 120 * q, 1330 + 330 * q, 1.7, -30, "nam", "G")
        elif t < d: vo_ly(c); h = _01((t - b) / .8); w = viet(c, "nhẹ tay", 180, 1090, 210, MU, h, f="Mali-SemiBold"); but(c, "47c", 190 + w, 1130 + 10 * math.sin(t * 30) * (h < 1), 640, 4 * math.sin(t * 7)); [dan(c, _bong_bay(i), 250 + 210 * i, 760 - 60 * math.sin(t * 2 + i), .8) for i in ()]
        else: full(c, "#FFE3D6"); cham_nen(c, "#FFCFBC", 130, 24); q = 1 - _01((t - k_ + .16) / .16) ** 2; but(c, "47c", 330, 1240, 800, 0); nap(c, 346 - 60 * q, 1110 + 380 * q, 1, 188 + 8 * q); tay_minh(c, 366 - 60 * q, 1330 + 380 * q, 1.7, -30, "nam", "G"); tan_ra(c, t, k_, 330, 1240, 12, 120, 300, DO, 15); no_sao(c, t, k_, 700, 800, "CỤP!", DO, 150)
    buoc(c, t, [(a, "RÚT NẮP"), (b, "VIẾT NHẸ TAY"), (d, "ĐẬY NẮP")], "#D9261C", y=480, co=100)
def S6(c, t):
    b = luc(0, "phép") - .1; l = luc(0, "luyện") - .12; x_ = luc(0, "tay") - .1; m = May(c, kf(t, (0, 1.06), (.3, 1), (l, 1.02), (l + .18, 1.14), (9, 1.18, em)), 480, 980, 0, lac(t, l, .3, 14))
    with m.lop(1):
        if t < l:
            nen_doc(c, "#3A2F70", "#7A5FD0"); [sv(c, p_("M0 -26 Q4 -4 26 0 Q4 4 0 26 Q-4 4 -26 0 Q-4 -4 0 -26 Z", "#FFF3C4", 0), (i * 233) % 960, 560 + (i * 167) % 800, .5 + .6 * abs(math.sin(t * 3 + i)), bong=False) for i in range(16)]; nv(c, "G", 640, 1700, 900, t, "om", mat="nghi", nx=-1); r = 24 * math.sin(t * 9) if t < b else 60; but(c, "47c", 250, 1330 + (0 if t < b else 30), 640, -14 + r * .4); tay_minh(c, 320, 1150, 1.5, -20, "nam", "G") if False else None
            if t < b: [dan(c, sao4(), 330 + 100 * math.cos(t * 5 + i), 640 + 80 * math.sin(t * 5 + i), .8, t * 90) for i in range(5)]
            else: u = _01((t - b) / .8); [c.drawCircle(320 + 30 * math.sin(i * 2) * u * 3, 650 - 160 * u - i * 14, 40 + 40 * u, skia.Paint(AntiAlias=True, Color4f=_c4("#C9C3E6", .8 * (1 - u)))) for i in range(5)]; tich_x(c, 250, 1000, 1.6 * nay((t - b) / .3), False)
        else: vo_ly(c); [viet(c, "Con sẽ luyện chữ", 60, 670 + 184 * i, 116, MU, _01((t - l - .1 * i) / .3), 0, f="Mali-SemiBold") for i in range(5)]; nv(c, "T", 700, 1900, 760, t, "gay_co", mat="met")
    dan_nhan(c, t, .1, 480, 480, "CHỮ XẤU LÀ DO TAY", mau="#5A3FB0", co=90, den=b); dan_nhan(c, t, b, 480, 480, "BÚT HÔNG CÓ PHÉP", mau=DO, co=92, den=l); dan_nhan(c, t, l, 480, 480, "PHẢI LUYỆN!", mau=DO, co=120)
def S7(c, t):
    P = [luc(0, s) - .1 for s in ("xanh", "đen", "tím")]; n = luc(0, "Nộp") - .1; m = May(c, kf(t, (0, 1.05), (.3, 1), (n, 1.02), (n + .22, 1.1), (9, 1.14, em)), 480, kf(t, (0, 980), (n, 980), (n + .22, 860)))
    with m.lop(1):
        vo_ly(c)
        for i, (s, mm) in enumerate((("Xanh", MU), ("Đen", "#22222E"), ("Tím", "#7A3FC0"))):
            if t > P[i]: h = _01((t - P[i]) / .35); w = viet(c, s, 330, 720 + 276 * i, 230, mm, h, f="Mali-SemiBold"); sv(c, p_("M0 -110 C-70 -20 -84 20 -84 44 C-84 96 -44 122 0 122 C44 122 84 96 84 44 C84 20 70 -20 0 -110 Z", mm) + p_("M-46 40 Q-46 78 -14 90", s="#FFFFFF", v=12) + g_(mat_vat("cuoi", vien="#FFFFFF"), "translate(6 30) scale(.8)"), 190, 710 + 276 * i, nay((t - P[i]) / .3))
        if t > n: sv(c, f'<ellipse cx="0" cy="0" rx="290" ry="130" fill="none" stroke="{DO}" stroke-width="16"/>', 520, 716, nay((t - n) / .3), -3, bong=False)
    dan_nhan(c, t, .1, 480, 480, "3 MÀU MỰC", mau="#22264B", co=112, den=n); dan_nhan(c, t, n, 480, 480, "NỘP BÀI: ĐÚNG MÀU!", mau=DO, co=88)
def S8(c, t):
    k = luc(1, 0) - .05; e = SC_LEN[SC]; n = luc(0, "combo") - .1
    if t >= e - .1: M0(c, 0.0); return
    if t < k:
        m = May(c, kf(t, (0, 1.08), (.3, 1), (9, 1.03, em)), 480, 960)
        with m.lop(1): nen_doc(c, "#FFF2B0", "#FFC93C"); tia_xoay(c, t, "#FFF9DC", 480, 930, 16, 12, .85); [but(c, n_, x, 1240, 720, r + 1.2 * math.sin(t * 2.2 + x)) for n_, x, r in (("47a", 260, 6), ("47b", 390, 0), ("47c", 520, 4))]; [dan(c, nhan(f"{q} CÂY", "", (MU, "#22264B", "#7A3FC0")[i], "#FFFFFF", 62, -4), 770, 720 + 160 * i, nay((t - n - .35 - .35 * i) / .28)) for i, q in enumerate((5, 10, 15)) if t > n + .35 + .35 * i]
        dan_nhan(c, t, .1, 480, 480, "Ở GIỎ HÀNG", mau=DO, co=104); gio_goc(c, t); return
    u = t - k; z = e - k; m = May(c, kf(u, (0, 1.06), (.25, 1), (z - .4, 1.0), (z, 1.22, em)), 480, 980, 0, lac(u, 0, .3, 12))
    with m.lop(1):
        vo_ly(c); [con_chu(c, s, 110 + 184 * i, 1194, 240, t, i, "soc", 0) for i, s in enumerate(("t", "r", "", "n", "g")) if s]; q = u / z; con_chu(c, "o", kf(u, (0, 478), (.25, 478), (z, 1150, em)), 1194 + 330 * em(u / .5), 300, t, 9, "cuoi", 1, "#D9261C")
        nv(c, "T", kf(u, (.3, -300), (.7, 200)), 1800, 700, t, "la_lang", mat="soc", nx=1.3) if u > .3 else None
    dan_nhan(c, u, .05, 480, 480, "CHỮ O TRỐN NỮA KÌA!", mau=DO, co=88)
het([M0, S1, S2, S3, S4, S5, S6, S7, S8])
