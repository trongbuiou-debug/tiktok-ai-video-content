"""Đèn selfie kẹp: "Gấu trúc trong điện thoại". Truyện tranh trắng đen có chấm lưới; bật đèn lên mới có màu. Ô cảm biến là đám đói ăn ánh sáng."""
import os
NGHI = {(0, 1): .05, (0, "cuoi"): .4, (1, "cuoi"): .35, (2, "cuoi"): .3, (3, "cuoi"): .35, (4, 1): .05, (4, "cuoi"): .45, (5, "cuoi"): .5, (6, "cuoi"): .5, (7, "cuoi"): .35, (8, 1): .05, (8, "cuoi"): .5, (9, "cuoi"): .7}
exec(open(os.environ.get("DAU_PHIM", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/dau_phim.py"), encoding="utf-8").read())
CHUYEN.update({1: ("pha", lambda A, B, p: khung_truyen(A, B, p), .1, .35), 2: ("chui", 500, 1060), 3: ("pha", lambda A, B, p: vo_o(A, B, p), .15, .35), 4: ("pha", lambda A, B, p: xe_doi(A, B, p), .05, .4), 5: ("pha", lambda A, B, p: loe(A, B, p, (0, 0, 0)), .12, .3), 6: ("pha", lambda A, B, p: loe(A, B, p), .08, .4), 7: ("pha", lambda A, B, p: khung_truyen(A, B, p), .1, .3), 8: ("quet", -1), 9: ("tron", 480, 960, "#111111")})
def khung_truyen(A, B, p):                                            # bốn khung truyện xếp chéo đập vô
    o = A.copy(); P = [[(0, 0), (1080, 0), (1080, 420), (0, 560)], [(0, 560), (560, 487), (500, 1240), (0, 1180)], [(560, 487), (1080, 420), (1080, 1310), (500, 1240)], [(0, 1180), (1080, 1310), (1080, 1920), (0, 1920)]]
    for i, q in enumerate(P):
        u = _01(p * 2.0 - .33 * i)
        if u <= 0: continue
        d = int(900 * (1 - ra(u))) * (1 if i % 2 else -1); m = Image.new("L", A.size, 0); ImageDraw.Draw(m).polygon([(x + d, y) for x, y in q], fill=255); b = Image.new("RGB", A.size, "white"); b.paste(B, (d, 0)); o.paste(b, (0, 0), m)
        if p < .92: ImageDraw.Draw(o).line([(x + d, y) for x, y in q + q[:1]], fill=(12, 12, 14), width=14)
    return o
# ---------- bộ truyện tranh: vẽ rồi rút màu, chấm lưới ở vùng tối ----------
_CF = lambda k: skia.ColorFilters.Matrix([.2126 * k + 1 - k, .7152 * k, .0722 * k, 0, 0, .2126 * k, .7152 * k + 1 - k, .0722 * k, 0, 0, .2126 * k, .7152 * k, .0722 * k + 1 - k, 0, 0, 0, 0, 0, 1, 0])
def den_trang(c, ve, k=1.0, tuong=1.15):                              # vẽ mọi thứ trong hàm ve ra trắng đen, k: 1 đen trắng, 0 đủ màu
    if k <= 0: ve(c); return
    c.saveLayer(None, skia.Paint(ColorFilter=_CF(k))); ve(c); c.restore()
@lru_cache(None)
def _cham(mau, buoc, r):                                             # chấm lưới lặp
    s = skia.Surface(buoc * 2, buoc * 2); q = s.getCanvas(); q.clear(0); pt = skia.Paint(AntiAlias=True, Color4f=_c4(mau)); [q.drawCircle(x, y, r, pt) for x, y in ((0, 0), (buoc * 2, 0), (0, buoc * 2), (buoc * 2, buoc * 2), (buoc, buoc))]; return s.makeImageSnapshot().makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat)
def cham(c, hinh, mau="#16161A", buoc=12, r=5.5, mo=1.0):             # tô một vùng (Path) bằng chấm lưới
    c.drawPath(hinh, skia.Paint(AntiAlias=True, Shader=_cham(mau, buoc, r), Alphaf=mo))
def duong(d): return skia.ParsePath(d) if hasattr(skia, "ParsePath") else skia.ParsePath.FromSVGString(d)
def hop(x0, y0, x1, y1): q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1)); return q
def eli(x, y, rx, ry): q = skia.Path(); q.addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)); return q
def tia(c, t, cx, cy, trong=420, mau="#111114", n=70):                # vạch dồn vô giữa, giật theo nhịp
    rd = random.Random(int(t * 8)); 
    for i in range(n): a = rd.uniform(0, 6.283); r0 = trong * rd.uniform(.95, 1.5); w = rd.uniform(.006, .022); q = skia.Path(); q.moveTo(cx + r0 * math.cos(a), cy + r0 * math.sin(a)); q.lineTo(cx + 2200 * math.cos(a - w), cy + 2200 * math.sin(a - w)); q.lineTo(cx + 2200 * math.cos(a + w), cy + 2200 * math.sin(a + w)); q.close(); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4(mau)))
def chu_ve(c, s, x, y, co, rot=-8, k=1.0, mau="#FFFFFF"):             # chữ tiếng động kiểu truyện tranh
    dan(c, chu_to(s, mau, co, 18), x, y, k, rot)
def giay(c, t, mau="#F7F5EF"): full(c, mau)
def mat_gau(c, x, y, cao, t, toi_=1.0, mat="soc", dang="", nx=0, nhieu=0.0, who="T"):   # Đời với hai quầng thâm
    J = nv(c, who, x, y, cao, t, dang, mat=mat, nx=nx, noi=None)
    return J
@lru_cache(None)
def _mat_cn(quang_, sot):                                            # chân dung cận: vẽ đầu Đời to, có quầng mắt gấu trúc
    def f(q):
        q.translate(540, 640); p = khop.tu_the(mat="soc" if quang_ else "cuoi"); s = 3.0; q.scale(s, s); cx, cy = khop.MAT_TAM["T"]; q.translate(-cx, -cy); khop.dau(q, "T", p, khop.Bien())
    return ve_lop(("mat", quang_, sot), 1080, 1280, f, 1)
def chan_dung(c, x, y, k, t, toi_=1.0, sot=0.0):                      # mặt cận; toi_: độ tối hai hốc mắt
    c.save(); c.translate(x, y); c.scale(k, k); dan(c, _mat_cn(toi_ > .4, 0), 0, 0)
    if toi_ > 0: [(cham(c, eli(ex, ey, 128, 116), "#0E0E12", 11, 6.6, .9 * toi_), c.drawOval(skia.Rect.MakeLTRB(ex - 100, ey - 86, ex + 100, ey + 86), skia.Paint(AntiAlias=True, Color4f=_c4("#0E0E12", .5 * toi_), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))) for ex, ey in ((-196, -12), (160, -48))]
    if sot > 0: rd = random.Random(int(t * 10)); [c.drawRect(skia.Rect.MakeXYWH(rd.uniform(-330, 330), rd.uniform(-330, 330), 15, 15), skia.Paint(Color4f=_c4(rd.choice(("#FFFFFF", "#0E0E12", "#8A8A92")), .75))) for _ in range(int(260 * sot))]
    c.restore()
def khung_may(c, x, y, w, h, ve, rot=0):                              # khung điện thoại, ve vẽ trong màn hình
    c.save(); c.translate(x, y); c.rotate(rot); sv(c, r_(-w / 2, -h / 2, w, h, "#17171B", 70, 10)); q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2 + 24, -h / 2 + 24, w / 2 - 24, h / 2 - 24), 50, 50)); c.save(); c.clipPath(q, True); ve(); c.restore(); sv(c, r_(-70, -h / 2 + 40, 140, 30, "#17171B", 15, 0), bong=False); c.restore()
def o_doi(c, x, y, k, t, i, no=0.0, mau="#FFFFFF", mat="doi"):         # một ô cảm biến: cái chén vuông có mặt, no 0..1
    nh = 8 * math.sin(t * 9 + i * 1.7) * (1 - no); b = r_(-80, -80, 160, 160, "#FFFFFF" if no < .1 else mau, 26, 9)
    if no > 0: b += r_(-70, 70 - 140 * no, 140, 140 * no, mau, 18, 0)
    if mat == "doi": b += "".join(c_(s * 32, -16, 19, "#FFFFFF", 6) + c_(s * 32, -10, 8, MUC, 0) for s in (-1, 1)) + p_("M-34 26 Q0 4 34 26 Q24 60 0 60 Q-24 60 -34 26 Z", "#2A2A30", 7) + p_("M10 44 q2 30 12 34", s="#8FC9E8", v=8)
    elif mat == "dai": b += "".join(p_(f"M{s*32-15} -26 L{s*32+15} -4 M{s*32+15} -26 L{s*32-15} -4", s=MUC, v=8) for s in (-1, 1)) + p_("M-40 34 q13 -20 26 0 t26 0 t26 0", s=MUC, v=8)
    else: b += "".join(p_(f"M{s*32-17} -8 q17 -26 34 0", s=MUC, v=8) for s in (-1, 1)) + p_("M-32 18 Q0 60 32 18 Z", "#7A2436", 7)
    sv(c, b, x, y + nh, k, 2 * math.sin(t * 7 + i))
def hat_sang(c, x, y, r=20, mau="#FFFFFF"): quang(c, x, y, r * 3, "#FFF3B0", .7); c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color4f=_c4(mau))); c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color4f=_c4("#16161A")))

def S0(c, t):                       # áp sát hai hốc mắt đen trên màn hình, lùi ra: Đời quăng điện thoại
    g = luc(0, "trong", 0) - .1; b = luc(1, 0, 0) - .06; z = kf(t, (0, 2.5), (g, 2.3, em), (g + .28, 1.0), (b, 1.02, em), (b + .18, 1.14), (9, 1.18, em)); m = May(c, z, kf(t, (0, 500), (g, 500), (g + .28, 540), (b, 540), (b + .18, 500)), kf(t, (0, 900), (g, 900), (g + .28, 960), (b, 960), (b + .18, 900)), 0, lac(t, g + .1, .35, 16))
    def f(q):
        giay(c, t); tia(c, t, 480, 900, 560) if t > g else None; khung_may(c, 480, 900, 600, 880, lambda: (full(c, "#6E6E78"), cham(c, hop(-400, -600, 400, 600), "#16161A", 13, 4.6), chan_dung(c, 0, 20, .74, t, 1, .5)), 3 * math.sin(t * 30) * tat(t, g, .6))
        if t > g: k = nay((t - g) / .3); tay_minh(c, 250, 1350 + 300 * (1 - k), 1.7, 14, "nam", "T")
        nv(c, "G", 850, 1700, 640, t, "chi_trai", mat="cuoi", nx=-1) if t > b - .1 else None
    with m.lop(1): den_trang(c, f)
    chu_ve(c, "Á!!!", 250, 560, 230, -10, nay((t - .02) / .2) * (1 + .05 * math.sin(t * 30))) if t < g else None; dan_nhan(c, t, g, 480, 500, "CON GÌ VẬY?!", mau="#16161A", co=100, den=b); dan_nhan(c, t, b + .1, 480, 500, "MẶT ÔNG ĐÓ", "Selfie ban đêm", mau="#16161A", co=100); toi_goc(c, .3)
def S1(c, t):                       # đèn trần rọi xuống, bóng đổ vô hốc mắt, tai gấu trúc mọc ra
    a, h, g = luc(0, "rọi") - .15, luc(0, "hốc") - .1, luc(0, "gấu") - .12; m = May(c, kf(t, (0, 1.0), (h, 1.0), (h + .2, 1.16), (g - .05, 1.18, em), (g + .15, 1.0), (9, 1.05, em)), 540, kf(t, (h, 960), (h + .2, 1000), (g, 1000), (g + .15, 960)), 0, lac(t, g, .35, 14))
    def f(q):
        full(c, "#24242A"); cham(c, hop(-600, -600, 1700, 2600), "#0E0E12", 14, 5.5); kk = ra((t - a) / .25)
        sv(c, p_("M480 -200 V400", s=MUC, v=14) + p_("M360 470 Q370 396 480 390 Q590 396 600 470 Z", "#F7F5EF") + c_(480, 480, 44, "#FFFFFF"))
        if kk > 0: q_ = skia.Path(); q_.addPoly([skia.Point(380, 480), skia.Point(580, 480), skia.Point(480 + 440 * kk, 1800), skia.Point(480 - 440 * kk, 1800)], True); c.drawPath(q_, skia.Paint(AntiAlias=True, Color4f=_c4("#F7F5EF", .95)))
        k = nay((t - g) / .3) if t > g else 0
        if k > 0: [sv(c, c_(0, 0, 150, "#F7F5EF", 0) + c_(0, 0, 124, "#1A1A1E", 0) + c_(0, 6, 62, "#5A5A64", 0), 480 + s * 352, 800 - 60 * k, k) for s in (-1, 1)]
        chan_dung(c, 480, 1080, .92, t, .15 + .85 * ra((t - h) / .3), 0)
        if a + .15 < t < g: [sv(c, p_("M0 -50 V50 M-24 22 L0 54 L24 22", s="#16161A", v=16), 480 + s * 330, 700 + 60 * ((t * 1.6 + .3 * s) % 1), 1, bong=False) for s in (-1, 1)]
        if k > 0: sv(c, p_("M0 0 V-420", s="#16161A", v=44) + p_("M0 0 V-420", s="#C9C9CF", v=26) + p_("M0 -230 Q90 -300 150 -250 Q80 -200 0 -230 M0 -330 Q-90 -390 -140 -330 Q-70 -300 0 -330", "#8A8A92", 8), 820, 1640, .95 * k, 14)
    with m.lop(1): den_trang(c, f)
    dan_nhan(c, t, a, 480, 520, "SÁNG TỪ TRÊN XUỐNG", mau="#F7F5EF", chu="#16161A", co=74, den=h); dan_nhan(c, t, h, 480, 520, "HỐC MẮT TỐI THUI", mau="#F7F5EF", chu="#16161A", co=80, den=g); dan_nhan(c, t, g, 480, 520, "GẤU TRÚC!", mau="#F7F5EF", chu="#16161A", co=130); toi_goc(c, .4)
def S2(c, t):                       # cận mặt nổi hột mè, bụng điện thoại sôi, rồi chui vô ống kính
    d = luc(0, "đói") - .15; ch = luc(0, "Chui") - .1; m = May(c, kf(t, (0, 1.7), (d - .2, 1.6, em), (d, 1.0), (ch, 1.03, em), (ch + .55, 4.0, vo)), kf(t, (d, 480), (ch, 480), (ch + .5, 440)), kf(t, (0, 1000), (d - .2, 1000), (d, 960), (ch, 960), (ch + .5, 822)))
    def f(q):
        giay(c, t); cham(c, hop(-600, 1240, 1700, 2900), "#9A9AA2", 16, 5)
        if t < d: chan_dung(c, 480, 1000, 1.0, t, 1, 1.3)
        else:
            n = 10 * math.sin(t * 26) * tat(t, d, 1.0); sv(c, "".join(p_(f"M{s*110} 330 V430 h{30*s}", s=MUC, v=34) for s in (-1, 1)) + r_(-240, -470, 480, 820, "#3A3A42", 80, 12) + r_(-190, -420, 230, 260, "#26262C", 60, 8) + "".join(c_(a, b, 52, "#0E0E12", 9) + c_(a - 14, b - 14, 13, "#FFFFFF", 0) for a, b in ((-130, -350), (-20, -350), (-130, -230))) + c_(150, -350, 24, "#E6E6EA", 7) + "".join(c_(s * 76, -40, 40, "#FFFFFF", 8) + c_(s * 76, -30, 15, MUC, 0) for s in (-1, 1)) + p_("M-60 66 Q0 24 60 66", s="#FFFFFF", v=13) + c_(0, 200, 96, "#5A5A64", 8) + p_("M-50 200 q25 -44 50 0 t50 0", s="#FFFFFF", v=11), 480 + n, 1080, 1.0)
            chu_ve(c, "ỌT... ỌT...", 700, 1330, 92, 8, nay((t - d) / .3)) if t < ch else None
    with m.lop(1): den_trang(c, f)
    dan_nhan(c, t, .1, 480, 500, "MẶT NỔI HỘT MÈ", mau="#16161A", co=92, den=d); dan_nhan(c, t, d, 480, 500, "MÁY ĐANG ĐÓI!", mau="#16161A", co=100, den=ch); toi_goc(c, .3)
VI_TRI = [(150 + 220 * i, 830 + 200 * j) for j in range(3) for i in range(4)]; MAU_O = ("#F2A07A", "#FFD9BE", "#F2A07A", "#58C6B9", "#FFD9BE", "#3A3A42", "#FFD9BE", "#F28BA0", "#58C6B9", "#FFD9BE", "#F2A07A", "#58C6B9")
def S3(c, t):                       # trong bụng máy: đám ô vuông há miệng, hạt sáng rơi lưa thưa, tô bậy
    th = luc(0, "Thiếu") - .1; d = luc(0, "đại") - .25; m = May(c, kf(t, (0, 1.1), (.35, 1.0), (d, 1.03, em), (d + .15, 1.12)), 480 + 0 * t, 1000, 0, lac(t, d, .4, 10))
    def f(q):
        giay(c, t, "#E9E7E0"); cham(c, hop(-600, -600, 1700, 700), "#16161A", 14, 5)
        sv(c, r_(20, 710, 920, 640, "#C9C9CF", 40, 10))
        for i, (x, y) in enumerate(VI_TRI): o_doi(c, x, y, .98, t, i, 0 if t < d else 1, ("#1A1A1E", "#FFFFFF", "#8A8A92", "#D9D9DE", "#4A4A54")[int(i * 7 + t * 7) % 5] if t > d else "#FFFFFF", "doi" if t < d else "dai")
        for i in range(9 if t < th else 3): u = (t * .8 + i / (9 if t < th else 3)) % 1; hat_sang(c, VI_TRI[(i * 5) % 12][0], 520 + (VI_TRI[(i * 5) % 12][1] - 520) * u, 22) if t < d else None
        [sv(c, r_(-16, -90, 32, 110, "#C9A24A", 8, 6) + p_("M-22 20 H22 L14 60 Q0 90 -14 60 Z", "#16161A", 6), x + 60, y - 40, .7, 30 + 24 * math.sin(t * 24 + i)) for i, (x, y) in enumerate(VI_TRI) if i % 5 == 1] if t > d else None
    with m.lop(1): den_trang(c, f)
    dan_nhan(c, t, .1, 480, 500, "Ô HỨNG ÁNH SÁNG", mau="#F7F5EF", chu="#16161A", co=92, den=th); dan_nhan(c, t, th, 480, 500, "THIẾU SÁNG", mau="#F7F5EF", chu="#16161A", co=110, den=d); dan_nhan(c, t, d, 480, 500, "TÔ ĐẠI!", mau="#F7F5EF", chu="#16161A", co=140); dan(c, dong_nho("Hình minh họa trong máy ảnh điện thoại", 28), 480, 1420); toi_goc(c, .35)
def S4(c, t):                       # Đời bật flash, đèn rọi ngược ra sau, soi trúng con gà đang ngủ
    fl = luc(0, "bật") - .1; b = luc(1, 0) - .06; m = May(c, kf(t, (0, 1.08), (.3, 1.0), (b, 1.02, em), (b + .2, 1.0)), 540, 960, 0, lac(t, fl + .2, .3, 10))
    def f(q):
        full(c, "#2E2E35"); cham(c, hop(-600, -600, 1700, 2600), "#0E0E12", 14, 5); sv(c, r_(-900, 1560, 3000, 900, "#4A4A54", 0, 10))
        nv(c, "T", 250, 1600, 760, t, "chi_phai", mat="cuoi" if t < b else "nghi", nx=1); sv(c, r_(-26, -100, 52, 200, "#17171B", 12, 8) + c_(26, -64, 11, "#FFFFFF", 5), 500, 1190, 1.15, 0)
        if t > fl:
            q_ = skia.Path(); q_.addPoly([skia.Point(535, 1118), skia.Point(1700, 760), skia.Point(1700, 1560), skia.Point(535, 1126)], True); c.drawPath(q_, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .93)))
            sv(c, p_("M-110 40 Q-130 -90 -10 -90 Q50 -90 60 -150 Q70 -200 116 -196 Q160 -190 160 -140 Q160 60 40 90 Q-80 100 -110 40 Z", "#F7F5EF", 10) + p_("M160 -150 L206 -136 L160 -118 Z", "#8A8A92", 8) + p_("M84 -196 q0 -40 22 -30 q10 -24 26 0 q22 0 14 34", "#4A4A54", 8) + (c_(122, -150, 20, "#FFFFFF", 7) + c_(126, -148, 8, MUC, 0) if t > fl + .2 else p_("M106 -148 q16 12 30 0", s=MUC, v=8)) + p_("M-80 0 Q-20 50 40 0", s=MUC, v=9) + p_("M-10 90 V140 M40 88 V140", s=MUC, v=12), 780, 1420 - 60 * abs(math.sin(t * 14)) * tat(t, fl + .2, .7), 1.05); chu_ve(c, "CỤC?!", 760, 1060, 110, 8, nay((t - fl - .25) / .25)) if t > fl + .25 else None
    with m.lop(1): den_trang(c, f)
    dan_nhan(c, t, .1, 480, 500, "BẬT FLASH LÀ XONG", mau="#F7F5EF", chu="#16161A", co=84, den=b); dan_nhan(c, t, b, 480, 500, "ĐÈN NẰM SAU LƯNG MÁY", mau="#F7F5EF", chu="#16161A", co=70); toi_goc(c, .4)
def S5(c, t):                       # bấm một cái: đèn thật sáng, màu loang ra khắp trang truyện
    n = luc(0, "đèn", None) - .1; n = gio(5, 0, "đèn", 2) - .12; u = ra((t - n) / .7); m = May(c, kf(t, (0, 1.12), (n, 1.18, em), (n + .25, 1.0), (9, 1.05, em)), 480, 960, 0, lac(t, n, .3, 10))
    def f(q):
        mau_mau(c, t, 0) 
    with m.lop(1):
        den_trang(c, lambda q: (nen5(c, t, 0), hang(c, "38", 480, 1010, 520, 0)))
        if u > 0: c.save(); q_ = skia.Path(); q_.addCircle(480, 640, 1500 * u); c.clipPath(q_, True); nen5(c, t, 1); quang(c, 480, 660, 620, "#FFF9E0", .9); hang(c, "38", 480, 1010, 520, 0, k=1 + .05 * nay((t - n) / .3)); quang(c, 480, 660, 330, "#FFFFFF", .55); c.restore(); c.drawCircle(480, 640, 1500 * u, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=26, Color4f=_c4("#FFFFFF"))) if u < 1 else None
    dan_nhan(c, t, .08, 480, 470, "ĐEM ĐÈN RA TRƯỚC", mau="#F7F5EF", chu="#16161A", co=84, den=n); dan_nhan(c, t, n + .2, 480, 1380, "ĐÈN SELFIE KẸP", mau=DO, co=112); dan(c, dong_nho("Ảnh thật của shop", 28), 480, 1475, em((t - n) / .2)) if t > n else None; toi_goc(c, .25)
def nen5(c, t, mau):
    full(c, "#2BB3A3"); 
    for i in range(18): a = i * 20 + t * 8; q = skia.Path(); q.addPoly([skia.Point(480, 660)] + [skia.Point(480 + 2300 * math.cos(math.radians(a + d)), 660 + 2300 * math.sin(math.radians(a + d))) for d in (0, 10)], True); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4("#FFD43B")))
    cham(c, hop(-600, 1200, 1700, 2600), "#F2662B", 18, 6.5)
def S6(c, t):                       # chia hai khung: mặt hết quầng, ô cảm biến ăn no tô đúng màu
    q = luc(0, "lấp") - .1; o = luc(0, "Mấy") - .1; n = luc(0, "no") - .15; u = em((t - q) / .5); m = May(c, kf(t, (0, 1.1), (.3, 1.0), (o, 1.0)))
    with m.lop(1):
        if t < o:
            full(c, "#FF8FA6"); cham(c, hop(-600, -600, 1700, 2600), "#F25C7A", 18, 5); quang(c, 150, 640, 900, "#FFF9E0", .9); chan_dung(c, 520, 1060, .98, t, 1 - u, .5 * (1 - u)); hang(c, "38", 170, 900, 260, 12)
            [sv(c, p_("M-60 0 H60 M26 -28 L62 0 L26 28", s="#FFFFFF", v=18), 300 + 90 * ((t * 2 + i / 3) % 1), 840 + 90 * i, .7, 16, bong=False) for i in range(3)] if t < q + .8 else None
        else:
            full(c, "#5B2A86"); cham(c, hop(-600, -600, 1700, 700), "#8A4FC0", 18, 6); sv(c, r_(20, 710, 920, 640, "#FFD43B", 40, 10)); v = t - o
            for i, (x, y) in enumerate(VI_TRI): k = _01((v - .05 * i) / max(.2, n - o)); o_doi(c, x, y, .98, t, i, k, MAU_O[i], "doi" if k < .9 else "vui")
            for i in range(26): z = (t * 1.5 + i / 26) % 1; hat_sang(c, VI_TRI[(i * 5) % 12][0] + 30 * math.sin(i), 520 + (VI_TRI[(i * 5) % 12][1] - 560) * z, 18)
    dan_nhan(c, t, .1, 480, 500, "SÁNG TỪ PHÍA TRƯỚC", mau="#2BB3A3", co=80, den=q); dan_nhan(c, t, q, 480, 500, "HẾT BÓNG ĐEN", mau=XANH, co=110, den=o); dan_nhan(c, t, n, 480, 500, "ĂN NO, TÔ ĐÚNG", mau=XANH, co=100); toi_goc(c, .25)
def S7(c, t):                       # ba khung truyện: kẹp, bấm, chỉnh; rồi cục pin
    b1, b2, b3, pn = .05, luc(0, "bấm") - .1, luc(0, "chỉnh") - .1, luc(0, "Hết") - .1
    with May(c, 1 + .008 * t).lop(1):
        full(c, "#F7F5EF")
        for i, (t0, y0, y1, mm, s) in enumerate(((b1, 440, 770, "#FFD43B", "1. KẸP MÉP MÁY"), (b2, 790, 1120, "#2BB3A3", "2. BẤM NÚT"), (b3, 1140, 1470, "#FF8FA6", "3. CHỈNH SÁNG"))):
            if t < t0: continue
            k = ra((t - t0) / .22); d = 1100 * (1 - k) * (-1 if i % 2 else 1); c.save(); c.translate(d, 0); q = skia.Path(); s_ = 24 * (-1) ** i; q.addPoly([skia.Point(28, y0 + s_), skia.Point(1052, y0 - s_), skia.Point(1052, y1 - s_ * (1 if i < 2 else 0)), skia.Point(28, y1 + s_ * (1 if i < 2 else 0))], True); c.save(); c.clipPath(q, True); full(c, mm); cham(c, hop(0, y0 - 40, 1100, y1 + 40), "#FFFFFF", 20, 5, .6)
            u = t - t0
            if i == 0: hang(c, "38", 640, 870 - 260 * ra(u / .4) + 60, 430, 0)
            if i == 1: hang(c, "38", 660, 1250, 620, 0); quang(c, 660, 900, 300, "#FFFFFF", .5 * (u > .25)); tay_minh(c, 690, 1045 + 60 * max(0, 1 - u / .25), 1.5, -24, "chi")
            if i == 2: a = .25 + .75 * abs(math.sin(u * 2.4)); hang(c, "38", 690, 1430, 460, 0); quang(c, 690, 1225, 420, "#FFFFFF", a * .95); sv(c, r_(90, 1360, 330, 30, "#FFFFFF", 15, 7) + r_(90, 1360, 330 * a, 30, VANG, 15, 7) + c_(90 + 330 * a, 1375, 30, DO, 8))
            c.restore(); c.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=13, Color4f=_c4("#16161A"))); c.restore(); dan_nhan(c, t, t0 + .1, 260 + d, y0 + 90, s, mau="#16161A", co=48)
        if t > pn: k = nay((t - pn) / .3); q = em((t - pn - .2) / .5); sv(c, r_(-150, -80, 300, 160, "#FFFFFF", 26, 10) + r_(150, -34, 26, 68, "#FFFFFF", 8, 8) + r_(-134, -64, 30 + 238 * q, 128, DO if q < .3 else XANH, 14, 0) + p_("M20 -56 L-34 14 H2 L-16 58 L44 -12 H6 Z", VANG, 7), 260, 1010, k, -6)
    toi_goc(c, .2)
def S8(c, t):                       # cả lớp sáu mươi người, đèn chỉ tới hai hàng đầu; rồi đừng nhìn thẳng
    b = luc(1, 0) - .06; d = luc(1, "Đừng") - .12; m = May(c, kf(t, (0, 1.1), (.3, 1.0), (d - .01, 1.03, em), (d, 1.1), (d + .3, 1.0)))
    with m.lop(1):
        if t < d:
            q = ra((t - b) / .3) if t > b else 0; full(c, "#2BB3A3"); cham(c, hop(-600, -600, 1700, 2600), "#1F8F82", 18, 6)
            for j in range(4):
                for i in range(6 - j % 2): X = 40 + 180 * i + 90 * (j % 2); Y = 820 + 150 * j; s = 1.0 if t < b else (1.0 if j >= 3 else 0); f = lambda q_, X=X, Y=Y, i=i, j=j: sv(c, p_("M-80 140 Q-80 50 0 50 Q80 50 80 140 Z", ("#F2662B", "#FFD43B", "#6B3FA0", "#EF6C93")[(i + j) % 4], 9) + c_(0, 0, 62, "#FFD9BE", 9) + p_("M-64 -6 Q-60 -72 0 -70 Q60 -72 64 -6 Q30 -40 -64 -6 Z", "#2B2F45", 6) + p_("M-26 6 q8 -12 16 0 M12 6 q8 -12 16 0", s=MUC, v=7) + p_("M-20 24 Q0 44 20 24", s=MUC, v=7), X, Y, 1, 3 * math.sin(t * 6 + i + j)); den_trang(c, f, 0 if s else q)
            hang(c, "38", 480, 1500, 330, 0); quang(c, 480, 1290, 260 if t > b else 700, "#FFF9E0", .8)
        else:
            full(c, "#FFD43B"); cham(c, hop(-600, -600, 1700, 2600), "#F2A02B", 18, 6); nv(c, "T", 300, 1580, 860, t, "la_lang", mat="le_luoi" if t < d + .5 else "nham", nx=1) if False else nv(c, "T", 300, 1580, 860, t, "xoe", mat="met", nx=1); hang(c, "38", 740, 1130, 330, -10); quang(c, 740, 900, 420, "#FFFFFF", .85); tich_x(c, 560, 900, 1.5 * nay((t - d - .2) / .3), False)
    dan_nhan(c, t, .1, 480, 500, "RỌI CẢ LỚP?", mau="#6B3FA0", co=110, den=b); dan_nhan(c, t, b, 480, 500, "ĐÈN NHỎ, RỌI GẦN", mau=DO, co=88, den=d); dan_nhan(c, t, d, 480, 500, "ĐỪNG NGÓ THẲNG", mau=DO, co=96); toi_goc(c, .25)
def S9(c, t):                       # hai tấm hình: ra người, ra gấu trúc; rồi áp sát lại gấu trúc
    s = luc(0, "Selfie") - .1; n = luc(0, "người") - .1; g = luc(0, "gấu") - .1; e = SC_LEN[9]; z0 = e - .4; q = vo((t - z0) / .4)
    if q > .5: S0(c, 0.05); return
    m = May(c, 1 + 1.2 * q, 480 + 240 * q, 960)
    with m.lop(1):
        if t < s: full(c, "#6B3FA0"); cham(c, hop(-600, -600, 1700, 2600), "#8A5CC4", 18, 6); quang(c, 480, 740, 640, "#FFF9E0", .8); hang(c, "38", 480, 1010, 480, 0); quang(c, 480, 690, 300, "#FFFFFF", .5)
        else:
            full(c, "#F7F5EF"); c.save(); c.clipRect(skia.Rect.MakeLTRB(-900, -900, 480, 2900)); full(c, "#FF8FA6"); cham(c, hop(-600, -600, 700, 2600), "#F25C7A", 18, 5); c.restore(); khung_may(c, 236, 1030, 430, 700, lambda: (full(c, "#8FD3E8"), chan_dung(c, 0, 20, .52, t, 0, 0)), -3)
            def f(q_): khung_may(c, 724, 1030, 430, 700, lambda: (full(c, "#6E6E78"), cham(c, hop(-400, -600, 400, 600), "#16161A", 13, 4.6), chan_dung(c, 0, 20, .52, t, 1, .5)), 3); [sv(c, c_(0, 0, 60, "#1A1A1E", 10), 724 + a * 170, 690, 1) for a in (-1, 1)]
            den_trang(c, f)
    if q < .1: keu_mua(c, t, luc(0, "giỏ") - .1, 430, 1410) if t < s else None; dan_nhan(c, t, n, 236, 560, "RA NGƯỜI?", mau=XANH, co=62); dan_nhan(c, t, g, 724, 560, "GẤU TRÚC?", mau="#16161A", co=62)
    quang_cao(c); toi_goc(c, .25)
het([S0, S1, S2, S3, S4, S5, S6, S7, S8, S9])
