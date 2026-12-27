"""Bộ ánh sáng và chuyển cảnh nối bằng vật. canh.py exec file này sau xuong_phim.py và do_vat.py.

    dom(c, t, x, y, xa, xoay, k)      đốm sáng chiếu lên tường từ một bóng xoay; xa càng lớn đốm càng to, đúng như ngoài đời
    quang(c, x, y, r, mau, a)         quầng sáng cộng dồn    chum(c, x, y, goc, rong, dai, mau, a)   chùm sáng
    toi(c, a, mau)                    phủ tối cả khung trước khi rọi đèn
    neon(c, chu, x, y, co, mau, k)    chữ đèn neon           tuyp(c, x, y, k, mat, sang, ...)        ông đèn trần có mặt
    dan_giay(c, lop, ...)             dán một lớp hình mềm oặt như tờ giấy
Chuyển cảnh thêm trong CHUYEN: ("doc", hướng) lia dọc, ("tron", x, y) mở vòng tròn từ một điểm, ("den",) sập nguồn."""
MAU_DEN = ("#FF3B5C", "#3D7BFF", "#2BE38B", "#FF4FD8", "#FFC531", "#35E0FF", "#A259FF")
_pl = skia.BlendMode.kPlus
def _c4(h, a=1.0): r, g, b = _hex(h)[:3]; return skia.Color4f(r / 255, g / 255, b / 255, max(0, min(1, a)))
def quang(c, x, y, r, mau="#FFFFFF", a=1.0, tam=0.0, ry=None):
    if a <= .01 or r <= 1: return
    c.save(); c.translate(x, y); c.scale(1, (ry or r) / r)
    c.drawCircle(0, 0, r, skia.Paint(AntiAlias=True, BlendMode=_pl, Shader=skia.GradientShader.MakeRadial(skia.Point(0, 0), r, [_c4(mau, a).toColor(), _c4(mau, a * .32).toColor(), _c4(mau, 0).toColor()], [tam, tam + (1 - tam) * .42, 1]))); c.restore()
def toi(c, a, mau="#0B0A24"): c.drawRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, 3500), skia.Paint(Color4f=_c4(mau, a)))
def chum(c, x, y, goc, rong, dai, mau="#FFFFFF", a=.5, goc0=8):
    """goc: hướng, 90 là đi xuống. rong: nửa bề rộng ở cuối chùm."""
    c.save(); c.translate(x, y); c.rotate(goc); p = skia.Path(); p.moveTo(0, -goc0); p.lineTo(dai, -rong); p.lineTo(dai, rong); p.lineTo(0, goc0); p.close()
    c.drawPath(p, skia.Paint(AntiAlias=True, BlendMode=_pl, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9), Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(dai, 0)], [_c4(mau, a).toColor(), _c4(mau, a * .35).toColor(), _c4(mau, 0).toColor()]))); c.restore()
@lru_cache(None)
def _dom_mem(mau):
    y, x = np.mgrid[-32:32, -32:32]; r = np.hypot(x + .5, y + .5) / 32; a = np.clip((1 - r) / .42, 0, 1) ** 1.2; loi = np.clip(1 - r / .75, 0, 1) ** 1.5 * .72; m = np.array(_hex(mau)[:3], float)
    q = np.zeros((64, 64, 4), np.uint8); q[..., :3] = m * (1 - loi[..., None]) + 255 * loi[..., None]; q[..., 3] = a * 255; return _sk(Image.fromarray(q))
_HUONG = [(k, 9 + 8.6 * k, (i + .5 * (k % 2)) * 360 / n) for k, n in enumerate((5, 9, 13, 17, 20, 23, 25, 26)) for i in range(n)]      # các mặt cắt trên chụp: vòng, góc lệch, góc quanh trục
def dom(c, t, x, y, xa=420, xoay=0.0, k=1.0, to=1.0, nen_=1.0, hien=1.0, dep=1.0, mau=MAU_DEN):
    """hien 0..1: đốm mọc dần từ trong ra. dep: ép dọc khi tường nghiêng. nen_: độ đậm quầng màu loang."""
    if nen_: [quang(c, x + 340 * math.cos(xoay * .02 + i * 2.1), y + 300 * math.sin(xoay * .02 + i * 2.1), 760, m, .20 * k * nen_) for i, m in enumerate(mau[:3])]
    for v, th, az in _HUONG:
        if v / 8 > hien: continue
        g = math.radians(az + xoay * (1 if v % 2 else .82)); th_ = math.radians(th); R = xa * math.tan(th_); X, Y = x + R * math.cos(g), y + R * math.sin(g) * dep
        if not (-140 < X < 1220 and -140 < Y < 2060): continue
        s = xa * .062 * to; dai_, ngang = s / math.cos(th_) ** 1.75, s / math.cos(th_) ** .7; m = mau[(v * 3 + int(az * 7)) % len(mau)]; a = k * min(1, .45 + .55 * abs(math.sin(az * 1.7 + v))) * (1 - .35 * v / 8) * min(1, (hien * 8 - v) * 1.0 + .01)
        c.save(); c.translate(X, Y); c.scale(1, dep); c.rotate(math.degrees(g)); c.drawImageRect(_dom_mem(m), skia.Rect.MakeLTRB(-dai_, -ngang, dai_, ngang), LAY_, skia.Paint(BlendMode=_pl, Alphaf=min(1, a))); c.restore()
def dom_nguoi(c, t, ve, k=.55):
    """Vẽ nhân vật rồi rắc đốm màu chạy lên chính người đó (chỉ trong hình người)."""
    c.saveLayer(None, None); ve(c); q = skia.Paint(BlendMode=skia.BlendMode.kSrcATop); c.saveLayer(None, q)
    for i in range(34): X = (i * 173 + t * 210) % 1300 - 110; Y = (i * 311) % 1900 + 30 * math.sin(i + t); c.save(); c.translate(X, Y); c.rotate(24); c.drawImageRect(_dom_mem(MAU_DEN[i % 7]), skia.Rect.MakeLTRB(-52, -30, 52, 30), LAY_, skia.Paint(Alphaf=k)); c.restore()
    c.restore(); c.restore()
# ---------- chữ ----------
@lru_cache(None)
def _neon(s, co, mau):
    k = 2; f = pfont(co * k); w = int(f.getlength(s) + 120 * k); a = Image.new("L", (w, int(co * 1.5 * k + 80 * k)), 0); ImageDraw.Draw(a).text((w / 2, a.height / 2), s, font=f, fill=255, anchor="mm")
    b = a.resize((w // 4, a.height // 4)).filter(ImageFilter.GaussianBlur(9)).resize(a.size); o = Image.new("RGBA", a.size, _hex(mau)); o.putalpha(b.point(lambda v: min(255, int(v * 1.25)))); d = a.filter(ImageFilter.MaxFilter(9)); q = Image.new("RGBA", a.size, _hex(mau)); q.putalpha(d); o.alpha_composite(q); q = Image.new("RGBA", a.size, _hex("#FFFDF2")); q.putalpha(a); o.alpha_composite(q); return Lop(_sk(o), o.width / k, o.height / k)
def neon(c, s, x, y, co=96, mau="#FF4FD8", k=1.0, rot=0.0): dan(c, _neon(s, co, mau), x, y, k, rot)
@lru_cache(None)
def bien_ten(s, co=44, mau="#FFFFFF", chu=MUC):                     # bảng tên để bàn
    f = pfont(co * 2); w = int(f.getlength(s) / 2 + 60); L = lop_svg(p_(f"M14 20 H{w-14} L{w-4} {co*1.9} H4 Z", mau), w, int(co * 2.05)); a = Image.new("RGBA", (w * 2, int(co * 4.1)), (0, 0, 0, 0)); return L, _chu_tron(s, co, chu)
@lru_cache(None)
def _chu_tron(s, co, mau): k = 2; f = pfont(co * k); a = Image.new("RGBA", (int(f.getlength(s) + 8 * k), int(co * 1.45 * k)), (0, 0, 0, 0)); ImageDraw.Draw(a).text((a.width / 2, a.height / 2), s, font=f, fill=_hex(mau), anchor="mm"); return Lop(_sk(a), a.width / k, a.height / k)
def chu(c, s, x, y, co=50, mau=MUC, k=1.0, rot=0.0, mo=1.0): dan(c, _chu_tron(s, co, mau), x, y, k, rot, mo=mo)
def de_ten(c, s, x, y, co=44, k=1.0, mau="#FFFFFF"): L, q = bien_ten(s, co, mau); dan(c, L, x, y, k); dan(c, q, x, y + co * .06 * k, k)
# ---------- giấy mềm ----------
@lru_cache(None)
def lop_nguoi(who, cao, mat, dang, vien=13):
    """Nhân vật thành miếng dán giấy: viền trắng, bóng mỏng."""
    k = 2; w, h = int(cao * .95), int(cao * 1.12); s = skia.Surface(w * k, h * k); q = s.getCanvas(); q.scale(k, k); nv(q, who, w / 2, h - 40, cao, 0.0, dang, mat=mat, bong=False, noi=0, vien_bong=False)
    a = Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)); al = a.getchannel("A"); n = al.resize((w, h)).filter(ImageFilter.MaxFilter(vien * 2 + 1)).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: 255 if v > 110 else int(v * 2.3)).resize(a.size, Image.BILINEAR); o = Image.new("RGBA", a.size, _hex("#FFFFFF")); o.putalpha(n); sang = Image.blend(a.convert("RGB"), Image.new("RGB", a.size, (238, 240, 236)), .28).convert("RGBA"); sang.putalpha(al); o.alpha_composite(sang); return lam_lop(o, .8, 0)
def dan_giay(c, L, x, y, t, bien=14.0, k=1.0, sy=1.0, rot=0.0, n=30, pha=0.0):
    """Neo ở giữa mép dưới. Càng lên cao càng oằn."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k * sy); H = L.h / n; im = L.im; sh = im.height() / n
    for i in range(n): u = 1 - i / n; dx = bien * u * math.sin(t * 5 + u * 3.4 + pha); c.drawImageRect(im, skia.Rect.MakeLTRB(0, i * sh, im.width(), min(im.height(), (i + 1) * sh + 1)), skia.Rect.MakeXYWH(-L.w / 2 + dx, -L.h + i * H, L.w, H + .8), LAY_)
    c.restore()
# ---------- ông đèn trần ----------
def _mat_tuyp(mat, lx=0, ly=0, chop=0.0, noi=0.0):
    m = MUC; o = ""
    for s in (-1, 1):
        x = s * 92
        if mat == "ngu": o += p_(f"M{x-34} 0 q34 24 68 0", s=m, v=9)
        elif mat == "kinh": o += p_(f"M{x-66} -30 H{x+66} Q{x+62} 40 {x} 40 Q{x-62} 40 {x-66} -30 Z", "#1C1A33", 6) + p_(f"M{x-40} -14 l22 0", s="#FFFFFF", v=8)
        else:
            r = 42 if mat == "hoang" else 36; o += c_(x, 0, r, "#FFFFFF", 7, r * (1 - .92 * chop)) + (c_(x + lx * 12, ly * 12, 13 if mat == "hoang" else 17, m, 0) if chop < .5 else "")
            if mat == "nghiem": o += p_(f"M{x-50} -40 H{x+50} V-10 H{x-50} Z", "#EEF3F0", 0) + p_(f"M{x-44} -9 H{x+44}", s=m, v=8)
        d = {"nghiem": 14, "hoang": -22, "khoai": -12, "ngu": 0, "kinh": -10}[mat]; o += p_(f"M{x-s*46} {-56+d} L{x+s*46} {-56-d*.5}", s=m, v=13)
    if mat == "kinh": o += p_("M-26 -22 H26", s=m, v=9)
    y = 62
    if noi > .12: o += p_(f"M-34 {y-8} Q0 {y-14} 34 {y-8} Q26 {y+14+44*noi} 0 {y+16+44*noi} Q-26 {y+14+44*noi} -34 {y-8} Z", "#8E2B3A", 7)
    else: o += {"nghiem": p_(f"M-32 {y+8} Q0 {y-10} 32 {y+8}", s=m, v=9), "hoang": c_(0, y + 6, 14, "#8E2B3A", 7, 18), "khoai": p_(f"M-40 {y-6} Q6 {y+26} 46 {y-14}", s=m, v=9), "ngu": c_(4, y + 2, 9, "#8E2B3A", 6), "kinh": p_(f"M-40 {y-4} Q6 {y+28} 46 {y-12}", s=m, v=9)}[mat]
    return o
@lru_cache(None)
def _vo_tuyp(): return lop_svg(r_(20, 40, 920, 74, "#E9EEF0", 20) + r_(20, 40, 920, 24, "#FFFFFF", 14, 0) + r_(20, 40, 920, 74, "none", 20) + "".join(r_(x, 84, 62, 118, "#C5CED3", 16) + c_(x + 31, 143, 13, "#8995A0", 5) for x in (34, 864)), 960, 230)
def tuyp(c, x, y, k=1.0, mat="nghiem", sang=1.0, t=0.0, rot=0.0, lx=0, ly=0, noi=0.0, chop=None, day_=900, cavat=True):
    """x, y: giữa ống đèn."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    if day_: [sv(c, p_(f"M{q} -60 V{-60-day_}", s="#5B6470", v=9), bong=False) for q in (-300, 300)]
    if sang > .02: quang(c, 0, 70, 1000, "#EAF6FF", .55 * sang); quang(c, 0, 34, 560, "#FFFFFF", .5 * sang, ry=260)
    dan(c, _vo_tuyp(), 0, 0, 1, neo=(.5, .52)); m = Image.blend(Image.new("RGB", (1, 1), _hex("#9AA4B8")[:3]), Image.new("RGB", (1, 1), (252, 255, 255)), _01(sang)).getpixel((0, 0)); mh = "#%02X%02X%02X" % m
    sv(c, r_(-392, -18, 784, 104, mh, 50) + (r_(-360, -6, 720, 20, "#FFFFFF", 10, 0) if sang > .4 else ""), bong=False); ch = _chop(t, .4) if chop is None else chop
    sv(c, _mat_tuyp(mat, lx, ly, ch, noi), 0, 18, .92, bong=False)
    if cavat: sv(c, p_("M-26 0 H26 L16 32 H-16 Z", DO) + p_("M-14 32 H14 L30 132 L0 168 L-30 132 Z", DO) + p_("M-22 74 L24 96 M-26 112 L20 134", s="#FFC93C", v=8), 0, 112, .9)
    c.restore()
# ---------- món hàng thật ----------
def den_that(c, t, x, y, rong, rot=0.0, sang=1.0, sx=1.0, sy=1.0, neo=(.5, .5)):
    """Ảnh thật của shop, chỉ thêm quầng sáng và lấp lánh trên mặt chụp khi đèn bật. sang=0 là đèn tắt."""
    h = rong * 1230 / 1009; c.save(); c.translate(x, y); c.rotate(rot); c.scale(sx, sy); c.translate(-(neo[0] - .5) * rong, -(neo[1] - .5) * h)
    if sang > .02: quang(c, 0, -h * .2, rong * 1.15, "#C04BFF", .42 * sang); quang(c, 0, -h * .22, rong * .75, "#FF7AC8", .30 * sang)
    dan(c, anh_that("den"), 0, 0, rong / 1000, 0)
    if sang < .98: c.save(); c.drawImageRect(_bong_den_toi(), skia.Rect.MakeXYWH(-rong / 2, -h / 2, rong, h), LAY_, skia.Paint(Alphaf=.8 * (1 - sang))); c.restore()
    else: pass
    if sang > .3:
        for i in range(6): u = (t * .8 + i / 6) % 1; a = math.pi * (1 - u); X, Y = rong * .40 * math.cos(a), -h * .10 - h * (.10 + .20 * ((i * 5) % 3) / 2) * math.sin(a); quang(c, X, Y, rong * .15, MAU_DEN[i], .75 * sang * math.sin(math.pi * u)); dan(c, sao4(), X, Y, rong / 620 * math.sin(math.pi * u) * sang, t * 60)
    c.restore()
@lru_cache(None)
def _bong_den_toi(): a = Image.open(f"{VD}/anh/den.png").convert("RGBA"); o = Image.new("RGBA", a.size, (20, 18, 48, 255)); o.putalpha(a.getchannel("A").resize((a.width // 4, a.height // 4)).filter(ImageFilter.MinFilter(3)).resize(a.size)); return _sk(o)
# ---------- hạt LED ----------
def hat_led(c, x, y, k, mau, t, i=0, mat="cuoi", tay=1.0, sang=1.0):
    n = abs(math.sin(t * 6.3 + i * 1.3)); y -= 26 * n * tay * k; q = 1 + .05 * math.sin(t * 12.6 + i); g = 34 * math.sin(t * 6.3 + i * 1.9) * tay
    quang(c, x, y - 70 * k, 330 * k, mau, .55 * sang)
    mat_ = "".join(p_(f"M{s*36-17} -92 q17 -26 34 0", s=MUC, v=8) if mat == "cuoi" else c_(s * 36, -96, 18, "#FFFFFF", 5) + c_(s * 36 + 5, -96, 8, MUC, 0) for s in (-1, 1)) + p_("M-22 -62 Q0 -28 22 -62 Z", "#8E2B3A", 6)
    b = p_("M-30 34 L-34 78 M30 34 L34 78", s=MUC, v=13) + p_(f"M-86 -40 Q-140 {-50-g} -136 {-118-g} M86 -40 Q140 {-50+g} 136 {-118+g}", s=MUC, v=13) + c_(-136, -124 - g, 15, "#FFFFFF", 6) + c_(136, -124 + g, 15, "#FFFFFF", 6)
    b += r_(-92, -22, 184, 60, "#F4EFE0", 14) + p_("M-70 -20 V-92 C-70 -190 70 -190 70 -92 V-20 Z", mau) + p_("M-48 -84 C-48 -140 -20 -156 0 -158", s="#FFFFFF", v=11) + mat_
    c.save(); c.translate(x, y); c.scale(k / q, k * q); sv(c, b, bong=False); c.restore()
# ---------- chuyển cảnh thêm ----------
_kh0 = khung_hinh
def khung_hinh(gt, chu=True):
    global GT
    i = max([k for k in range(len(CANH)) if SC_START[k] - (CHUYEN.get(k, ("",))[0] in ("quet", "chui", "bay", "doc", "tron")) * .16 <= gt] or [0]); cc = CHUYEN.get(i); t = gt - SC_START[i]; D = .16
    if not (cc and i and t < .24 and cc[0] in ("doc", "tron")): return _kh0(gt, chu)
    GT = gt; p = _01((t + D) / (D + .24)); A = _thu(_ve_canh(i - 1, SC_LEN[i - 1] + min(t, .16))[0]); B = _thu(_ve_canh(i, max(0, t))[0])
    if cc[0] == "doc":
        e = em(em(p)); h = cc[1]; o = Image.new("RGB", (RONG, CAO)); dy = int(CAO * e); o.paste(A, (0, -h * dy)); o.paste(B, (0, h * (CAO - dy))); q = int(110 * (1 - abs(2 * p - 1)) ** 2); im = o.filter(ImageFilter.BoxBlur((0, q))).filter(ImageFilter.BoxBlur((0, q // 2))) if q > 1 else o
    else:
        X, Y = cc[1:3]; R = 1750 * vo(p) ** .8; m = Image.new("L", (RONG // 2, CAO // 2), 0); ImageDraw.Draw(m).ellipse(((X - R) / 2, (Y - R) / 2, (X + R) / 2, (Y + R) / 2), fill=255); v = Image.new("L", m.size, 0); ImageDraw.Draw(v).ellipse(((X - R - 16) / 2, (Y - R - 16) / 2, (X + R + 16) / 2, (Y + R + 16) / 2), fill=255); o = A.copy(); o.paste(Image.new("RGB", A.size, _hex(cc[3] if len(cc) > 3 else "#FFFFFF")[:3]), (0, 0), v.resize(A.size, Image.BILINEAR)); o.paste(B, (0, 0), m.resize(A.size, Image.BILINEAR)); im = o
    if chu: s = skia.Surface(RONG, CAO); c = s.getCanvas(); phu_de(c, gt); L = Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)); im = im.convert("RGBA"); im.alpha_composite(L); im = im.convert("RGB")
    return im
