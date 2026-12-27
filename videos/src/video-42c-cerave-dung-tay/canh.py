"""CeraVe: "Tường thành sắp sập". Tranh Đông Hồ trên giấy điệp: da mặt là tường gạch, chất béo là hồ trét, đội chà mạnh tay cạy mất hồ, đội nhẹ tay khiêng kiệu tới."""
import os
NGHI = {(2, 'cuoi'): 0.3, (4, 'cuoi'): 0.35, (5, 'cuoi'): 0.4, (1, 'cuoi'): 0.75, (6, 'cuoi'): 0.3, (3, 'cuoi'): 0.35, (7, 'cuoi'): 0.35, (8, 1): 0.05, (8, 'cuoi'): 0.35, (9, 'cuoi'): 0.8, (0, 'cuoi'): 0.2}
exec(open(os.environ.get("DAU_PHIM", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/dau_phim.py"), encoding="utf-8").read())
K = {5: 1, 1: 2, 7: 3, 3: 4, 4: 5, 6: 6, 8: 7, 9: 8, 10: 9}; TEM = ('SỮA RỬA MẶT CERAVE', '42', '#2E7A4B')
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

SON, HOE, CHAM, THAN, DIEP, LUC, NAU = "#C8372D", "#F0B429", "#2E5E7E", "#2A211C", "#F3E3BE", "#4F8A5B", "#8A4B2A"
def in_go(A, B, p):                                                   # bản khắc gỗ ập xuống rồi nhấc lên, in ra cảnh mới
    o = (A if p < .5 else B).copy(); q = min(1, (1 - abs(2 * p - 1)) * 1.5); h = int(1960 * em(q)); d = ImageDraw.Draw(o); y1 = max(40, h - 20)
    if h > 10:
        d.rectangle([0, 0, 1080, y1], fill=_hex("#9A6234")[:3]); d.rectangle([0, y1 - 40, 1080, y1], fill=_hex("#6B3F1E")[:3])
        for i in range(12): x = 40 + 92 * i; d.line([(x + 14 * math.sin(k * .5 + i), y1 - 1920 + 60 * k) for k in range(33)], fill=_hex("#7F4C26")[:3], width=6)
    return o
def quat_giay(A, B, p):                                               # quạt giấy xòe ra che cảnh rồi lộ cảnh mới
    o = A.copy(); g = 200 * em(p); m = Image.new("L", A.size, 0); ImageDraw.Draw(m).pieslice([480 - 2600, 1960 - 2600, 480 + 2600, 1960 + 2600], 170, 170 + g, fill=255); o.paste(B, (0, 0), m); d = ImageDraw.Draw(o)
    if .02 < p < .97:
        for k in range(5): a = math.radians(170 + g - 7 * k); a2 = math.radians(170 + g - 7 * k - 7); d.polygon([(480, 1960), (480 + 2600 * math.cos(a), 1960 + 2600 * math.sin(a)), (480 + 2600 * math.cos(a2), 1960 + 2600 * math.sin(a2))], fill=_hex((SON, HOE)[k % 2])[:3])
    return o
def khoi_may(A, B, p):                                                # mây ngũ sắc cuộn từ hai bên khép lại rồi mở
    im = (A if p < .5 else B).copy(); q = em(min(1, (1 - abs(2 * p - 1)) * 1.35)); d = ImageDraw.Draw(im)
    for s in (0, 1):
        for j in range(9):
            for k, mm in enumerate((HOE, SON, DIEP)): r = 190 - 52 * k; x = -230 + 800 * q - 46 * k if s == 0 else 1310 - 800 * q + 46 * k; y = 110 + 220 * j; d.ellipse([x - r, y - r, x + r, y + r], fill=_hex(mm)[:3], outline=_hex(THAN)[:3], width=8); (d.rectangle([-10, y - r, max(-10, x), y + r], fill=_hex(mm)[:3]) if s == 0 else d.rectangle([min(1090, x), y - r, 1090, y + r], fill=_hex(mm)[:3])) if k == 0 else None
    return im
CU = dict({1: ("pha", in_go, .12, .35), 2: ("pha", quat_giay, .05, .4), 3: ("quet", 1), 4: ("pha", lambda A, B, p: xe_doi(A, B, p), .05, .35), 5: ("pha", khoi_may, .2, .45), 6: ("chui", 480, 900), 7: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#8FC3D6", 1), .1, .35), 8: ("pha", in_go, .12, .35), 9: ("doc", -1), 10: ("pha", quat_giay, .05, .4)})
# ---------- giấy điệp, khung tranh ----------
@lru_cache(None)
def _van_in():                                                       # lớp phủ nhân: thớ giấy, chỗ mực ăn không đều
    rd = np.random.RandomState(3); a = np.asarray(Image.fromarray(rd.randn(480, 270).astype(np.float32)).resize((540, 960), Image.BICUBIC)) * .5 + np.asarray(Image.fromarray(rd.randn(60, 34).astype(np.float32)).resize((540, 960), Image.BICUBIC)) * .6; g = np.clip(252 + a * 6, 222, 255).astype(np.uint8); im = Image.fromarray(np.stack([g, (g * .992).astype(np.uint8), (g * .972).astype(np.uint8)], 2)).resize((1080, 1920), Image.BICUBIC); d = ImageDraw.Draw(im)
    for _ in range(420): x, y, t_ = rd.randint(0, 1080), rd.randint(0, 1920), rd.rand() * 3.14; l = rd.randint(8, 34); d.line([x, y, x + l * math.cos(t_), y + l * math.sin(t_)], fill=(226, 210, 178), width=2)
    return _sk(im)
def in_(c, k=1.0): c.drawImageRect(_van_in(), skia.Rect.MakeWH(1080, 1920), LAY_, skia.Paint(BlendMode=skia.BlendMode.kMultiply)); toi_goc(c, .25 * k)
def giay(c, mau=DIEP): full(c, mau)
def vien_tranh(c, mau=SON):                                           # hai đường viền tranh
    for d, w, m in ((16, 12, THAN), (34, 6, mau)): c.drawRect(skia.Rect.MakeLTRB(d, d, 1080 - d, 1920 - d), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color4f=_c4(m)))
def may_co(c, x, y, k, mau=HOE, m2=SON): sv(c, p_("M-150 40 A46 46 0 0 1 -120 -40 A70 70 0 0 1 0 -80 A64 64 0 0 1 112 -34 A44 44 0 0 1 150 40 Z", mau, 10) + p_("M-90 20 A34 34 0 1 1 -40 -10 M-10 16 A42 42 0 1 1 52 -14 M80 22 A24 24 0 1 1 108 -4", s=m2, v=9), x, y, k, bong=False)
def song_co(c, y, t, mau=CHAM, m2="#8FC3D6"):                          # sóng vảy cá kiểu cổ
    for j in range(5):
        for i in range(10): X = -80 + 130 * i + 65 * (j % 2) - (t * 60) % 130; Y = y + 62 * j; [c.drawCircle(X, Y + 70, r, skia.Paint(AntiAlias=True, Color4f=_c4(m))) for r, m in ((76, THAN), (68, mau), (46, m2), (24, mau))]
    c.drawRect(skia.Rect.MakeLTRB(-300, y + 340, 1500, 3000), skia.Paint(Color4f=_c4(mau)))
def dau_trien(c, t, t0, s, x, y, k=1.0, den=9e9):                      # dấu triện son vuông đóng cái cộp
    if not t0 <= t < den: return
    u = _01((t - t0) / .12); dan(c, _trien(s), x, y, k * (1 + 1.2 * (1 - u) ** 2), -5, mo=u)
@lru_cache(None)
def _trien(s): f = 210 if len(s) <= 3 else 250; a = lop_svg(r_(8, 8, f, 150, SON, 14, 0) + r_(22, 22, f - 28, 122, "none", 8, 0).replace('fill="none"', f'fill="none" stroke="{DIEP}" stroke-width="6"'), f + 16, 166, .5, 0); u = skia.Surface(int(a.w * 2), int(a.h * 2)); q = u.getCanvas(); q.clear(0); q.scale(2, 2); dan(q, a, a.w / 2, a.h / 2); chu(q, s, a.w / 2, a.h / 2 + 2, 84, DIEP); return Lop(u.makeImageSnapshot().withDefaultMipmaps(), a.w, a.h)
# ---------- tường, dầu, quân ----------
def tuong(c, x0, y0, cot, hang_, w=150, h=84, ho=1.0, rung=0.0, t=0.0, len_=1.0, seed=1, nen_="#3A2A22"):
    """ho 1: hồ trét đầy, 0: khe trống. len_ 0..1: số gạch đã xây từ dưới lên."""
    rd = random.Random(seed); W, H = cot * w, hang_ * h; n = 0; tong = hang_ * (cot + 1)
    if len_ >= 1: c.drawRect(skia.Rect.MakeLTRB(x0 - 10, y0 - 10, x0 + W + 10, y0 + H + 10), skia.Paint(Color4f=_c4(THAN))); c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + W, y0 + H), skia.Paint(Color4f=_c4(_tron(nen_, "#F7EBCB", ho))))
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 40, y0 - 900, x0 + W + 40, y0 + H + 4))
    for j in range(hang_ - 1, -1, -1):
        for i in range(cot + 1):
            x = x0 + i * w - (w / 2 if j % 2 else 0); xa, xb = max(x0, x), min(x0 + W, x + w); mm = rd.choice(("#D0573A", "#C64A32", "#DB6B45", "#B9412C")); a_, b_ = rd.uniform(-1, 1), rd.uniform(-1, 1); n += 1
            if xb - xa < 20: continue
            u = _01(len_ * (tong + 3) - n) if len_ < 1 else 1
            if u <= 0: continue
            g = 9; c.save(); c.translate((xa + xb) / 2 + rung * a_ * 7 * math.sin(t * 40 + n), y0 + j * h + h / 2 + rung * b_ * 6 * math.cos(t * 37 + n) - 500 * (1 - u) ** 2); c.rotate(rung * a_ * 5); R = skia.Rect.MakeLTRB(-(xb - xa) / 2 + g, -h / 2 + g, (xb - xa) / 2 - g, h / 2 - g); c.drawRoundRect(R.makeOutset(4, 4), 9, 9, skia.Paint(AntiAlias=True, Color4f=_c4(THAN))); c.drawRoundRect(R, 6, 6, skia.Paint(AntiAlias=True, Color4f=_c4(mm))); c.drawLine(R.left() + 14, R.top() + 14, R.left() + 14 + (xb - xa) * .35, R.top() + 14, skia.Paint(AntiAlias=True, StrokeWidth=6, Color4f=_c4("#F2A07A"))); c.restore()
    c.restore()
def _tron(a, b, k): A, B = _hex(a), _hex(b); return "#%02X%02X%02X" % tuple(int(A[i] + (B[i] - A[i]) * _01(k)) for i in range(3))
def dau_nhot(c, x, y, k, t, i=0, mat=True): g = 5 * math.sin(t * 5 + i); sv(c, p_(f"M-90 0 C-96 -70 -30 -92 10 -80 C70 -90 104 -40 92 4 C96 50 60 60 56 {92+g:.0f} C54 112 30 110 30 {88+g:.0f} C28 60 -14 58 -18 {70-g:.0f} C-22 96 -50 90 -50 {66-g:.0f} C-52 50 -90 50 -90 0 Z", HOE, 10) + p_("M-50 -40 Q-24 -62 6 -58", s="#FBE7A6", v=12) + ("".join(c_(s * 30, -14, 15, "#FFF8E6", 6) + c_(s * 30 + 3, -12, 6, THAN, 0) for s in (-1, 1)) + p_("M-26 18 Q0 42 26 18", s=THAN, v=8) if mat else ""), x, y, k)
def bui(c, x, y, k, t, i=0): sv(c, "".join(p_("M0 -40 L9 -66 L-9 -66 Z", "#6B6259", 6, them=f'transform="rotate({a})"') for a in range(0, 360, 60)) + c_(0, 0, 44, "#8A8074", 9) + "".join(c_(s * 15, -6, 9, "#FFF8E6", 4) for s in (-1, 1)) + p_("M-12 16 h24", s=THAN, v=6), x, y, k, 10 * math.sin(t * 4 + i))
def quan(c, x, y, k, t, i=0, ao=SON, do="ban_chai", hieu="gian", chay=1.0, lat=1):      # quân tranh cổ: nón dấu, áo nẹp, cầm đồ nghề
    g = math.sin(t * 14 + i * 1.6) * chay; c.save(); c.translate(x, y - 14 * abs(g)); c.scale(k * lat, k)
    b = "".join(p_(f"M{s*26} -60 L{s*26+30*g*s:.0f} 0 h30", s=THAN, v=32) + p_(f"M{s*26} -60 L{s*26+30*g*s:.0f} 0 h30", s="#EBC49A", v=17) for s in (-1, 1))
    b += p_("M-74 -60 L-56 -210 Q0 -240 56 -210 L74 -60 Q0 -36 -74 -60 Z", ao, 10) + p_("M0 -222 V-52", s=HOE, v=15) + p_("M-66 -118 H66", s=HOE, v=15) + c_(0, -262, 58, "#EBC49A", 9) + p_("M-96 -286 L0 -386 L96 -286 Q0 -258 -96 -286 Z", HOE, 10) + c_(0, -390, 13, SON, 7) + p_("M-60 -302 L0 -356 L60 -302", s=NAU, v=6)
    b += ("".join(p_(f"M{s*34} -284 L{s*10} -274", s=THAN, v=9) + c_(s * 22, -262, 7, THAN, 0) for s in (-1, 1)) + p_("M-40 -232 Q-14 -252 0 -240 Q14 -252 40 -232", s=THAN, v=9)) if hieu == "gian" else ("".join(p_(f"M{s*22-11} -262 q11 -14 22 0", s=THAN, v=7) for s in (-1, 1)) + p_("M-16 -240 Q0 -224 16 -240", s=THAN, v=7) + c_(-38, -246, 9, "#E8836B", 0) + c_(38, -246, 9, "#E8836B", 0))
    v = 24 * g
    if do == "ban_chai": b += p_(f"M56 -190 L118 {-206+v:.0f}", s=THAN, v=30) + p_(f"M56 -190 L118 {-206+v:.0f}", s=ao, v=17) + g_(r_(-18, -120, 36, 170, NAU, 10, 9) + r_(-44, -176, 88, 62, HOE, 10, 9) + "".join(p_(f"M{q} -176 V-206", s=THAN, v=7) for q in range(-36, 44, 14)), f"translate(122 {-196+v:.0f}) rotate(26)")
    elif do == "khan": b += p_(f"M56 -190 L122 {-176+v*.5:.0f}", s=THAN, v=30) + p_(f"M56 -190 L122 {-176+v*.5:.0f}", s=ao, v=17) + "".join(c_(130 + dx, -186 + dy + v * .5, r, "#FFFDF4", 7) for dx, dy, r in ((0, 0, 32), (30, -22, 24), (34, 14, 20)))
    elif do == "kieu": b += p_("M56 -190 L70 -300", s=THAN, v=30) + p_("M56 -190 L70 -300", s=ao, v=17)
    sv(c, b, bong=False); c.restore()
@lru_cache(None)
def _mat_g(mat):
    def f(q):
        q.translate(540, 640); q.scale(3.0, 3.0); p = khop.tu_the(mat=mat); cx, cy = khop.MAT_TAM["G"]; q.translate(-cx, -cy); khop.dau(q, "G", p, khop.Bien())
    return ve_lop(("matg", mat), 1080, 1280, f, 1)
def mat_can(c, x, y, k, mat="vui", gach=0.0, t=0.0, rung=0.0):        # mặt Nợ cận, hai má lộ gạch
    c.save(); c.translate(x, y); c.scale(k, k); dan(c, _mat_g(mat), 0, 0)
    if gach > 0:
        for X, Y, rx, ry in ((-172, 128, 112, 82), (150, 108, 96, 74)): c.save(); q = skia.Path(); P = [(X + rx * gach * (1 + .12 * math.sin(a * 7)) * math.cos(a), Y + ry * gach * (1 + .14 * math.cos(a * 6)) * math.sin(a)) for a in np.arange(0, 6.28, .16)]; q.addPoly([skia.Point(*z) for z in P], True); c.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=12, Color4f=_c4(THAN))); c.clipPath(q, True); tuong(c, X - 150, Y - 126, 4, 6, 76, 42, .1, rung, t); c.restore()
    c.restore()

def S0(c, t):                       # ngón tay quẹt má kêu kít kít, rồi má nứt lộ gạch
    a = luc(0, "tưởng", K.get(0, 0)) - .1; b = luc(0, "Tường", K.get(0, 0)) - .1 if False else gio(K.get(0, 0), 0, "thành") - .35; z = kf(t, (0, 2.3), (a, 2.1, em), (a + .3, 1.0), (b, 1.03, em), (b + .16, 1.22), (9, 1.28, em)); m = May(c, z, kf(t, (0, 330), (a, 330), (a + .3, 540), (b, 540), (b + .16, 500)), kf(t, (0, 1120), (a, 1120), (a + .3, 960), (b, 960), (b + .16, 1050)), 0, lac(t, b, .7, 14))
    with m.lop(1):
        giay(c, HOE); [may_co(c, x, y, s, DIEP) for x, y, s in ((130, 640, .9), (850, 700, .8), (900, 1500, 1), (90, 1560, 1))]; mat_can(c, 480, 1040, 1.0, "nghi" if t < a else "cuoi" if t < b else "soc", ra((t - b) / .3), t, 1.0 if t > b else 0)
        if t < b: g = 46 * math.sin(t * 17) * (t < a + .1); tay_minh(c, 270 + g, 1250, 1.75, 12, "chi", "G")
        [sv(c, p_("M-22 -14 L18 -20 L24 12 L-10 20 Z", "#D0573A", 7), 200 + 130 * i, 1230 + 900 * max(0, t - b - .1 * i) ** 2, 1, t * 200 + i * 40) for i in range(5)] if t > b + .1 else None
    if t < a: [dan(c, chu_to("KÍT!", SON, 150, 16), x, y, nay((t - t0) / .15) * (1 + .06 * math.sin(t * 30)), r) for t0, x, y, r in ((-.2, 660, 700, 12), (.35, 300, 560, -10), (.9, 700, 900, 8))if t > t0]
    dan_nhan(c, t, a, 480, 500, "TƯỞNG SẠCH HẢ?", mau=CHAM, co=100, den=b); dan_nhan(c, t, b, 480, 500, "TƯỜNG SẮP SẬP!", mau=SON, co=104); in_(c)
def S1(c, t):                       # xây tường: gạch xếp lên, bay trét hồ
    g_1, h_ = luc(0, "Tế") - .1, luc(0, "chất") - .15; m = May(c, kf(t, (0, 1.0), (g_1, 1.02, em), (g_1 + .25, 1.5), (h_ - .02, 1.52), (h_ + .2, 1.35), (9, 1.2, em)), kf(t, (g_1, 540), (g_1 + .25, 430)), kf(t, (g_1, 960), (g_1 + .25, 1050)))
    with m.lop(1):
        giay(c); vien_tranh(c); may_co(c, 180, 560, .8); may_co(c, 830, 610, .7, LUC, DIEP); sv(c, r_(-100, 1420, 1300, 600, LUC, 0, 10), bong=False); tuong(c, 105, 748, 5, 8, 150, 84, .25 + .75 * _01((t - h_) / .7), 0, t, min(1, .05 + t / max(.5, g_1 - .1)))
        if g_1 < t < h_: c.drawRoundRect(skia.Rect.MakeXYWH(405 - 8, 1000 - 8, 150 + 16, 84 + 16), 14, 14, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=14, Color4f=_c4(HOE)))
        if t > h_: u = _01((t - h_) / 1.3); X, Y = 150 + 640 * ((u * 3) % 1), 836 + 168 * int(u * 3); sv(c, p_("M-90 0 L70 -40 L70 40 Z", "#C9D3DC", 10) + p_("M70 0 H110 V-50 H180", s=THAN, v=26) + p_("M112 -50 H180", s=NAU, v=26) + p_("M-60 -6 Q10 -50 60 -30 L60 24 Q0 30 -60 -6 Z", "#F7EBCB", 8), X, Y, 1, 4 * math.sin(t * 14))
        if t < g_1: quan(c, 890, 1590, .95, t, 0, CHAM, "khan", "vui", .5, -1)
    dan_nhan(c, t, .1, 480, 480, "DA LÀ BỨC TƯỜNG", mau=CHAM, co=96, den=g_1); dan_nhan(c, t, g_1, 480, 480, "TẾ BÀO = GẠCH", mau=SON, co=104, den=h_); dan_nhan(c, t, h_, 480, 480, "CHẤT BÉO = HỒ TRÉT", mau=NAU, co=84); dan(c, dong_nho("Hình minh họa lớp ngoài của da", 28), 480, 1460); in_(c)
DO_B = [(200, 860, .9), (430, 800, .7), (690, 880, 1.0), (330, 1080, 1.0), (590, 1130, .8), (770, 1130, .7)]
def S2(c, t):                       # tường dính dầu bụi, Đời chỉ huy vẫy đội chà mạnh tay
    k_ = luc(0, "Kêu") - .1; m = May(c, kf(t, (0, 1.25), (k_ - .05, 1.2, em), (k_ + .2, 1.0)), 480 if t < k_ else 540, 960)
    with m.lop(1):
        giay(c); vien_tranh(c); sv(c, r_(-100, 1420, 1300, 600, LUC, 0, 10), bong=False); tuong(c, 105, 748, 5, 8, 150, 84, 1, 0, t); [dau_nhot(c, x, y, s * nay(t / .3 - .1 * i), t, i) for i, (x, y, s) in enumerate(DO_B)]; [bui(c, x, y, .8, t, i) for i, (x, y) in enumerate(((560, 940), (240, 980), (790, 990), (460, 1190), (150, 1190)))]
        if t > k_: [quan(c, 1180 - 900 * ra((t - k_ - .1 - .07 * i) / .5) + 172 * i, 1640 + 24 * (i % 2), .95, t, i, SON, "ban_chai", "gian", 1, -1) for i in range(5)]; nv(c, "T", 190, 1700, 640, t, "len_phai", mat="gian", nx=1)
    dan_nhan(c, t, .1, 480, 480, "DẦU VỚI BỤI ĐẦY!", mau=NAU, co=96, den=k_); dan_nhan(c, t, k_, 480, 480, "ĐỘI CHÀ MẠNH TAY", mau=SON, co=88); in_(c)
def S3(c, t):                       # quân chà ào ào, hồ văng tứ tung
    b = luc(0, "cạy") - .1; m = May(c, kf(t, (0, 1.1), (b, 1.05), (b + .18, 1.35), (9, 1.4, em)), 500, kf(t, (b, 960), (b + .18, 1050)), 0, [7 * math.sin(t * 57), 7 * math.cos(t * 49)]); ho = 1 - _01((t - .2) / 1.3)
    with m.lop(1):
        giay(c, "#F2C6A0"); sv(c, r_(-100, 1420, 1300, 600, LUC, 0, 10), bong=False); tuong(c, 105, 748, 5, 8, 150, 84, ho, .3 + .5 * (1 - ho), t); [quan(c, 120 + 230 * i + 30 * math.sin(t * 9 + i), 1240 + 230 * (i % 2), .9, t, i, SON, "ban_chai", "gian", 1.4, 1 if i % 2 else -1) for i in range(4)]; rd = random.Random(7)
        for i in range(22): u = (t * 1.7 + rd.random()) % 1; x, y = rd.uniform(120, 850), rd.uniform(800, 1350); sv(c, p_("M-20 -10 L16 -16 L22 10 L-8 18 Z", "#F7EBCB", 7), x + 260 * u * rd.choice((-1, 1)), y - 200 * u + 460 * u * u, 1.0, 400 * u + i * 30)
        nv(c, "G", 820, 1760, 720, t, "la_lang", mat="soc", nx=-1)
    dan_nhan(c, t, .08, 480, 480, "CHÀ MẠNH TAY...", mau=CHAM, co=104, den=b); dan_nhan(c, t, b, 480, 480, "CẠY LUÔN HỒ RỒI!", mau=SON, co=100); in_(c)
def S4(c, t):                       # khe trống, nước thoát ra; ba dấu triện: căng, khô, rát; kít kít
    a = luc(0, "căng") - .15; b1, b2, b3 = a, luc(0, "khô") - .12, luc(0, "rát") - .12; k_ = luc(0, "Kít") - .1; m = May(c, kf(t, (0, 1.2), (a - .3, 1.05, em), (a - .28, 1.0), (k_, 1.02, em), (k_ + .2, 1.3), (9, 1.34)), kf(t, (k_, 540), (k_ + .2, 420)), kf(t, (k_, 960), (k_ + .2, 1080)))
    with m.lop(1):
        if t < a - .28:
            giay(c, "#F2C6A0"); tuong(c, -45, 740, 7, 10, 150, 84, .04, .25, t); rd = random.Random(2)
            for i in range(14): u = (t * .8 + rd.random()) % 1; x, y = rd.uniform(60, 900), rd.uniform(900, 1420); sv(c, p_("M0 -34 C22 0 26 14 0 26 C-26 14 -22 0 0 -34 Z", "#8FC3D6", 9), x + 14 * math.sin(t * 5 + i), y - 380 * u, 1.3 * (1 - u * .5), bong=False)
        else: giay(c, "#E8836B"); [may_co(c, x, y, s, DIEP) for x, y, s in ((110, 1560, 1), (880, 1540, 1))]; mat_can(c, 480, 1060, 1.0, "met" if t < k_ else "soc", 1, t, .25); tay_minh(c, 250 + 44 * math.sin(t * 17), 1290, 1.75, 12, "chi", "G") if t > k_ else None
    dan_nhan(c, t, .1, 480, 480, "HỒ TRÔI, NƯỚC THOÁT", mau=CHAM, co=80, den=a - .28); [dau_trien(c, t, t0, s, x, 530, 1.05, k_) for t0, s, x in ((b1, "CĂNG", 190), (b2, "KHÔ", 480), (b3, "RÁT", 760))]
    if t > k_: [dan(c, chu_to("KÍT!", HOE, 150, 16), x, y, nay((t - k_ - d) / .15) * (1 + .06 * math.sin(t * 30)), r) for d, x, y, r in ((0, 640, 700, 12), (.3, 270, 540, -10))if t > k_ + d]
    in_(c)
def S5(c, t):                       # đám rước: quân áo xanh khiêng kiệu, chai sữa rửa mặt che lọng
    n = luc(0, "Sữa") - .15; d = luc(0, "cho") - .1; u = ra((t - n) / .5); m = May(c, kf(t, (0, 1.1), (n, 1.0, em), (d, 1.03, em), (d + .2, 1.16), (9, 1.2, em)), kf(t, (d, 540), (d + .2, 520)), kf(t, (d, 960), (d + .2, 1030)))
    with m.lop(1):
        giay(c, "#F6DFA0"); vien_tranh(c, LUC); quang(c, 480, 900, 620, "#FFF8E6", .9); [may_co(c, x + 12 * math.sin(t + x), y, s, mm, DIEP) for x, y, s, mm in ((140, 640, .8, SON), (850, 760, .8, CHAM), (90, 1040, .6, LUC))]; sv(c, r_(-100, 1480, 1300, 600, LUC, 0, 10), bong=False)
        if t < n: nv(c, "G", 480, 1600, 900, t, "len_phai", mat="gian")
        else:
            X = 480 + 1000 * (1 - u); y = 6 * math.sin(t * 9); hang(c, "42", X, 1360 + y, 420, 0, neo=(.5, 1)); sv(c, r_(-330, -30, 660, 76, SON, 14, 12) + "".join(p_(f"M{q} -26 L{q+24} 8 L{q} 42 L{q-24} 8 Z", HOE, 6) for q in range(-270, 300, 90)) + p_("M-520 8 H-330 M330 8 H520", s=THAN, v=34) + p_("M-520 8 H-330 M330 8 H520", s=NAU, v=19), X, 1370 + y); [quan(c, X + s * 390, 1690, 1.0, t, i, CHAM, "kieu", "vui", .7, -s) for i, s in enumerate((-1, 1))]; giay_mau(c, t, n + .3)
    dan_nhan(c, t, .08, 480, 480, "ĐỔI LIỀN!", mau=SON, co=116, den=n); dan_nhan(c, t, n + .25, 480, 470, "SỮA RỬA MẶT CERAVE", mau=LUC, co=84, den=d); dan_nhan(c, t, d, 480, 470, "DA THƯỜNG TỚI DA DẦU", mau=LUC, co=74); dan(c, dong_nho("Ảnh thật của shop", 28), 480, 1452, em((t - n) / .2)) if t > n else None; in_(c)
def hat_rua(c, x, y, k, rot=0, t=0, mat=False): c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); g = 9 * math.sin(t * 7 + x); sv(c, p_(f"M0 50 Q{g:.0f} 90 {-g:.0f} 130 T0 210", s=THAN, v=34) + p_(f"M0 50 Q{g:.0f} 90 {-g:.0f} 130 T0 210", s=HOE, v=18) + c_(0, 0, 62, "#5FA3C4", 11) + p_("M-34 -24 Q-20 -44 4 -44", s="#DDF0F5", v=11) + ("".join(c_(s * 21, -4, 10, THAN, 0) for s in (-1, 1)) + p_("M-18 20 Q0 38 18 20", s=THAN, v=8) if mat else ""), bong=False); c.restore()
def S6(c, t):                       # một hạt hai đầu; cả bầy ôm cục dầu rồi theo sóng trôi
    d1, d2, o, tr = luc(0, "nước") - .15, gio(K.get(6, 0), 0, "thích", 2) - .1, luc(0, "ôm") - .15, luc(0, "trôi") - .35; m = May(c, kf(t, (0, 1.15), (.35, 1.0), (o - .01, 1.03), (o, 1.12), (o + .3, 1.0)))
    with m.lop(1):
        giay(c, "#CFE3DC"); vien_tranh(c, CHAM)
        if t < o:
            hat_rua(c, 480, 860, 2.0, 0, t, True); [sv(c, p_("M0 -34 C22 0 26 14 0 26 C-26 14 -22 0 0 -34 Z", "#8FC3D6", 9), 480 + s * (250 + 12 * math.sin(t * 5)), 820 + 60 * i, 1.4) for s in (-1, 1) for i in (0, 1)] if t > d1 else None; dau_nhot(c, 480, 1370 + 8 * math.sin(t * 5), 1.05, t) if t > d2 else None; sv(c, r_(-100, 1520, 1300, 600, "#8FC3D6", 0, 10), bong=False)
        else:
            u = t - o; q = ra(u / .45); X = 480 + 760 * vo(_01((t - tr) / .9)); Y = 960 + 300 * em((t - tr + .3) / .6); [hat_rua(c, X + (215 + 420 * (1 - q)) * math.sin(math.radians(a)), Y - (215 + 420 * (1 - q)) * math.cos(math.radians(a)), .92, a, t) for a in range(0, 360, 36)]; dau_nhot(c, X, Y, 1.15, t); song_co(c, 1330, t * 3)
    if t < o: dan_nhan(c, t, d1, 480, 480, "ĐẦU THÍCH NƯỚC", mau=CHAM, co=96, den=d2); dan_nhan(c, t, d2, 480, 480, "ĐUÔI THÍCH DẦU", mau="#B8801A", co=96, den=o)
    dan_nhan(c, t, .08, 480, 480, "MỖI HẠT HAI ĐẦU", mau=NAU, co=92, den=d1); dan_nhan(c, t, o, 480, 480, "ÔM CỤC DẦU", mau=LUC, co=116, den=tr); dan_nhan(c, t, tr, 480, 480, "TRÔI THEO NƯỚC", mau=CHAM, co=96); dan(c, dong_nho("Hình minh họa hạt làm sạch", 28), 480, 1465); in_(c)
def S7(c, t):                       # soi nhãn thật có ba loại ceramide, rồi xô hồ đổ vô khe gạch
    h = luc(0, "cũng") - .1; b = luc(0, "ba") - .1; m = May(c, kf(t, (0, 1.0), (.1, 1.0), (.5, 1.0), (h, 1.05)))
    with m.lop(1):
        if t < h:
            z = em((t - .1) / .5); giay(c, "#DCE8CF"); vien_tranh(c, LUC); W = 430 + 560 * z; H = W * 2413 / 1093; X, Y = 480 + 40 * z, 1010 + (1010 - 1010 - H * .24) * z * .9; hang(c, "42", X, Y, W); q = nay((t - b) / .3); ex, ey = X - .045 * W, Y + (.768 - .5) * H; sv(c, f'<ellipse rx="{.41*W:.0f}" ry="{.072*W:.0f}" fill="none" stroke="{SON}" stroke-width="16"/>', ex, ey, q, -1, bong=False) if t > b else None
        else:
            u = t - h; giay(c); vien_tranh(c); sv(c, r_(-100, 1420, 1300, 600, LUC, 0, 10), bong=False); tuong(c, 105, 748, 5, 8, 150, 84, _01(u / .9), 0, t); X = 200 + 520 * _01(u / 1.2); c.save(); c.translate(X, 700); c.rotate(100); sv(c, p_("M-80 -80 H80 L62 90 H-62 Z", HOE, 11) + p_("M-80 -80 Q0 -190 80 -80", s=THAN, v=11), bong=False); c.restore(); sv(c, p_("M-30 0 Q-34 70 -22 110 H24 Q34 60 30 0 Z", "#F7EBCB", 9), X + 90, 720, bong=False); quan(c, 850, 1650, 1.05, t, 0, CHAM, "khan", "vui", .5, -1)
    dan_nhan(c, t, b, 480, 480, "3 LOẠI CERAMIDE", mau=LUC, co=96, den=h); dan_nhan(c, t, h, 480, 480, "CÙNG LOẠI VỚI HỒ TRÉT", mau=NAU, co=72); dan(c, dong_nho("Theo chữ in trên nhãn chai", 28), 480, 1465); in_(c)
def S8(c, t):                       # tranh tứ bình: bốn bước, rồi mặt trời mặt trăng
    T = [luc(0, "Nước") - .1, luc(0, "xoa") - .1, luc(0, "xả") - .1, luc(0, "thấm") - .1]; s_, d_ = luc(0, "Sáng") - .12, luc(0, "tối") - .1; m = May(c, 1 + .008 * t)
    with m.lop(1):
        if t < s_:
            giay(c, NAU)
            for i, (t0, mm, s1, s2) in enumerate(zip(T, ("#F6DFA0", "#F2C6A0", "#CFE3DC", "#DCE8CF"), ("NƯỚC", "XOA", "XẢ", "THẤM"), ("ẤM", "NHẸ", "SẠCH", "KHÔ"))):
                if t < t0: continue
                k = ra((t - t0) / .25); X = 34 + 226 * i; c.save(); c.translate(0, -1500 * (1 - k)); sv(c, r_(X, 480, 212, 950, mm, 4, 10) + r_(X - 8, 462, 228, 26, SON, 13, 8) + r_(X - 8, 1420, 228, 26, SON, 13, 8), bong=False); chu(c, s1, X + 106, 570, 58, SON); chu(c, s2, X + 106, 640, 58, SON); x, y = X + 106, 1000; g = math.sin(t * 6)
                if i == 0: sv(c, p_("M-80 -30 H80 Q74 70 30 76 H-30 Q-74 70 -80 -30 Z", CHAM, 10) + c_(0, -30, 80, "#8FC3D6", 9, 20) + "".join(p_(f"M{q} -70 q-22 -34 0 -68 t0 -68", s=NAU, v=10) for q in (-36, 0, 36)), x, y + 90)
                if i == 1: mat_can(c, x, y + 60, .28, "vui"); [sv(c, c_(0, 0, r, "#FFFDF4", 6), x + dx + 6 * g, y + 100 + dy, 1, bong=False) for dx, dy, r in ((-58, 0, 22), (50, 10, 24), (-34, 30, 16), (66, -20, 14))]; vong_song(c, t % .8, 0, x - 50, y + 95, 40, SON, 8, .7)
                if i == 2: mat_can(c, x, y + 60, .28, "cuoi"); [sv(c, p_("M0 -34 C22 0 26 14 0 26 C-26 14 -22 0 0 -34 Z", "#5FA3C4", 9), x - 70 + 46 * j, y - 150 + 380 * ((t * 1.3 + j * .29) % 1), .8, bong=False) for j in range(4)]
                if i == 3: mat_can(c, x, y + 30, .28, "cuoi"); sv(c, p_("M-78 -40 Q0 -20 78 -40 L70 90 Q0 110 -70 90 Z", "#FFFDF4", 9) + p_("M-72 60 Q0 80 72 60", s=SON, v=11), x + 4 * g, y + 190)
                c.restore()
        else:
            full(c, "#F6DFA0"); u = t - s_; sv(c, "".join(p_("M0 -170 L20 -230 L-20 -230 Z", SON, 8, them=f'transform="rotate({a})"') for a in range(0, 360, 30)) + c_(0, 0, 140, SON, 12) + "".join(p_(f"M{s*46-24} -10 q24 -30 48 0", s=DIEP, v=12) for s in (-1, 1)) + p_("M-40 40 Q0 80 40 40", s=DIEP, v=12), 230, 760, .82 * nay(u / .3)); chu(c, "SÁNG: 1 LẦN", 660, 760, 84, SON, nay(u / .3))
            v = t - d_; k = ra(v / .3) if v > 0 else 0; c.save(); c.translate(0, 1100 * (1 - k)); c.drawRect(skia.Rect.MakeLTRB(-900, 960, 2000, 4000), skia.Paint(Color4f=_c4("#22405A"))); sv(c, p_("M60 -140 A150 150 0 1 0 60 140 A190 190 0 0 1 60 -140 Z", HOE, 12), 240, 1220); chu(c, "TỐI: 1 LẦN", 640, 1220, 84, HOE); [c.drawCircle(x, y, 7, skia.Paint(AntiAlias=True, Color4f=_c4(DIEP))) for x, y in ((420, 1050), (820, 1080), (560, 1390), (860, 1370), (90, 1420))]; c.restore()
    in_(c)
def S9(c, t):                       # Đời hăng máu; tường sập ầm; bảng bác sĩ da liễu
    b = luc(1, 0) - .06; s_ = luc(1, "sập") - .12; d = luc(1, "Mụn") - .1; m = May(c, kf(t, (0, 1.12), (.3, 1.0), (b, 1.02)), 540, 960, 0, lac(t, s_, .6, 20) if t < d else lac(t, d, .2, 8))
    with m.lop(1):
        if t < b: giay(c, "#8FC3D6"); vien_tranh(c, CHAM); nv(c, "T", 480, 1610, 940, t, "la_lang", mat="cuoi"); [sv(c, c_(0, 0, r, "#FFFDF4", 7), 480 + (1 if i % 2 else -1) * (270 + 24 * (i % 4)), 850 + 90 * (i % 5) + 14 * math.sin(t * 6 + i), 1, bong=False) for i, r in enumerate((44, 30, 52, 36, 26, 48, 32, 40, 28, 38))]
        elif t < d:
            giay(c, "#F2C6A0"); sv(c, r_(-100, 1420, 1300, 600, LUC, 0, 10), bong=False); u = max(0, t - s_)
            if t < s_: tuong(c, 105, 748, 5, 8, 150, 84, .05, 1.0, t)
            else:
                rd = random.Random(5)
                for i in range(40): x0, y0 = 170 + 150 * (i % 5), 790 + 84 * (i // 5); vx, r0 = rd.uniform(-260, 260), rd.uniform(-300, 300); y = min(y0 - 120 * u + 1500 * u * u, 1400 - 22 * (i % 6)); du = min(u, .55); sv(c, r_(-66, -33, 132, 66, rd.choice(("#D0573A", "#C64A32", "#DB6B45")), 7, 9), x0 + vx * du, y, 1, r0 * du, bong=False)
                [c.drawCircle(140 + 150 * i, 1420 - 120 * _01(u * 2), 70 + 150 * _01(u * 1.6), skia.Paint(AntiAlias=True, Color4f=_c4(DIEP, .85 * (1 - _01(u * 1.1))))) for i in range(6)]
            nv(c, "T", 800, 1720, 600, t, "om", mat="soc", nx=-1)
        else: u = t - d; giay(c, "#DCE8CF"); vien_tranh(c, LUC); sv(c, r_(150, 640, 660, 800, DIEP, 10, 13) + p_("M100 660 L480 470 L860 660 Z", SON, 13) + r_(390, 1080, 180, 360, NAU, 8, 12) + c_(540, 1270, 13, HOE, 6), 0, 60); dan(c, bien_kham(), 480, 880, 1.25 * nay(u / .3)); chu(c, "DA LIỄU", 570, 880, 74, CHAM, nay(u / .3)); nv(c, "T", 180, 1640, 620, t, "chi_phai", mat="vui", nx=1)
    dan_nhan(c, t, .08, 480, 480, "RỬA 10 LẦN!", mau=CHAM, co=124, den=b); dan_nhan(c, t, s_, 480, 480, "SẬP NỮA!", mau=SON, co=140, den=d); dan_nhan(c, t, d, 480, 480, "MỤN NẶNG: ĐI BÁC SĨ", mau=LUC, co=78); in_(c)
def S10(c, t):                      # chai trên bệ sen, rồi hai bên: kít kít nứt nẻ, êm êm nở hoa
    n = luc(0, "Bạn") - .1; k1, e1 = luc(0, "kít") - .1, luc(0, "hay") - .05; e = SC_LEN[K.get(10, 0)]; z0 = e - .45; q = em((t - z0) / .45)
    if t > z0 + .2: M0(c, 0.0); full(c, HOE, 1 - _01((t - z0 - .2) / .2)); quang_cao(c); return
    m = May(c, kf(t, (0, 1.06), (.4, 1.0)) + .5 * q * (t > z0), 540, 960)
    with m.lop(1):
        if t < n: giay(c, "#F6DFA0"); vien_tranh(c, LUC); quang(c, 480, 900, 600, "#FFF8E6", .9); [may_co(c, x + 12 * math.sin(t + x), y, s, mm, DIEP) for x, y, s, mm in ((140, 640, .8, SON), (850, 760, .8, CHAM), (90, 1100, .6, LUC))]; hang(c, "42", 480, 1400, 420, 0, neo=(.5, 1)); sv(c, "".join(p_(f"M{q_} 20 Q{q_-60} -70 {q_} -130 Q{q_+60} -70 {q_} 20 Z", "#E8836B", 10) for q_ in (-230, -115, 0, 115, 230)) + r_(-300, 0, 600, 60, SON, 30, 11), 480, 1440)
        else:
            c.save(); c.clipRect(skia.Rect.MakeLTRB(-900, -900, 480, 4000)); full(c, "#E8836B"); mat_can(c, 236, 940, .5, "met", 1, t, .4); tuong(c, 24, 1210, 3, 3, 144, 80, .05, .6, t); c.restore(); c.save(); c.clipRect(skia.Rect.MakeLTRB(480, -900, 2200, 4000)); full(c, "#CFE3DC"); mat_can(c, 730, 940, .5, "cuoi"); tuong(c, 510, 1210, 3, 3, 144, 80, 1, 0, t); [sv(c, "".join(c_(0, -26, 17, "#F2A7B8", 6, 24).replace("<ellipse", f'<ellipse transform="rotate({a})"') for a in range(0, 360, 72)) + c_(0, 0, 13, HOE, 5), x, y, 1.1 * nay((t - e1) / .4), t * 20) for x, y in ((560, 1200), (720, 1190), (880, 1204))] if t > e1 else None; c.restore(); c.drawRect(skia.Rect.MakeLTRB(473, -900, 487, 4000), skia.Paint(Color4f=_c4(THAN)))
    keu_mua(c, t, luc(0, "giỏ") - .1, 430, 1410) if t < n else None; dan_nhan(c, t, k1, 240, 560, "KÍT KÍT?", mau=SON, co=78); dan_nhan(c, t, e1 + .1, 725, 560, "ÊM ÊM?", mau=LUC, co=78); quang_cao(c); in_(c)
# ---------- cảnh mới của bản 'c' ----------
def M0(c, t):                       # bàn tay chà má kít kít, má nứt lộ gạch, mấy cục gạch la cứu
    r = L0(0, "Rửa") - .1; k1 = L0(0, "kít") - .12; b = L0(0, "da") - .1; z = kf(t, (0, 1.5), (r, 1.42, em), (r + .2, 1.12), (b, 1.15, em), (b + .16, 1.42), (9, 1.5, em)); m = May(c, z, kf(t, (0, 470), (r, 470), (r + .2, 530), (b, 530), (b + .16, 480)), kf(t, (0, 1090), (r, 1080), (r + .2, 980), (b, 980), (b + .16, 1090)), 0, rung_(t, (0, .4, 14), (b + .05, .7, 16)))
    with m.lop(1):
        giay(c, SON if t < r else HOE); [sv(c, p_("M0 0 L2400 -130 V130 Z", "#E8836B" if t < r else "#F6DFA0", 0), 480, 1040, 1, 30 * i + 8 * t, bong=False) for i in range(12)]
        mat_can(c, 480, 1040, 1.06, "soc" if t < r or t > b else "nghi", .55 + .5 * ra((t - b) / .25), t, 1.0 if t > b or t < .4 else .3)
        if t < b + .1: g = 50 * math.sin(t * 19) * (t > r); [(c.save(), c.translate(x + g * z_, 1290), c.scale(z_, 1), tay_minh(c, 0, 0, 1.75, 12, "xoe", "G"), c.restore()) for x, z_ in ((190, 1), (790, -1))]
        if t > b: [sv(c, p_("M-22 -14 L18 -20 L24 12 L-10 20 Z", "#D0573A", 7), 150 + 110 * i, 1210 + 900 * max(0, t - b - .06 * i) ** 2, 1.3, t * 200 + i * 40) for i in range(7)]
        if t > b: [dan(c, chu_to("CỨU!", "#FFFFFF", 92, 14), x, y - 16 * abs(math.sin(t * 9 + i)), nay((t - b - .12 * i) / .2), a_) for i, (x, y, a_) in enumerate(((300, 1480, -12), (680, 1460, 10)))]
    if k1 < t < b: [dan(c, chu_to("KÍT!", SON, 160, 16), x, y, nay((t - t0) / .15) * (1 + .06 * math.sin(t * 30)), a_) for t0, x, y, a_ in ((k1, 240, 760, -10), (k1 + .25, 730, 780, 12)) if t > t0]
    dan_nhan(c, t, -.3, 480, 480, "DỪNG TAY!", mau=CHAM, co=150, den=r); dan_nhan(c, t, r, 480, 480, "NGHE KÍT KÍT HẢ?", mau=CHAM, co=100, den=b); dan_nhan(c, t, b, 480, 480, "DA ĐANG KÊU CỨU!", mau=SON, co=98); in_(c)
CM = {1: ("pha", khoi_may, .16, .35), 2: ("pha", in_go, .12, .35), 3: ("pha", lambda A, B, p: chay_nuoc(A, B, p, "#8FC3D6", 1), .1, .35), 4: ("quet", 1), 5: ("pha", lambda A, B, p: xe_doi(A, B, p), .05, .35), 6: ("chui", 480, 900)}
CHUYEN.clear(); CHUYEN.update({v: CU[k] for k, v in K.items() if k in CU and v}); CHUYEN.update(CM); [CHUYEN.pop(k) for k in list(CHUYEN) if CHUYEN[k] is None]
het([M0, S5, S1, S7, S3, S4, S6, S8, S9, S10])
