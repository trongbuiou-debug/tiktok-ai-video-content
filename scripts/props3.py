"""Đồ vật kiểu Việt Nam dùng chung: dép má, nón lá, ảnh chụp, điện thoại có mặt mũi, sạp hàng. engine.py nạp file này."""
from functools import lru_cache
def loe(im, t, t0, dur=.35):
    k = 1 - (t - t0) / dur
    if 0 < k <= 1: im.alpha_composite(Image.new("RGBA", im.size, (255, 255, 255, int(255 * k))))
def dep(im, x, y, s=1.0, rot=0.0):   # dép lào của má
    if "dep" not in _nv:
        o = _r(98, 28, 104, 244, "#285ABE", 52, 6) + _r(112, 42, 76, 216, "#78BEFA", 38, 0) + "".join(_p(f"M150 88 Q{150+a*34} 112 {150+a*46} 176", s=_IN, v=25) for a in (-1, 1)) + "".join(_p(f"M150 88 Q{150+a*34} 112 {150+a*46} 176", s="#FFD640", v=15) for a in (-1, 1)); _nv["dep"] = _svg(o, 300, 300)
    n = int(300 * s); dan(im, _nv["dep"].resize((n, n), Image.BILINEAR).rotate(-rot, resample=Image.BICUBIC), int(x - n / 2), int(y - n / 2))
def non_la(im, x, y, s=1.0, rot=0.0):
    if "non" not in _nv: _nv["non"] = _svg(_p("M150 60 L282 190 Q150 222 18 190 Z", "#F6E2A8", 6) + "".join(_p(f"M{150-a*.45} {60+a} Q150 {68+a*1.1} {150+a*.45} {60+a}" if 0 else f"M{150-a} {60+a*.98} Q150 {72+a*1.2} {150+a} {60+a*.98}", s="#D7B86C", v=3) for a in (34, 62, 90, 114)), 300, 300)
    n = int(300 * s); dan(im, _nv["non"].resize((n, n), Image.BILINEAR).rotate(-rot, resample=Image.BICUBIC), int(x - n / 2), int(y - n / 2))
def tam_anh(im, L, x, y, w, rot=0.0, k=1.0, chu=None):
    """Tấm ảnh vừa chụp (L là ảnh vuông), viền trắng kiểu ảnh lấy liền."""
    if k <= .03: return
    w = int(w); a = Image.new("RGBA", (w + 40, w + 90), (0, 0, 0, 0)); d = ImageDraw.Draw(a); d.rounded_rectangle((2, 2, w + 37, w + 87), 12, fill=(255, 255, 255), outline=C["ink"], width=5); a.paste(L.convert("RGB").resize((w, w), Image.LANCZOS), (20, 20)); d.rectangle((20, 20, w + 20, w + 20), outline=C["ink"], width=4)
    if chu: d.text((w / 2 + 20, w + 53), chu, font=font(int(min(w * .1, w * 1.55 / len(chu)))), fill=C["ink"], anchor="mm")
    dan_sp(im, a, x, y, rot, k)
def _mat_may(o, x, y, r, mat, nh, lx, ly):   # một mắt camera có biểu cảm
    o.append(_c(x, y, r, "#8F959D", 5) + _c(x, y, r * .8, "#17181F", 0) + _c(x, y, r * .8, "url(#k)", 0))
    if nh or mat == "cuoi": o.append(_p(f"M{x-r*.42} {y+r*.14} Q{x} {y-r*.5} {x+r*.42} {y+r*.14}", s="#fff", v=r * .17))
    elif mat == "xiu": o.append(_p(f"M{x-r*.42} {y} H{x+r*.42}", s="#fff", v=r * .17))
    elif mat == "nham": o.append(_p(f"M{x-r*.35} {y-r*.32} L{x+r*.2} {y} L{x-r*.35} {y+r*.32}", s="#fff", v=r * .17))
    else: q = r * (.56 if mat == "so" else .48); o.append(_c(x, y, q, "#fff", 0) + _c(x + lx * q * .4, y + ly * q * .4, q * (.34 if mat == "so" else .52), "#17181F", 0))
@lru_cache(maxsize=160)
def _may(h, mat, nh, lx, ly, che, bang, mieng, mau):
    w = 210; o = [_r(8, 8, w - 16, 414, "url(#m)", 40, 6), _p("M26 60 V360", s="#fff", v=6, them='opacity=".55"'), _r(20, 20, 128, 134, "#F4F6F7", 34, 4)]
    for x, y in ((54, 54), (54, 118), (113, 86)): _mat_may(o, x, y, 27, mat, nh, lx, ly)
    o.append(_c(117, 40, 9, "#FFE9A8", 3) + _c(117, 134, 7, "#3A3640", 0))
    if che: o.append(_p("M10 196 Q-6 120 54 92 Q82 84 80 108 Q40 130 40 196 Z M202 200 Q214 120 140 96 Q108 90 112 114 Q160 134 170 200 Z", "url(#m)", 5))   # hai tay che ngực
    if bang: o.append("".join(f'<g transform="rotate({a} 84 88)">' + _r(-6, y, 190, 40, "#E8DDB4", 3, 3, 'opacity=".78"') + "</g>" for a, y in ((-14, 34), (10, 70), (-4, 104))))
    if mieng: o.append({"cuoi": _p("M78 206 Q105 250 132 206 Z", "#B84A5A", 5), "so": _c(105, 224, 14, "#B84A5A", 5, 19), "meo": _p("M82 226 q8 -14 16 0 t16 0 t14 0", v=6), "xiu": _p("M88 222 H122", v=6)}[mieng]); o.append(_c(62, 206, 15, "#FF9DAE", 0, 9) + _c(148, 206, 15, "#FF9DAE", 0, 9))
    L = _svg("".join(o), w, 430, _lg("m", *mau) + '<radialGradient id="k" cx=".35" cy=".3"><stop offset="0" stop-color="#5E6BA8" stop-opacity=".9"/><stop offset=".7" stop-color="#23263A" stop-opacity=".2"/></radialGradient>'); return L.resize((int(w * h / 430), int(h)), Image.LANCZOS)
MAT_CAM = ((54, 54), (54, 118), (113, 86))     # tâm ba mắt camera trên khung 210x430
def may(im, x, y, h, t=0.0, mat="mo", rot=0.0, look=(0, 0), che=False, bang=False, mieng=None, ao=(), mau=("#FFF6EC", "#EAD9C6"), k=1.0):
    """Điện thoại nhìn từ lưng, ba mắt camera là ba con mắt. mat: mo, so, cuoi, xiu, nham. che: hai tay che. bang: dán băng keo.
    ao: danh sách tới 3 ảnh thật (từ anh_sp) úp lên từng mắt camera. Trả về hàm đổi (điểm trên khung 210x430) ra tọa độ màn hình."""
    L = _may(int(h), mat, mat == "mo" and t % 3.1 < .12, int(round(look[0])), int(round(look[1])), che, bang, mieng, mau).copy(); s = h / 430
    n = int(max(L.size) * 1.5); V = Image.new("RGBA", (n, n), (0, 0, 0, 0)); ox, oy = (n - L.width) // 2, (n - L.height) // 2; V.paste(L, (ox, oy))
    for A, (a, b) in zip(ao, MAT_CAM):
        if A is not None: c = int(66 * s); V.alpha_composite(A.resize((c, c), Image.LANCZOS), (int(ox + a * s - c / 2), int(oy + b * s - c / 2)))
    dan_sp(im, V, x, y, rot, k); g = math.radians(rot)
    def diem(a, b): u, v = (a - 105) * s * k, (b - 215) * s * k; return x + u * math.cos(g) - v * math.sin(g), y + u * math.sin(g) + v * math.cos(g)
    return diem
def may_truoc(im, x, y, h, nut=0.0, rot=0.0, ve=None):
    """Mặt trước điện thoại; nut 0..1 là độ nứt màn hình; ve: ảnh hiện trên màn hình."""
    s = h / 430; L = Image.new("RGBA", (int(210 * s), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); w = L.width; d.rounded_rectangle((3, 3, w - 4, h - 4), int(38 * s), fill=(234, 217, 198), outline=C["ink"], width=5); d.rounded_rectangle((11 * s, 11 * s, w - 11 * s, h - 11 * s), int(30 * s), fill=(110, 190, 225))
    if ve is not None: q = ve.convert("RGB").resize((int(w - 26 * s), int(w - 26 * s))); L.paste(q, (int(13 * s), int(110 * s)))
    d.rounded_rectangle((w / 2 - 30 * s, 22 * s, w / 2 + 30 * s, 38 * s), int(8 * s), fill=(25, 25, 32))
    if nut > 0:
        rd = random.Random(8); cx, cy = w * .6, h * .4
        for a in range(13):
            g = a / 13 * 6.283; X, Y = cx, cy; R = 0
            while R < h * .75 * nut: R += h * .09; g2 = g + rd.uniform(-.22, .22); X2, Y2 = cx + R * math.cos(g2), cy + R * math.sin(g2); d.line((X, Y, X2, Y2), fill=(255, 255, 255), width=max(2, int(4 * s))); X, Y = X2, Y2
        for r in (.07, .14): d.polygon([(cx + h * r * rd.uniform(.8, 1.2) * math.cos(q * .7), cy + h * r * rd.uniform(.8, 1.2) * math.sin(q * .7)) for q in range(9)], outline=(255, 255, 255), width=max(2, int(3 * s)))
        d.rounded_rectangle((3, 3, w - 4, h - 4), int(38 * s), outline=C["ink"], width=5)
    dan_sp(im, L, x, y, rot)
def sap(im, x, y, w, t, hang, ten="SẠP BÔNG"):
    """Sạp hàng: xà treo hàng thật đung đưa, mái bạt, quầy gỗ. Gọi khung=0 trước khi vẽ người bán, khung=1 (sap_quay) sau. hang: ảnh thật để treo."""
    d = ImageDraw.Draw(im); K = C["ink"]
    for a in (x - w / 2 + 8, x + w / 2 - 8): d.line((a, y - 520, a, y), fill=K, width=18); d.line((a, y - 520, a, y), fill=(160, 106, 66), width=10)
    n = max(2, int(w // (hang.width + 14)))
    d.line((x - w / 2, y - 442, x + w / 2, y - 442), fill=K, width=8)
    for q in range(n): X = x - w / 2 + (q + .5) * w / n; g = 5 * math.sin(t * 2.2 + q); d.line((X, y - 442, X, y - 420), fill=K, width=4); dan_sp(im, hang, X - g * .6, y - 424 + hang.height / 2, g)
    d = ImageDraw.Draw(im); m = 7; r = w + 50
    for q in range(m): X = x - r / 2 + q * r / m; mau = (226, 72, 61) if q % 2 == 0 else (255, 243, 224); d.rectangle((X, y - 560, X + r / m, y - 486), fill=mau, outline=K, width=4); d.pieslice((X, y - 510, X + r / m, y - 462), 0, 180, fill=mau, outline=K, width=4); d.rectangle((X + 4, y - 500, X + r / m - 4, y - 485), fill=mau)
    f = font(38); tw = f.getbbox(ten)[2]; d.rounded_rectangle((x - tw / 2 - 20, y - 604, x + tw / 2 + 20, y - 548), 12, fill=(47, 127, 109), outline=K, width=5); d.text((x, y - 575), ten, font=f, fill=(255, 233, 168), anchor="mm")
def sap_quay(im, x, y, w, hang=None):
    d = ImageDraw.Draw(im); K = C["ink"]; d.rectangle((x - w / 2, y - 100, x + w / 2, y), fill=(196, 134, 82), outline=K, width=5)
    for q in range(1, 5): X = x - w / 2 + q * w / 5; d.line((X, y - 96, X, y - 4), fill=(150, 98, 58), width=4)
    d.rounded_rectangle((x - w / 2 - 14, y - 122, x + w / 2 + 14, y - 94), 8, fill=(226, 172, 112), outline=K, width=5)
    if hang is not None:
        for q in (-1, 0, 1): dan_sp(im, hang, x + q * w * .28, y - 118 - hang.height * .3, q * 9)
