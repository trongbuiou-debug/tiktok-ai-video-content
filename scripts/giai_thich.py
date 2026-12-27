"""Hình giải thích cho dễ hiểu: thẻ đố A/B, danh sách ba ô, kính lúp soi bên trong, bảng hợp hay không hợp, số đếm, cột so sánh, ống đo, lịch lật, thanh mức theo giờ, trích dòng shop ghi, bộ phân loại theo màu.
engine.py nạp file này, không chạy riêng. Vẽ theo tọa độ trong khung(). t là giây trong cảnh, t0 là lúc món đó hiện ra (lấy bằng luc(câu, "chữ") cho khớp lời)."""
KEM, NAU = (255, 248, 230), (78, 50, 41)
def _hien(t, t0, dur=.32): return ease_out_back((t - t0) / dur) if t > t0 else 0
def _vua(chu, rong, co, f=FONT):                      # thu cỡ chữ cho vừa bề ngang
    while co > 14 and font(co, f).getbbox(chu)[2] > rong: co -= 1
    return font(co, f)
def _dau(d, x, y, r, dung):                           # dấu đúng xanh, dấu sai đỏ
    d.ellipse((x - r, y - r, x + r, y + r), fill=C["green"] if dung else C["red"], outline=C["ink"], width=4); w = max(4, int(r * .26))
    if dung: d.line((x - r * .45, y + r * .02, x - r * .1, y + r * .4, x + r * .5, y - r * .36), fill=C["white"], width=w, joint="curve")
    else:
        for s in (-1, 1): d.line((x - r * .4, y - s * r * .4, x + r * .4, y + s * r * .4), fill=C["white"], width=w)
def the_do(im, t, the, y=640, dung=None, t_dung=0.0, rong=250, cao=320):
    """Thẻ đố A/B. the: [("DẦU TRÊN DA", ham_ve hoặc None, t0), ...], ham_ve(im, cx, cy) vẽ hình trong thẻ. dung: các số thẻ đúng, hiện dấu lúc t_dung."""
    n = len(the); buoc = rong + 26
    for i, (chu, ve, t0) in enumerate(the):
        k = _hien(t, t0)
        if k < .05: continue
        cx = W / 2 - 40 + (i - (n - 1) / 2) * buoc; cy = y + (1 - min(k, 1)) * 220 + 4 * math.sin(t * 2.2 + i); d = ImageDraw.Draw(im); a, b = cx - rong / 2, cy - cao / 2
        mau = (C["yellow"], (120, 205, 190), (255, 170, 150))[i % 3]; d.rounded_rectangle((a + 6, b + 9, a + rong + 6, b + cao + 9), 22, fill=C["ink"]); d.rounded_rectangle((a, b, a + rong, b + cao), 22, fill=mau, outline=C["ink"], width=5)
        d.rounded_rectangle((a + 16, b + 16, a + rong - 16, b + cao - 74), 14, fill=KEM, outline=C["ink"], width=4)
        if ve: ve(im, cx, b + (cao - 58) / 2)
        d = ImageDraw.Draw(im); d.text((cx, b + cao - 38), chu, font=_vua(chu, rong - 24, 32), fill=C["ink"], anchor="mm")
        d.rounded_rectangle((a - 12, b - 18, a + 48, b + 42), 14, fill=C["white"], outline=C["ink"], width=5); d.text((a + 18, b + 12), "ABC"[i], font=font(42), fill=C["ink"], anchor="mm")
        if dung is not None and t >= t_dung: _dau(d, a + rong - 44, b + 46, 34 * min(1, _hien(t, t_dung)), i in dung)
def ba_o(im, t, viec, y=520, x=320, rong=500, cao=88):
    """Danh sách hiện dần, ô chưa tới thì để dấu hỏi cho người xem chờ. viec: [("HÚT DẦU THỪA", t0), ...]."""
    for i, (chu, t0) in enumerate(viec):
        d = ImageDraw.Draw(im); cy = y + i * (cao + 18); o = (x - rong / 2, cy - cao / 2, x + rong / 2, cy + cao / 2); k = _hien(t, t0)
        if k < .05: d.rounded_rectangle(o, 18, fill=(255, 250, 238), outline=(170, 150, 135), width=4); d.text((x, cy), "?", font=font(48), fill=(170, 150, 135), anchor="mm"); continue
        dx = (1 - min(k, 1)) * -160; o = (o[0] + dx, o[1], o[2] + dx, o[3]); d.rounded_rectangle((o[0] + 5, o[1] + 7, o[2] + 5, o[3] + 7), 18, fill=C["ink"]); d.rounded_rectangle(o, 18, fill=((190, 235, 220), (255, 228, 130), (255, 205, 195), (200, 222, 255))[i % 4], outline=C["ink"], width=5)
        d.ellipse((o[0] + 14, cy - 28, o[0] + 70, cy + 28), fill=C["white"], outline=C["ink"], width=4); d.text((o[0] + 42, cy + 1), str(i + 1), font=font(38), fill=C["ink"], anchor="mm")
        d.text((o[0] + 88, cy), chu, font=_vua(chu, rong - 110, 38), fill=C["ink"], anchor="lm")
def hop_khong(im, t, hang, y=520, x=320, rong=500, cao=84):
    """Bảng "hợp với ai, không hợp với ai". hang: [("Mụn đã mở miệng", True, t0), ("Mụn ẩn", False, t0), ...]."""
    for i, (chu, dung, t0) in enumerate(hang):
        k = _hien(t, t0)
        if k < .05: continue
        d = ImageDraw.Draw(im); cy = y + i * (cao + 16) + (1 - min(k, 1)) * 40; o = (x - rong / 2, cy - cao / 2, x + rong / 2, cy + cao / 2)
        d.rounded_rectangle((o[0] + 5, o[1] + 7, o[2] + 5, o[3] + 7), 18, fill=C["ink"]); d.rounded_rectangle(o, 18, fill=(222, 246, 226) if dung else (255, 222, 218), outline=C["ink"], width=5)
        _dau(d, o[0] + 46, cy, 27, dung); d.text((o[0] + 88, cy), chu, font=_vua(chu, rong - 110, 36), fill=C["ink"], anchor="lm")
def kinh_lup(im, t, ve, cx, cy, r, t0=0.0, tu=None):
    """Vòng tròn phóng to chỗ mắt thường không thấy. ve(o) vẽ lên ảnh vuông 600x600 (cảnh bên trong, vẽ tiếp theo t được). tu=(x, y): chỗ đang soi trên cảnh chính."""
    k = _hien(t, t0, .4)
    if k < .05: return
    r = int(r * k); d = ImageDraw.Draw(im)
    if tu:
        a = math.atan2(tu[1] - cy, tu[0] - cx); p = [(cx + r * .9 * math.cos(a + s), cy + r * .9 * math.sin(a + s)) for s in (-.35, .35)]; d.polygon([p[0], tuple(tu), p[1]], fill=C["white"], outline=C["ink"]); d.ellipse((tu[0] - 13, tu[1] - 13, tu[0] + 13, tu[1] + 13), fill=C["red"], outline=C["ink"], width=4)
    o = Image.new("RGBA", (600, 600), KEM + (255,)); ve(o); o = o.resize((2 * r, 2 * r), Image.LANCZOS); m = Image.new("L", o.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255); o.putalpha(m); dan(im, o, int(cx - r), int(cy - r))
    d = ImageDraw.Draw(im); d.ellipse((cx - r - 9, cy - r - 9, cx + r + 9, cy + r + 9), outline=C["ink"], width=20); d.ellipse((cx - r - 5, cy - r - 5, cx + r + 5, cy + r + 5), outline=C["white"], width=11)
def dem_so(im, t, x, y, den, tu=0, t0=0.0, dur=.8, sau="", nguon=None, co=110, mau=None):
    """Số chạy tới rồi đứng lại. Số lấy từ ngoài thì ghi nguon, hiện ngay bên dưới."""
    if t < t0: return
    v = tu + (den - tu) * ease((t - t0) / dur); le = 0 if float(den).is_integer() else 1; chu = f"{v:.{le}f}".replace(".", ",") + sau; d = ImageDraw.Draw(im)
    d.text((x, y), chu, font=font(co), fill=mau or C["yellow"], stroke_width=9, stroke_fill=C["ink"], anchor="mm")
    if nguon: small_caption(im, nguon, x, y + co * .78, t, t0)
def cot(im, t, ds, x=320, day=900, cao=300, rong=96, sau=""):
    """Cột so sánh mọc lên từng cây. ds: [("14 tuổi", 14, t0), ...]. Chiều cao đúng tỉ lệ với số."""
    lon = max(v for _, v, _ in ds)
    for i, (ten, v, t0) in enumerate(ds):
        if t < t0: continue
        cx = x + (i - (len(ds) - 1) / 2) * (rong + 44); h = cao * v / lon * ease((t - t0) / .5); d = ImageDraw.Draw(im)
        d.rounded_rectangle((cx - rong / 2, day - max(h, 14), cx + rong / 2, day), 12, fill=((120, 205, 190), C["yellow"], C["orange"], C["red"])[i % 4], outline=C["ink"], width=5)
        d.text((cx, day - h - 30), f"{v:g}".replace(".", ",") + sau, font=font(42), fill=C["white"], stroke_width=6, stroke_fill=C["ink"], anchor="mm"); d.text((cx, day + 28), ten, font=_vua(ten, rong + 36, 30), fill=C["white"], stroke_width=5, stroke_fill=C["ink"], anchor="mm")
def ong_do(im, t, x, y, h, muc, chu="", mau=(90, 180, 250), w=84):
    """Ống đo đựng nước, muc từ 0 đến 1 (đổi theo t bằng kf()). Dùng khi muốn cho thấy "còn bao nhiêu"."""
    d = ImageDraw.Draw(im); a, b = x - w / 2, y - h / 2; d.rounded_rectangle((a, b, a + w, b + h), w // 2, fill=(236, 246, 255), outline=C["ink"], width=6)
    s = int(h * min(1, max(0, muc)))
    if s > w * .5:
        d.rounded_rectangle((a + 9, b + h - s, a + w - 9, b + h - 9), w // 2 - 9, fill=mau)
        for k in range(4): p = (t * .5 + k / 4) % 1; r = 4 + k; X = x + 16 * math.sin(k * 2.1 + t); Y = b + h - 20 - (s - 40) * p; d.ellipse((X - r, Y - r, X + r, Y + r), outline=C["white"], width=3)
    for k in range(1, 6): d.line((a + w - 26, b + h * k / 6, a + w - 8, b + h * k / 6), fill=C["ink"], width=3)
    if chu: Y = max(b + 30, b + h - s); f = font(36); r = f.getbbox(chu)[2] / 2 + 16; d.rounded_rectangle((x - r, Y - 25, x + r, Y + 25), 14, fill=C["ink"]); d.text((x, Y), chu, font=f, fill=C["white"], anchor="mm")
def lich(im, t, x, y, to, s=1.0):
    """Tờ lịch lật để cho thấy thời gian trôi. to: [("ĐÊM 1", 0), ("ĐÊM 3", 1.2)] (chữ, giây hiện)."""
    q = [(c, a) for c, a in to if t >= a]
    if not q: return
    c, a = q[-1]; k = 1 + .18 * max(0, 1 - (t - a) / .2); w, h = 92 * s * k, 82 * s * k; d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - w + 5, y - h + 7, x + w + 5, y + h + 7), 16, fill=C["ink"]); d.rounded_rectangle((x - w, y - h, x + w, y + h), 16, fill=C["white"], outline=C["ink"], width=5); d.rounded_rectangle((x - w, y - h, x + w, y - h * .42), 16, fill=C["red"], outline=C["ink"], width=5)
    for q_ in (-.5, .5): d.line((x + w * q_, y - h - 12, x + w * q_, y - h + 14), fill=C["ink"], width=8)
    d.text((x, y + h * .26), c, font=_vua(c, int(2 * w - 20), int(46 * s)), fill=C["ink"], anchor="mm")
def thanh_muc(im, t, ten, muc, x=320, y=860, rong=430, t0=0.0, sau="%"):
    """Thanh mức gắn dưới nhân vật, tụt hoặc đầy theo giờ trôi. muc: 0 đến 1, đổi theo t bằng kf(). Dưới nửa thì vàng, dưới 1/5 thì đỏ."""
    k = _hien(t, t0)
    if k < .05: return
    muc = min(1, max(0, muc)); d = ImageDraw.Draw(im); y += (1 - min(k, 1)) * 60; a, b = x - rong / 2, y - 46; mau = C["red"] if muc < .2 else C["yellow"] if muc < .5 else (90, 180, 250)
    d.rounded_rectangle((a, b, a + rong, b + 92), 18, fill=(45, 45, 62), outline=C["ink"], width=5); so = f"{muc * 100:.0f}{sau}"; f = font(34); d.text((a + rong - 20, b + 28), so, font=f, fill=mau, anchor="rm")
    d.text((a + 20, b + 28), ten, font=_vua(ten, rong - 60 - f.getbbox("100" + sau)[2], 32), fill=C["white"], anchor="lm"); o = (a + 20, b + 56, a + rong - 20, b + 76); d.rounded_rectangle(o, 10, fill=(95, 95, 115))
    if muc > .03: d.rounded_rectangle((o[0], o[1], o[0] + max(20, (rong - 40) * muc), o[3]), 10, fill=mau)
def trich_shop(im, t, dong, to=(), y=840, x=320, rong=500, t0=0.0, nguon="Trích mô tả của shop"):
    """Mẩu giấy trích nguyên văn mô tả của shop, bút dạ quang tô dần chữ vừa nói. dong: các dòng chữ chép đúng trang hàng. to: [(số dòng, "chữ cần tô", giây), ...]."""
    k = _hien(t, t0)
    if k < .05: return
    f = font(27, FONT2); cao = 40 * len(dong) + 60; y += (1 - min(k, 1)) * 80; a, b = x - rong / 2, y - cao / 2; d = ImageDraw.Draw(im)
    d.rounded_rectangle((a + 5, b + 7, a + rong + 5, b + cao + 7), 14, fill=C["ink"]); d.rounded_rectangle((a, b, a + rong, b + cao), 14, fill=C["white"], outline=C["ink"], width=4)
    for i, chu in enumerate(dong):
        Y = b + 32 + 40 * i; g = _vua(chu, rong - 40, 27, FONT2)
        for j, s, t1 in to:
            if j != i or t < t1: continue
            p = chu.index(s); u = a + 20 + g.getlength(chu[:p]); d.rounded_rectangle((u - 4, Y - 17, u - 4 + max(8, (g.getlength(s) + 8) * ease((t - t1) / .35)), Y + 17), 6, fill=(255, 224, 80))
        d.text((a + 20, Y), chu, font=g, fill=C["ink"], anchor="lm")
    d.text((a + rong - 18, b + cao - 20), nguon, font=font(20, FONT2), fill=(120, 100, 90), anchor="rm")
def bo_loai(im, t, loai, y=700, x=320, rong=500, dau=None, t_dau=0.0):
    """Phân loại theo màu: 2 đến 4 viên tròn hiện dần. loai: [("NÂU", (150, 95, 50), t0), ...]. Gọi lại y chang lúc khuyên mua, dau: mỗi loại True (hợp), False (không hợp) hoặc None."""
    n = len(loai); b = rong / n; r = min(72, b * .4); d = ImageDraw.Draw(im); d.rounded_rectangle((x - rong / 2 + 5, y - r - 30 + 7, x + rong / 2 + 5, y + r + 72 + 7), 22, fill=C["ink"]); d.rounded_rectangle((x - rong / 2, y - r - 30, x + rong / 2, y + r + 72), 22, fill=KEM, outline=C["ink"], width=5)
    for i, (chu, mau, t0) in enumerate(loai):
        cx = x + (i - (n - 1) / 2) * b; k = _hien(t, t0)
        if k < .05: d.text((cx, y), "?", font=font(56), fill=(170, 150, 135), anchor="mm"); continue
        q = r * k; d.ellipse((cx - q, y - q, cx + q, y + q), fill=mau, outline=C["ink"], width=5); d.ellipse((cx - q * .55, y - q * .65, cx - q * .1, y - q * .35), fill=tuple(min(255, c + 80) for c in mau))
        d.text((cx, y + r + 34), chu, font=_vua(chu, b - 14, 32), fill=C["ink"], anchor="mm")
        if dau and dau[i] is not None and t >= t_dau + .15 * i: _dau(d, cx + r * .72, y - r * .72, 25 * min(1, _hien(t, t_dau + .15 * i)), dau[i])
