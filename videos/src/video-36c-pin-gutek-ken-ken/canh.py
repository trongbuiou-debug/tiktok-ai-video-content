"""Pin dự phòng Gutek: "Thế giới động vật: bầy điện thoại khát pin". Phim tài liệu thảo nguyên, ổ điện là hồ nước, cục pin là con voi."""
import os
NGHI = {(3, 1): 0.1, (3, 'cuoi'): 0.3, (1, 'cuoi'): 0.2, (2, 'cuoi'): 0.7, (6, 1): 0.05, (6, 'cuoi'): 0.5, (5, 'cuoi'): 0.4, (7, 'cuoi'): 0.45, (8, 'cuoi'): 0.6, (9, 'cuoi'): 0.7, (0, 'cuoi'): 0.2, (4, 'cuoi'): 0.4}
exec(open(os.environ.get("DAU_PHIM", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/dau_phim.py"), encoding="utf-8").read())
K = {3: 1, 4: 2, 2: 3, 6: 5, 5: 6, 7: 7, 8: 8, 9: 9}; TEM = ('PIN DỰ PHÒNG GUTEK', '36a', '#8A3B1E')
# ---------- bản 'c': tên món hàng ghim suốt video, phụ đề hạ xuống một chút ----------
@lru_cache(None)
def _tem():
    k = 2; f1, f2 = pfont(46 * k), pfont(27 * k, 2); a_, b_ = TEM[0], "Quảng cáo"; w1 = f1.getlength(a_); w = int(w1 + f2.getlength(b_) + 126 * k); h = 74 * k; a = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(a)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 37 * k, fill=(255, 255, 255, 248), outline=_hex(TEM[2]), width=5 * k); im = Image.open(f"{VD}/anh/{TEM[1]}.png").convert("RGBA"); im = im.crop(im.getbbox()); r = 62 * k; q = Image.new("RGBA", (r, r), (255, 255, 255, 255))
    if TEM[1] == "shop": im = im.resize((r, r), Image.LANCZOS)
    else: im.thumbnail((r - 8 * k, r - 8 * k), Image.LANCZOS)
    q.alpha_composite(im, ((r - im.width) // 2, (r - im.height) // 2)); m = Image.new("L", (r * 2, r * 2), 0); ImageDraw.Draw(m).ellipse((0, 0, r * 2 - 1, r * 2 - 1), fill=255); a.paste(q, (9 * k, 6 * k), m.resize((r, r), Image.LANCZOS))
    d.text((82 * k, 38 * k), a_, font=f1, fill=_hex(TEM[2]), anchor="lm"); d.text((82 * k + w1 + 16 * k, 39 * k), b_, font=f2, fill=(96, 100, 116, 255), anchor="lm"); return Lop(_sk(a), a.width / k, a.height / k)
_pd0, _dn0 = phu_de, dan_nhan
def phu_de(c, gt, y=314): dan(c, _tem(), 480, 226); _pd0(c, gt, y)
def dan_nhan(c, t, t0, x, y, *a, **k):                    # chữ dài quá thì tự thu nhỏ cho lọt vùng trống
    co = k.get('co', 120); k['co'] = min(co, int(co * 720 / max(1, pfont(co).getlength(a[0])))); _dn0(c, t, t0, x, y + ((44 if len(a) > 1 and a[1] else 22) if 440 <= y <= 535 else 0), *a, **k)
def quang_cao(c): pass
def L0(j, m): return luc(j, m, 0)
def rung_(t, *mo): return [sum(q) for q in zip(*[lac(t, a, b, d) for a, b, d in mo])]

CU = dict({1: ("pha", lambda A, B, p: bui_mu(A, B, p), .2, .35), 2: ("pha", lambda A, B, p: xoay_vong(A, B, p), .15, .3), 5: ("chui", 480, 900), 6: ("pha", lambda A, B, p: cua_cuon(A, B, p), .05, .4), 7: ("quet", 1), 8: ("pha", lambda A, B, p: bui_mu(A, B, p, (190, 214, 232)), .2, .3), 9: ("pha", lambda A, B, p: dai_cheo(A, B, p, ("#E8842C", "#FFC93C", "#8A3B1E")), .05, .45)})
def bui_mu(A, B, p, mau=(222, 160, 92)):                              # đám bụi chạy cuốn qua
    im = (A if p < .5 else B).copy(); m = Image.new("L", (270, 480), 0); d = ImageDraw.Draw(m); rd = random.Random(6)
    for i in range(46): x = -160 + 640 * p * 1.25 - rd.uniform(0, 300) + 40; y = rd.uniform(-20, 500); r = rd.uniform(50, 100) * (1.3 - abs(2 * p - 1) * .6); d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    if abs(p - .5) < .12: d.rectangle([0, 0, 270, 480], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(9)).resize(im.size, Image.BILINEAR); im.paste(Image.new("RGB", im.size, mau), (0, 0), m); return im
# ---------- thảo nguyên ----------
@lru_cache(None)
def _cay(): return lop_svg(p_("M300 520 C306 420 280 340 230 250 M296 400 C320 330 370 290 420 250 M300 520 C300 440 306 360 310 260", s="#4A2718", v=26) + "".join(c_(x, y, rx, m, 0, ry) for x, y, rx, ry, m in ((300, 150, 280, 60, "#6B7A2E"), (170, 200, 150, 44, "#5A6826"), (440, 200, 150, 44, "#5A6826"), (300, 110, 180, 44, "#8A9A3C"))), 600, 540, 0, 0)
def dong_co(c, m, t, troi=0.0, toi_=0.0, dat=1430, nhat=("#FFD27A", "#F08A3C", "#C2502C")):
    with m.lop(.3):
        c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, 3600), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 200), skia.Point(0, 1500)], [_c4(nhat[2]).toColor(), _c4(nhat[1]).toColor(), _c4(nhat[0]).toColor()], [0, .5, 1]))); quang(c, 480, 1120, 620, "#FFF0B0", .55); c.drawCircle(480, 1130, 190, skia.Paint(AntiAlias=True, Color4f=_c4("#FFF3C4")))
    with m.lop(.55):
        sv(c, p_("M-600 1420 Q-300 1180 40 1290 T600 1240 T1200 1270 T1800 1400 V2600 H-600 Z", "#B5562E", 0), bong=False); [dan(c, _cay(), x - (troi * 60) % 2400, 1390, k, neo=(.5, 1), mo=.75) for x, k in ((-120, .7), (900, .85), (1700, .7), (2500, .8))]
    with m.lop(1):
        sv(c, r_(-900, dat, 2900, 1300, "#D98A44", 0, 0) + p_(f"M-900 {dat} H2000", s="#A85A2A", v=6), bong=False); rd = random.Random(3)
        for i in range(46): x = (rd.uniform(-300, 1900) - troi * 300) % 2300 - 500; y = dat + rd.uniform(10, 560); s = .5 + (y - dat) / 500; sv(c, p_("M0 0 Q-10 -30 -22 -44 M2 0 Q4 -36 0 -58 M4 0 Q14 -28 26 -40", s="#8A4E22" if i % 3 else "#F2B45C", v=6), x, y, s, 5 * math.sin(t * 2 + i), bong=False)
def hat_phim(c, t):                                                    # hạt phim tài liệu, xước nhẹ
    rd = random.Random(int(t * 12)); [c.drawRect(skia.Rect.MakeXYWH(rd.uniform(0, 1080), rd.uniform(0, 1920), 3, 3), skia.Paint(Color4f=_c4("#FFFFFF", .35))) for _ in range(20)]; x = rd.uniform(0, 1080); c.drawRect(skia.Rect.MakeXYWH(x, 0, 2, 1920), skia.Paint(Color4f=_c4("#FFFFFF", .12))) if rd.random() < .4 else None
@lru_cache(None)
def _bang_ten(to, nho):                                               # băng tên cuối khung kiểu phim tài liệu
    k = 2; f1, f2 = pfont(62 * k), pfont(34 * k, 2); w = int(max(f1.getlength(to), f2.getlength(nho)) + 90 * k); a = Image.new("RGBA", (w, 150 * k), (0, 0, 0, 0)); d = ImageDraw.Draw(a); d.rectangle((0, 0, w, 150 * k), fill=(38, 22, 14, 215)); d.rectangle((0, 0, 14 * k, 150 * k), fill=_hex("#FFC93C")); d.text((42 * k, 50 * k), to, font=f1, fill=(255, 246, 228, 255), anchor="lm"); d.text((42 * k, 114 * k), nho, font=f2, fill=_hex("#FFD27A"), anchor="lm"); return Lop(_sk(a), a.width / k, a.height / k)
def ten_loai(c, t, t0, to, nho, y=1385, den=9e9):
    if t0 <= t < den: L = _bang_ten(to, nho); k = ra((t - t0) / .35) * (1 - vo((t - den + .15) / .15)); c.save(); c.clipRect(skia.Rect.MakeXYWH(60, y - 80, L.w * k, 160)); dan(c, L, 60 + L.w / 2, y); c.restore()
def thu_dt(c, x, y, k, t, pin=1, mat="met", chay=0.0, mau="#2B2F45", quay=1, day=False, pha=0.0, luoi=True, nhin=0):
    """Con điện thoại bốn chân. y: mặt đất. chay 0..1: nhịp chạy."""
    w = 13 * (1 + chay); g = math.sin(t * w + pha); n = 22 * abs(math.sin(t * w + pha)) * chay; nghieng = 7 * chay * math.sin(t * w + pha) if chay else 2 * math.sin(t * 2 + pha)
    do = pin <= 20; mm = DO if do else "#4BD07A"; man = "#5B1F2E" if do else "#1F6B4A" if pin > 80 else "#3A4B7A"
    ch = "".join(p_(f"M{X} -70 L{X+s*34*chay*math.sin(t*w+pha+q):.0f} {-6-14*chay*max(0,math.cos(t*w+pha+q)):.0f}", s=MUC, v=34) + p_(f"M{X} -70 L{X+s*34*chay*math.sin(t*w+pha+q):.0f} {-6-14*chay*max(0,math.cos(t*w+pha+q)):.0f}", s=mau, v=20) for X, s, q in ((-58, 1, 0), (-22, 1, 3.1), (26, 1, 1.6), (62, 1, 4.7)))
    duoi = p_(f"M-84 -150 Q-160 {-150+24*g:.0f} -170 {-230+30*g:.0f}", s=MUC, v=20) + p_(f"M-84 -150 Q-160 {-150+24*g:.0f} -170 {-230+30*g:.0f}", s="#E8ECF2", v=9) + r_(-188, -262 + 30 * g, 36, 38, "#E8ECF2", 6, 6)
    tai = p_(f"M-60 -372 Q-96 {-430-10*g:.0f} -52 -432 Q-26 -410 -26 -372 Z M60 -372 Q96 {-430+10*g:.0f} 52 -432 Q26 -410 26 -372 Z", mau)
    than = r_(-100, -386, 200, 330, mau, 34) + r_(-82, -366, 164, 290, man, 20, 4)
    m_ = ""
    for s in (-1, 1):
        X = s * 38
        if mat == "met": m_ += p_(f"M{X-24} -272 q24 18 48 0", s="#FFFFFF", v=9) + p_(f"M{X-26*s} -300 L{X+22*s} -290", s="#FFFFFF", v=7)
        elif mat == "cuoi": m_ += p_(f"M{X-22} -262 q22 -30 44 0", s="#FFFFFF", v=10)
        elif mat == "so": m_ += c_(X, -270, 30, "#FFFFFF", 0) + c_(X + 8 * nhin, -266, 11, MUC, 0)
        else: m_ += c_(X, -270, 24, "#FFFFFF", 0) + c_(X + 10 * nhin, -264, 13, MUC, 0)
    m_ += (p_("M-26 -214 Q0 -230 26 -214 Q20 -190 0 -190 Q-20 -190 -26 -214 Z", "#FFFFFF", 0) + (p_(f"M-14 -204 Q-18 {-150+6*g:.0f} 4 {-148+6*g:.0f} Q22 -156 14 -204 Z", "#FF7A8A", 4) if luoi else "")) if mat == "met" else p_("M-30 -224 Q0 -186 30 -224 Z", "#FFFFFF", 0) if mat == "cuoi" else c_(0, -210, 13, "#FFFFFF", 0, 17)
    bi = r_(-44, -160, 82, 40, "none", 8, 0).replace('fill="none"', 'fill="none" stroke="#FFFFFF" stroke-width="6"') + r_(38, -149, 9, 18, "#FFFFFF", 3, 0) + r_(-37, -153, max(6, 68 * pin / 100), 26, mm, 4, 0)
    sv(c, duoi + ch + tai + than + m_ + bi, x, y - n * k, k, nghieng) if quay > 0 else (c.save(), c.translate(x, y - n * k), c.scale(-1, 1), sv(c, duoi + ch + tai + than + m_ + bi, 0, 0, k, nghieng), c.restore())
MAU_DT = ("#2B2F45", "#C94F6D", "#3E7C8A", "#8A6BBE", "#D9A03C", "#5B7A3A")
def pin_voi(c, x, y, cao, ten="36a", rot=0.0, k=1.0, chan=0.0, t=0.0, tai=True):          # cục pin thật đứng trên bốn cái chân voi, có tai
    L = anh_that(ten); r = cao / L.h * 1000 / 1000; W = L.w * r
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); mm = "#4A4A52" if ten == "36a" else "#E3A9B4"
    [sv(c, r_(X * W - .10 * W, -cao * .17, .20 * W, cao * .17 - 12 * abs(math.sin(t * 7 + X * 9)) * chan, mm, 18) + "".join(c_(X * W + d * .05 * W, -10, 8, "#F4EFE0", 3) for d in (-1, 0, 1)), 0, 0) for X in (-.27, .27)]
    if tai: [sv(c, p_("M0 0 C40 -150 230 -170 250 -20 C262 110 130 190 0 120 Z", mm), s * W * .36, -cao * .78, cao / 1100, 0) if s > 0 else (c.save(), c.translate(-W * .36, -cao * .78), c.scale(-cao / 1100, cao / 1100), sv(c, p_("M0 0 C40 -150 230 -170 250 -20 C262 110 130 190 0 120 Z", mm)), c.restore()) for s in (-1, 1)]
    dan(c, L, 0, -cao * .10, r, neo=(.5, 1)); c.restore()

def S0(c, t):                       # cận mặt con điện thoại hấp hối, lùi ra thảo nguyên nứt nẻ
    a = luc(0, "giữa") - .1; b = luc(0, "Một") - .1; p = luc(0, "một") if False else gio(K.get(0, 0), 0, "một", 2) - .1; z = kf(t, (0, 3.3), (a, 3.1, em), (a + .5, 1.0), (p, 1.05, em), (p + .3, 1.3), (9, 1.34, em)); m = May(c, z, kf(t, (0, 480 + 18), (a, 498), (a + .5, 540), (p, 540), (p + .3, 500)), kf(t, (0, 1125), (a, 1130), (a + .5, 960), (p, 960), (p + .3, 1080))); dong_co(c, m, t)
    with m.lop(1):
        sv(c, p_("M60 1560 L240 1500 L330 1580 L560 1520 L700 1600 L960 1540 M330 1580 L290 1700 L420 1800 M700 1600 L740 1740 M560 1520 L600 1450", s="#A85A2A", v=9), bong=False); bong_san(c, 480, 1500, 190, 26); thu_dt(c, 480, 1500, 1.35, t, 1, "met")
        [sv(c, p_("M-70 0 Q-36 -34 0 0 Q36 -34 70 0", s=MUC, v=11), 480 + 300 * math.cos(t * .9 + q), 700 + 60 * math.sin(t * .9 + q), .8, 10 * math.sin(t * 5 + q), bong=False) for q in (0, 2.1, 4.2)] if t > a else None
    if t > p: dan(c, chu_to("1%", DO, 300, 20), 480, 640, nay((t - p) / .3) * (1 + .04 * math.sin(t * 10)))
    ten_loai(c, t, a + .3, "ĐIỆN THOẠI HOANG", "Đang khát pin", y=600, den=p); hat_phim(c, t); toi_goc(c, .7)
def S1(c, t):                       # cả bầy chạy, ảo ảnh hồ nước hóa ra cái ổ điện
    h = luc(0, "hồ") - .15; o = luc(0, "ổ") - .15; m = May(c, kf(t, (0, 1.12), (h, 1.0, em), (o, 1.02, em), (o + .2, 1.16), (9, 1.2, em)), 540, kf(t, (o, 960), (o + .2, 1000)), 0, lac(t, o, .3, 10)); dong_co(c, m, t, troi=t * (t < h) + h * (t >= h) * 1.0 + (0 if t < h else .3 * (t - h)))
    with m.lop(1):
        if t < h + .2:
            for i in range(7): q = -90 + 175 * i; thu_dt(c, q + 40 * math.sin(t * 2 + i), 1500 + 90 * (i % 3), .62 + .12 * (i % 3), t, (1, 5, 3, 9, 2, 7, 4)[i], "so" if i % 2 else "met", 1, MAU_DT[i % 6], pha=i * 1.3, nhin=1)
            for i in range(16): u = (t * 1.4 + i / 16) % 1; c.drawCircle(-100 + (i * 170) % 1300 - 90 * u, 1640 - 90 * u, 40 + 70 * u, skia.Paint(AntiAlias=True, Color4f=_c4("#F2C890", .5 * (1 - u)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
        elif t < o:
            q = em((t - h - .2) / .2); [c.drawOval(skia.Rect.MakeLTRB(480 - r, 1500 - r * .22 + 6 * math.sin(t * 9 + r), 480 + r, 1500 + r * .22), skia.Paint(AntiAlias=True, Color4f=_c4(mm, .9 * q))) for r, mm in ((400, "#8FD3E8"), (320, "#5FB8E0"), (200, "#A8E3F2"))]; [thu_dt(c, X, 1750, .8, t, 3, "so", .3, MAU_DT[i], pha=i, nhin=(480 - X) / 400) for i, X in enumerate((130, 480, 830))]
            sv(c, p_("M-20 0 C-40 -160 30 -260 10 -360 M10 -360 C-60 -420 -140 -400 -170 -340 M10 -360 C80 -430 160 -400 180 -330 M10 -360 C0 -440 40 -480 90 -480", s="#4E7A33", v=22), 820, 1470, .9)
        else:
            k = nay((t - o) / .3); sv(c, r_(-230, -330, 460, 460, "#FFFFFF", 46) + "".join(c_(X, -100, 92, "#EEF1F4", 7) + r_(X - 40, -140, 22, 62, MUC, 6, 0) + r_(X + 18, -140, 22, 62, MUC, 6, 0) for X in (-108, 108)), 480, 1290, 1.25 * k); [thu_dt(c, X, 1790, .66, t, 3, "so", .5, MAU_DT[i], pha=i, nhin=(480 - X) / 400) for i, X in enumerate((90, 350, 610, 870))]
    dan_nhan(c, t, h + .1, 480, 520, "HỒ NƯỚC!", mau="#3E9FC4", co=110, den=o); dan_nhan(c, t, o, 480, 520, "À, Ổ ĐIỆN", mau=DO, co=110); hat_phim(c, t); toi_goc(c, .5)
@lru_cache(None)
def _tu_lanh(): return lop_svg(r_(10, 10, 420, 900, "#DDE6EA", 34) + p_("M10 330 H430", v=8) + r_(48, 190, 20, 100, "#8A95A3", 10, 5) + r_(48, 380, 20, 180, "#8A95A3", 10, 5) + r_(250, 90, 110, 90, "#FFF1B5", 6, 5) + c_(300, 88, 12, DO, 4) + p_("M270 120 H340 M270 146 H320", s="#C9A24A", v=6), 440, 920)
def S2(c, t):                       # tủ lạnh giữa đồng cỏ, bầy bám ổ, Đời ngồi chồm hổm
    b = luc(1, 0) - .08; m = May(c, kf(t, (0, 1.1), (.4, 1.0), (b, 1.03, em), (b + .22, 1.28), (9, 1.32, em)), kf(t, (b, 540), (b + .22, 650)), kf(t, (b, 960), (b + .22, 1090)), 0, lac(t, b, .25, 8)); dong_co(c, m, t)
    with m.lop(1):
        dan(c, _tu_lanh(), 200, 1530, .98, neo=(.5, 1)); sv(c, r_(-70, -70, 140, 140, "#FFFFFF", 20) + r_(-32, -36, 16, 44, MUC, 4, 0) + r_(16, -36, 16, 44, MUC, 4, 0), 480, 1180)
        P = ((300, 1640, .62), (430, 1720, .7), (590, 1590, .55))
        for i, (x, y, s) in enumerate(P): sv(c, p_(f"M480 {1200} Q{(480+x)/2+60*math.sin(i*2)} {1400} {x} {y-200*s}", s=MUC, v=16) + p_(f"M480 {1200} Q{(480+x)/2+60*math.sin(i*2)} {1400} {x} {y-200*s}", s="#FFFFFF", v=7), bong=False); thu_dt(c, x, y, s, t, 6 + 3 * i, "met", 0, MAU_DT[i], pha=i, luoi=False)
        # Đời ngồi chồm hổm: nửa thân trên và hai đầu gối
        c.save(); p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(400, 700, 1200, 1545)); c.clipPath(p); nv(c, "T", 780, 1790, 800, t, "om", mat="met" if t < b else "soc", noi=0, nx=-1, bong=False); c.restore(); sv(c, p_("M-150 0 Q-170 -130 -70 -136 Q10 -130 0 0 Z M0 0 Q-10 -130 70 -136 Q170 -130 150 0 Z", "#4F7499") + p_("M-150 0 H-20 Q-10 34 -40 36 H-140 Q-168 30 -150 0 Z M150 0 H20 Q10 34 40 36 H140 Q168 30 150 0 Z", "#6B4A33"), 780, 1600)
        [sv(c, p_("M0 0 L14 -26 L-6 -30 L10 -60", s=VANG, v=9), 640 + 260 * i, 1500 - 20 * i, 1 + .2 * math.sin(t * 20 + i), bong=False) for i in (0, 1)] if t > .8 else None
    ten_loai(c, t, .3, "HỒI CHƯA CÓ PIN", "Cả bầy bám cái ổ", y=560, den=b); 
    dan_nhan(c, t, luc(1, "hai") - .1, 480, 520, "NGỒI 2 TIẾNG RỒI!", mau=DO, co=88); hat_phim(c, t); toi_goc(c, .5)
def S3(c, t):                       # vũng nước rung, bóng đen khổng lồ phủ lên bầy
    r = luc(0, "rung") - .1; b = luc(0, "bự") - .1; bc = [r + .62 * i for i in range(6)]; L = [0, 0]
    for x in bc: q = lac(t, x, .35, 15); L[0] += q[0]; L[1] += q[1]
    m = May(c, kf(t, (0, 1.6), (r, 1.55, em), (r + .8, 1.55), (b, 1.0, em), (9, 1.04, em)), 540, kf(t, (0, 1400), (r + .8, 1400), (b, 960, em)), 0, L); q = em((t - b + .3) / 1.0); dong_co(c, m, t)
    with m.lop(1):
        c.drawOval(skia.Rect.MakeLTRB(270, 1440, 690, 1560), skia.Paint(AntiAlias=True, Color4f=_c4("#5FB8E0"))); [c.drawOval(skia.Rect.MakeLTRB(480 - R, 1500 - R * .28, 480 + R, 1500 + R * .28), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7, Color4f=_c4("#FFFFFF", max(0, 1 - R / 205)))) for x in bc if t > x for R in [205 * (t - x) / .6] if R < 205]
        for i, (X, s) in enumerate(((150, .85), (400, .7), (620, .75), (850, .9))): h = 40 * max([tat(t, x, .3) for x in bc]); thu_dt(c, X, 1720 + 30 * (i % 2) - h, s, t, 4, "so", 0, MAU_DT[i], pha=i, nhin=-1 if t < b else 0)
        if q > 0: c.save(); c.translate(480, 2150); p = skia.Path(); W = 520; p.addRoundRect(skia.Rect.MakeLTRB(-W, -1700 * q, W, 200), 120, 120); [p.addOval(skia.Rect.MakeLTRB(s * 640 - 260, -1560 * q, s * 640 + 260, -1000 * q)) for s in (-1, 1)]; c.drawPath(p, skia.Paint(AntiAlias=True, Color4f=_c4("#2A140C", .62), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))); c.restore()
    dan_nhan(c, t, r, 480, 520, "RUNG... RUNG...", mau="#8A3B1E", co=88, den=b); dan_nhan(c, t, b, 480, 520, "CON GÌ BỰ VẬY?!", mau=DO, co=96); hat_phim(c, t); toi_goc(c, .8)
def S4(c, t):                       # con voi pin bước vô, rồi quay lưng khoe bốn sợi cáp
    n = luc(0, "ba") - .15; g = luc(0, "cõng") - .1; k = luc(0, "bốn") - .5; L = [0, 0]
    for x in (.12, .5): q = lac(t, x, .3, 18); L[0] += q[0]; L[1] += q[1]
    m = May(c, kf(t, (0, 1.12), (.35, 1.0), (n, 1.02, em), (n + .2, 1.09), (k - .05, 1.11, em), (k + .2, 1.0), (9, 1.05, em)), 540, 960, 0, L); dong_co(c, m, t)
    with m.lop(1):
        bong_san(c, 480, 1500, 420, 50, 1.2)
        if t < k: y = -900 * (1 - ra(t / .18)); pin_voi(c, 480, 1510 + y, 1010, "36a", 1.5 * math.sin(t * 5), 1, 1, t)
        else:
            u = t - k; pin_voi(c, 480, 1510, 1000, "36b", 0, .9 + .1 * nay(u / .3), 0, t)
            for i in range(4):
                q = ra((u - .15 - .09 * i) / .35); X = 480 - 130 + 78 * i; s = (-1, -1, 1, 1)[i]; tx, ty = 480 + s * (330 + 60 * (i in (0, 3))) , 1100 + 210 * (i in (1, 2)) + 24 * math.sin(t * 4 + i)
                if q > 0: x1, y1 = X + (tx - X) * q, 700 + (ty - 700) * q; sv(c, p_(f"M{X} 640 Q{X+s*190*q} {560} {x1:.0f} {y1:.0f}", s=MUC, v=36) + p_(f"M{X} 640 Q{X+s*190*q} {560} {x1:.0f} {y1:.0f}", s="#F0B8C2", v=24) + g_(r_(-26, -10, 52, 58, "#F0B8C2", 10) + r_(-15, 48, 30, 26, "#C9D0D8", 4, 5), f"translate({x1:.0f} {y1:.0f})"))
        [thu_dt(c, X, 1760, .5, t, 5, "cuoi", .4, MAU_DT[i], pha=i * 2) for i, X in enumerate((110, 330, 640, 860))]
    dan_nhan(c, t, .1, 480, 500, "PIN GUTEK", mau=DO, co=136, den=n); dan_nhan(c, t, n, 480, 505, "30.000 mAh", "Pin dự phòng Gutek", mau=VANG, chu=MUC, co=112, den=k); dan_nhan(c, t, k + .3, 480, 500, "4 SỢI CÁP GẮN SẴN", mau=DO, co=80); ten_loai(c, t, .35, "VOI PIN GUTEK", "Loài tự cõng cái hồ", den=k); dan(c, dong_nho("Ảnh thật của shop", 26), 480, 1490, em((t - .5) / .2)); hat_phim(c, t); toi_goc(c, .5)
def S5(c, t):                       # sơ đồ: bồn nước, đường ống bốc hơi, tới máy còn ba phần tư
    b = luc(1, 0) - .05; d1 = luc(1, "đổi") - .1; d2 = luc(1, "nóng") - .1; e = luc(1, "Tới") - .1; q = em((t - b) / 2.2); m = May(c, kf(t, (0, 1.08), (.3, 1.0), (9, 1.03, em)))
    with m.lop(1):
        dan(c, hat("da", "#EBD3A2", do=16), 540, 960, 1.5); [sv(c, p_(f"M-40 {y} Q300 {y-60} 560 {y} T1160 {y-20}", s="#D6B77C", v=5), bong=False) for y in range(430, 1700, 130)]
        muc_ = 1 - .82 * q; sv(c, r_(110, 540, 330, 420, "#FFFFFF", 40) + p_(f"M118 {600+350*(1-muc_)} Q{190} {585+350*(1-muc_)+8*math.sin(t*6)} 275 {600+350*(1-muc_)} T432 {600+350*(1-muc_)} V920 Q432 952 400 952 H150 Q118 952 118 920 Z", "#4FA8DC", 0) + r_(110, 540, 330, 420, "none", 40)); chu(c, "30.000", 275, 860, 72, MUC); dan(c, anh_that("36a"), 275, 700, .135, 0, neo=(.5, 1))
        ong = "M440 900 H640 V1130 H480 V1280"; sv(c, p_(ong, s=MUC, v=70) + p_(ong, s="#C98B57", v=54) + (p_(ong, s="#4FA8DC", v=26, them=f'stroke-dasharray="46 26" stroke-dashoffset="{-t*220:.0f}"') if t > b else ""), bong=True)
        for t0, x, y, s in ((d1, 640, 960, 1), (d2, 560, 1130, -1)):
            if t > t0:
                for i in range(7): u = ((t - t0) * .9 + i / 7) % 1; c.drawCircle(x + s * 90 * u + 20 * math.sin(i * 3), y - 210 * u, 22 + 38 * u, skia.Paint(AntiAlias=True, Color4f=_c4("#FFFFFF", .85 * (1 - u))))
        k = _01((t - e + .8) / 1.0); sv(c, r_(330, 1270, 300, 190, "#FFFFFF", 26) + r_(630, 1330, 26, 70, "#FFFFFF", 8) + r_(346, 1286, 268 * .75 * k + 1, 158, "#4FA8DC", 16, 0) + r_(330, 1270, 300, 190, "none", 26)); chu(c, "≈ 3/4", 480, 1368, 88, MUC, nay((t - e) / .3)) if t > e else None
    if t < b: dan_nhan(c, t, .15, 480, 1130, "RÓT RA ĐỦ KHÔNG?", mau="#3E9FC4", co=88)
    dan_nhan(c, t, d1, 760, 700, "ĐỔI ĐIỆN ÁP", mau=DO, co=52); dan_nhan(c, t, d2, 260, 1120, "NÓNG DÂY", mau=DO, co=60); dan(c, dong_nho("Mức thường gặp, tùy cục pin và máy", 26), 480, 1490, em((t - e) / .2)) if t > e else None; toi_goc(c, .5)
def S6(c, t):                       # cho ăn: cận tay rút cáp, cắm vô máy, máy tỉnh lại
    a, b, d = luc(0, "rút") - .1, luc(0, "cắm") - .1, luc(0, "ngó") - .1; m = May(c, kf(t, (0, 1.1), (.3, 1.0), (d, 1.04, em), (d + .2, 1.0)))
    with m.lop(1):
        full(c, "#7FA35A"); [sv(c, p_("M0 0 Q-20 -90 -50 -130 M4 0 Q10 -100 4 -160 M8 0 Q30 -80 64 -110", s="#5F8240", v=16), x, y, 1.2, 4 * math.sin(t * 2 + x), bong=False) for y in range(560, 2100, 210) for x in range(-20 + (y % 420) // 3, 1150, 190)]
        if t < d:
            dan(c, anh_that("36b"), 250, 980, .62, -4); q = em((t - a) / .4); g = em((t - b) / .4); x = 300 + 160 * q + 130 * g; y = 640 - 60 * q + 420 * g
            k_ = _01((t - b - .4) / .4); c.save(); c.translate(700, 1560); thu_dt(c, 0, 0, 1.55, t, 1 if k_ <= 0 else int(1 + 60 * k_), "met" if k_ < .3 else "cuoi"); c.restore()
            if t > a: sv(c, p_(f"M260 660 Q{(260+x)/2} {y-240} {x} {y}", s=MUC, v=34) + p_(f"M260 660 Q{(260+x)/2} {y-240} {x} {y}", s="#F0B8C2", v=22) + g_(r_(-30, -30, 60, 74, "#F0B8C2", 10) + r_(-17, 44, 34, 30, "#C9D0D8", 4, 5), f"translate({x} {y})")); tay_minh(c, x + 60, y + 24, 1.5, -82, "nam", "T")
        else:
            u = t - d; hang(c, "36a", 480, 1050, 620, 0, k=1.0 + .06 * nay(u / .3)); sv(c, f'<ellipse cx="0" cy="0" rx="150" ry="92" fill="none" stroke="{DO}" stroke-width="16"/>', 555, 574, nay((u - .15) / .3), -4, bong=False)
    for t0, s, e in ((a, "1. RÚT CÁP", b), (b, "2. CẮM VÔ MÁY", d), (d, "3. NGÓ SỐ %", 9)): dan_nhan(c, t, t0, 480, 500 if e < 9 else 1190, s, mau="#8A3B1E", co=92, den=e)
    toi_goc(c, .4)
@lru_cache(None)
def _may_bay(): return lop_svg(p_("M40 210 Q60 120 200 110 H700 Q860 110 900 190 Q880 250 760 262 H160 Q60 262 40 210 Z", "#FFFFFF") + p_("M80 130 L20 10 H110 L200 112 Z", DO) + p_("M380 230 L260 400 H370 L560 236 Z", "#DDE6EA") + p_("M760 130 Q850 130 880 176 H770 Z", "#8FD3E8", 6) + "".join(c_(x, 170, 18, "#8FD3E8", 5) for x in range(230, 720, 64)) + p_("M60 226 H880", s=DO, v=10), 940, 420)
def S7(c, t):                       # mùa di cư: bầy bay theo máy bay, ba điều phải nhớ
    a, b, d = luc(0, "hỏi") - .15, luc(0, "xách") - .1, luc(0, "đừng") - .1; m = May(c, 1 + .012 * t)
    with m.lop(1):
        c.drawRect(skia.Rect.MakeLTRB(-500, -500, 1700, 2500), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 1800)], [_c4("#5FA8DC").toColor(), _c4("#FFE3B8").toColor()]))); [sv(c, c_(0, 0, 110, "#FFFFFF", 0, 60) + c_(110, 20, 90, "#FFFFFF", 0, 50) + c_(-100, 24, 84, "#FFFFFF", 0, 46), (x - t * v) % 1700 - 300, y, s, bong=False) for x, y, v, s in ((200, 760, 120, 1), (900, 1000, 200, 1.3), (1400, 1330, 260, 1.5), (600, 1600, 330, 1.8))]
        dan(c, _may_bay(), 470, 800 + 14 * math.sin(t * 2), .92, -6); 
        for i in range(5): X = 480 + (i - 2) * 190; Y = 1010 + abs(i - 2) * 80 + 12 * math.sin(t * 5 + i); w = 34 * math.sin(t * 14 + i); sv(c, p_(f"M-40 -100 Q-130 {-150-w} -190 {-90-w*2} Q-120 -90 -40 -60 Z M40 -100 Q130 {-150-w} 190 {-90-w*2} Q120 -90 40 -60 Z", "#FFFFFF"), X, Y, .5); thu_dt(c, X, Y, .33, t, 80, "cuoi", 0, MAU_DT[i], pha=i, luoi=False)
        for i, (t0, s, mm) in enumerate(((a, "TRÊN 100 Wh: HỎI HÃNG", "#8A3B1E"), (b, "ĐỂ HÀNH LÝ XÁCH TAY", XANH), (d, "KHÔNG SẠC KHI BAY", DO))): dan_nhan(c, t, t0, 480, 1180 + 112 * i, s, mau=mm, co=66)
    ten_loai(c, t, .1, "MÙA DI CƯ", "Bằng đường hàng không", y=540); dan(c, dong_nho("30.000 mAh x 3,7 V = khoảng 111 Wh (tự tính)", 26), 480, 1500, em((t - a) / .2)); toi_goc(c, .3)
def S8(c, t):                       # bỏ túi quần là tuột quần
    b = luc(0, "bỏ") - .1; d = luc(0, "tuột") - .05; m = May(c, kf(t, (0, 1.1), (.3, 1.0), (d, 1.02, em), (d + .15, 1.14), (9, 1.17, em)), 540, 1000, 0, lac(t, d + .15, .35, 14))
    with m.lop(1):
        nen_mau(c, t, "#FFE9BE", "#F2A65A", .6, 480, 900); q = nay((t - d) / .4, 1.2); Y = 900 + 30 * em((t - b - .3) / .4) + 470 * (q if t > d else 0)
        sv(c, p_("M170 300 H790 L820 900 H140 Z", "#1FA79A") + p_("M170 820 H790", s="#17857B", v=16) + p_("M150 860 H810 L830 1290 Q660 1350 480 1240 Q300 1350 130 1290 Z", "#FFFFFF") + "".join(dau_t for dau_t in [g_(p_("M0 14 C-34 -10 -26 -40 0 -22 C26 -40 34 -10 0 14 Z", DO, 0), f"translate({x} {y})") for x in range(210, 800, 100) for y in (960, 1060, 1160)]) + p_("M250 1300 V2200 M700 1300 V2200", s=MUC, v=170) + p_("M250 1290 V2200 M700 1290 V2200", s="#FFD9BE", v=156))
        c.save(); c.translate(0, Y); sv(c, p_("M130 0 H830 L880 700 Q880 1400 860 1500 H520 L480 420 L440 1500 H100 Q80 800 130 0 Z", "#5B82B8") + p_("M130 0 H830 L836 90 H122 Z", "#40639A") + "".join(r_(x, -8, 34, 106, "#40639A", 6, 5) for x in (230, 463, 700)) + p_("M480 90 V420", s="#2F4E80", v=8) + p_("M150 150 Q300 170 320 300 V480 H140", s=VANG, v=6, them='stroke-dasharray="18 12"')); y_ = kf(t, (b, -900), (b + .35, 250, rot_n)); 
        if t > b: hang(c, "36a", 700, y_, 330, 5); sv(c, p_("M590 190 Q700 260 840 180 L860 560 Q720 640 590 560 Z", "#4F75AB") + p_("M606 214 Q700 274 830 204", s=VANG, v=6, them='stroke-dasharray="18 12"'))
        c.restore()
    dan_nhan(c, t, .1, 480, 500, "NHƯỢC ĐIỂM: NẶNG", mau="#8A3B1E", co=88, den=d); no_sao(c, t, d + .1, 480, 590, "TUỘT!", DO, 170); toi_goc(c, .4)
rot_n = lambda u: _01(u) ** 2
def S9(c, t):                       # cả bầy no nê quanh con voi, rồi áp sát con một phần trăm
    n = gio(K.get(9, 0), 0, "Điện") - .1; e = SC_LEN[K.get(9, 0)]; z0 = e - .4; q = vo((t - z0) / .4)
    if q > .5: M0(c, 0.0); return
    if q > .02:
        m = May(c, 1 + 2.3 * q, 540 - 42 * q, 960 + 165 * q); dong_co(c, m, t)
        with m.lop(1): thu_dt(c, 480, 1500, 1.35, 0, 1, "met")
        toi_goc(c, .7); return
    m = May(c, kf(t, (0, 1.1), (.4, 1.0), (n, 1.0), (9, 1.05, em))); dong_co(c, m, t)
    with m.lop(1):
        if t < n: pin_voi(c, 480, 1400, 830, "36a", 1.5 * math.sin(t * 4), 1, 1, t); [thu_dt(c, X, 1650, .6, t, 100, "cuoi", .7, MAU_DT[i], pha=i * 1.7, luoi=False) for i, X in enumerate((120, 350, 620, 850))]
        else:
            for i, (X, Y, p_ct) in enumerate(((190, 1000, 100), (480, 1000, 63), (770, 1000, 41), (190, 1480, 22), (480, 1480, 8), (770, 1480, 1))): k = nay((t - n - .06 * i) / .25); thu_dt(c, X, Y, .78 * k, t, p_ct, "cuoi" if p_ct > 40 else "thuong" if p_ct > 10 else "met", 0, MAU_DT[i], pha=i); chu(c, f"{p_ct}%", X, Y + 44, 74, "#2A140C" if p_ct > 20 else "#8E1B2C", k) if k > .1 else None
    keu_mua(c, t, luc(0, "giỏ") - .1, 430, 1400) if t < n else None; dan_nhan(c, t, n, 480, 500, "CÒN MẤY PHẦN TRĂM?", mau=DO, co=80); quang_cao(c); hat_phim(c, t); toi_goc(c, .5)
# ---------- cảnh mới của bản 'c' ----------
def ken(c, x, y, k, t, lat=1, i=0, khan=True):                          # kền kền đeo yếm, chực sẵn
    g = math.sin(t * 5 + i * 1.7); c.save(); c.translate(x, y); c.scale(k * lat, k)
    b = p_("M-40 0 V-60 M40 0 V-60", s=MUC, v=26) + p_("M-40 0 V-60 M40 0 V-60", s="#E8A23C", v=13) + p_("M-72 4 H-10 M10 4 H72", s=MUC, v=20)
    b += p_(f"M-150 -330 Q-230 -200 -170 -60 Q-90 -20 0 -40 Q90 -20 170 -60 Q230 -200 150 -330 Q0 -400 -150 -330 Z", "#3B2B33", 12) + p_("M-150 -300 Q-190 -180 -140 -90 M150 -300 Q190 -180 140 -90 M-96 -300 Q-120 -190 -90 -90 M96 -300 Q120 -190 90 -90", s="#5B4550", v=10)
    b += "".join(c_(q, -352 + 10 * (abs(q) / 40), 40, "#F7EFE2", 9) for q in (-110, -60, 0, 60, 110))
    h = p_("M-34 -360 Q-60 -470 30 -520 M30 -360 Q20 -440 80 -500", s=MUC, v=16) + p_("M-34 -340 Q-70 -480 20 -540 Q90 -520 80 -470 Q30 -440 40 -340 Z", "#E89A92", 11)
    h += p_("M-30 -590 Q0 -690 96 -660 Q170 -640 160 -560 Q150 -490 60 -490 Q-40 -500 -30 -590 Z", "#F2ABA2", 12) + p_(f"M140 -626 Q250 -640 268 -540 Q262 -500 244 -492 Q236 -540 150 -546 Z", "#FFC93C", 11) + p_("M152 -574 Q206 -586 252 -556", s=MUC, v=8) + c_(82, -596, 32, "#FFFFFF", 8) + c_(94, -590, 12, MUC, 0) + p_("M40 -640 L118 -616", s=MUC, v=14) + p_("M-10 -668 q-20 -40 0 -60 M20 -684 q0 -40 26 -52", s=MUC, v=9)
    b += g_(h, f"rotate({4*g:.1f} 0 -360)")
    if khan: b += p_("M-70 -330 Q0 -290 76 -330 L96 -150 Q0 -110 -90 -150 Z", "#FFFFFF", 10) + p_("M-54 -270 H60 M-62 -220 H70 M-68 -170 H78", s=DO, v=9)
    sv(c, b); c.restore()
def M0(c, t):                       # con điện thoại hấp hối, kền kền đeo yếm đứng sát sau lưng, rồi cả đám đáp xuống
    p = L0(0, "một") - .3; k_ = L0(0, "Kền") - .12; m = May(c, kf(t, (0, 1.75), (k_ - .02, 1.6, em), (k_ + .25, 1.0), (9, 1.05, em)), kf(t, (0, 560), (k_, 560), (k_ + .25, 540)), kf(t, (0, 1090), (k_, 1080), (k_ + .25, 960)), 0, lac(t, k_ + .2, .4, 14)); dong_co(c, m, t)
    with m.lop(1):
        sv(c, p_("M60 1560 L240 1500 L330 1580 L560 1520 L700 1600 L960 1540 M330 1580 L290 1700 L420 1800 M700 1600 L740 1740 M560 1520 L600 1450", s="#A85A2A", v=9), bong=False)
        if t > k_ + .05:
            for i, (X, s, z) in enumerate(((120, .92, 1), (860, .98, -1))): y = 1540 - 900 * (1 - ra((t - k_ - .08 * i) / .3)); ken(c, X, y, s, t, z, i + 1)
        ken(c, 640, 1490, 1.02, t, -1, 0); bong_san(c, 430, 1530, 190, 26); thu_dt(c, 430, 1530, 1.35, t, 1, "met" if t < k_ else "so", nhin=1)
    if t < k_: dan(c, chu_to("1%", DO, 330, 22), 690, 1370, .9 + .05 * math.sin(t * 12), -6)
    dan_nhan(c, t, k_ + .1, 480, 500, "KỀN KỀN TỚI RỒI!", mau=DO, co=98); hat_phim(c, t); toi_goc(c, .7)
def M4(c, t):                       # con voi hồng xòe bốn sợi cáp có sẵn, bốn con điện thoại uống no
    a = luc(0, "cáp") - .1; h = luc(0, "khỏi") - .1; m = May(c, kf(t, (0, 1.12), (.3, 1.0), (9, 1.05, em))); dong_co(c, m, t); P = ((130, 1090, 1), (830, 1090, -1), (170, 1560, 1), (790, 1560, -1))
    with m.lop(1):
        bong_san(c, 480, 1470, 360, 44); pin_voi(c, 480, 1480, 940, "36b", 1.5 * math.sin(t * 4), 1, .4, t)
        for i, (X, Y, s) in enumerate(P):
            q = ra((t - a - .1 * i) / .35); X0 = 363 + 78 * i; no = _01((t - a - .5 - .1 * i) / 1.2); thu_dt(c, X, Y, .74, t, int(3 + 97 * no), "met" if no < .2 else "cuoi", .3 * (no > .2), MAU_DT[i], pha=i, luoi=False)
            if q > 0: tx, ty = X + s * 70, Y - 190; x1, y1 = X0 + (tx - X0) * q, 640 + (ty - 640) * q; d = f"M{X0} 640 Q{X0 - s*190*q:.0f} {560:.0f} {x1:.0f} {y1:.0f}"; sv(c, p_(d, s=MUC, v=36) + p_(d, s="#F0B8C2", v=24) + g_(r_(-26, -10, 52, 58, "#F0B8C2", 10) + r_(-15, 48, 30, 26, "#C9D0D8", 4, 5), f"translate({x1:.0f} {y1:.0f})"))
    dan_nhan(c, t, .08, 480, 500, "4 SỢI CÁP GẮN SẴN", mau=DO, co=84, den=h); dan_nhan(c, t, h, 480, 500, "KHỎI MƯỢN DÂY!", mau=XANH, co=104); hat_phim(c, t); toi_goc(c, .5)
CM = {1: ("quet", 1), 2: ("pha", lambda A, B, p: loe(A, B, p, (255, 214, 140)), .06, .28), 3: ("pha", lambda A, B, p: xoay_vong(A, B, p), .15, .3), 4: ("pha", lambda A, B, p: bui_mu(A, B, p), .2, .35), 5: ("quet", -1), 6: ("chui", 480, 900)}
CHUYEN.clear(); CHUYEN.update({v: CU[k] for k, v in K.items() if k in CU and v}); CHUYEN.update(CM); [CHUYEN.pop(k) for k in list(CHUYEN) if CHUYEN[k] is None]
het([M0, S3, S4, S2, M4, S6, S5, S7, S8, S9])
