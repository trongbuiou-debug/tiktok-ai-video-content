"""Diễn xuất và dàn cảnh: máy quay, chuyển cảnh, biểu cảm phụ, nhân vật mini. engine.py nạp file này, không chạy riêng."""
from bear_d import dan

# ---------- nhịp ----------
def kf(t, *moc):
    """Nội suy theo mốc: kf(t, (0, 1.0), (0.5, 1.4)) có làm mượt giữa hai mốc."""
    if t <= moc[0][0]: return moc[0][1]
    for (a, x), (b, y) in zip(moc, moc[1:]):
        if t < b:
            u = (t - a) / (b - a); u = u * u * (3 - 2 * u); return x + (y - x) * u
    return moc[-1][1]
def nhay(t, t0, dur=0.5, cao=1.0):
    """Nhảy có lấy đà và tiếp đất. Trả về (hop, sq) để đưa vào B()/M()."""
    x = (t - t0) / dur
    if x < -0.25 or x > 1.35: return 0.0, 0.0
    if x < 0: return 0.0, -0.16 * math.sin((x + 0.25) / 0.25 * math.pi / 2)
    if x <= 1: return cao * math.sin(math.pi * x), 0.12 * math.cos(math.pi * x) ** 2
    return 0.0, -0.18 * math.cos((x - 1) / 0.35 * math.pi / 2)
def di(t, x0, x1, t0, t1, buoc=7):
    """Đi lạch bạch từ x0 tới x1. Trả về (x, rot, step)."""
    x = kf(t, (t0, x0), (t1, x1))
    if not t0 < t < t1: return x, 0.0, 0
    s = math.sin(t * buoc * 2); return x, 7 * s, (1 if s > 0.2 else -1 if s < -0.2 else 0)
def rung(t, t0, dur=0.35, bien=14):
    """Rung máy quay, tắt dần. Trả về (dx, dy)."""
    x = (t - t0) / dur
    if not 0 <= x < 1: return 0, 0
    k = bien * (1 - x); return k * math.sin(t * 71), k * math.cos(t * 89)

# ---------- máy quay ----------
def may_quay(im, zoom=1.0, cx=W / 2, cy=H / 2, dich=(0, 0)):
    """Phóng tới điểm (cx, cy) trên hình. Gọi TRƯỚC khi vẽ nhãn chữ để chữ không bị phóng theo."""
    if zoom <= 1.001 and dich == (0, 0): return im
    if im.size == (KW, KH):
        zoom = max(zoom, 1.0 + 2.2 * max(abs(dich[0]) / KW, abs(dich[1]) / KH)); w, h = KW / zoom, KH / zoom; cx, cy = cx + OX, cy + OY
        x = min(max(cx - w * (360 + OX) / KW + dich[0], 0), KW - w); y = min(max(cy - h * (640 + OY) / KH + dich[1], 0), KH - h)
        return im.resize((KW, KH), Image.BILINEAR, box=(x, y, x + w, y + h))
    zoom = max(zoom, 1.0 + 2.2 * max(abs(dich[0]) / W, abs(dich[1]) / H))
    w, h = W / zoom, H / zoom
    x = min(max(cx - w / 2 + dich[0], 0), W - w); y = min(max(cy - h / 2 + dich[1], 0), H - h)
    return im.resize((W, H), Image.BILINEAR, box=(x, y, x + w, y + h))

# ---------- chuyển cảnh: mỗi hàm nhận (hình cũ, hình mới, k từ 0 đến 1) ----------
def _muot(k): return k * k * (3 - 2 * k)
def cc_cat(a, b, k):                      # cắt thẳng đúng chữ đầu câu, hình mới hơi phóng rồi về
    return may_quay(b, 1 + 0.10 * (1 - ease(k)), W / 2, H * 0.55)
def cc_truot(a, b, k):
    c = a.copy(); off = int(W * (1 - ease(k)))
    if off < W: c.paste(b.crop((0, 0, W - off, H)), (off, 0))
    return c
def cc_lia(a, b, k):                      # lia máy nhanh, nhòe ngang
    off = int(W * _muot(k)); c = Image.new("RGBA", (W, H)); c.paste(a, (-off, 0)); c.paste(b, (W - off, 0))
    n = int(1 + 60 * math.sin(math.pi * k))
    return c if n < 3 else c.resize((max(2, W // n), H), Image.BOX).resize((W, H), Image.BILINEAR)
def cc_lao(a, b, k, x=W / 2, y=H / 2):    # lao vô một điểm rồi hiện cảnh bên trong
    if k < 0.5: return may_quay(a, 1 + 5 * (k * 2) ** 2, x, y)
    return may_quay(b, 1 + 0.6 * (1 - ease(k * 2 - 1)))
def cc_tron(a, b, k, x=W / 2, y=H / 2):   # vòng tròn mở ra
    r = int(1500 * _muot(k)); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse((x - r, y - r, x + r, y + r), fill=255)
    c = Image.composite(b, a, m); ImageDraw.Draw(c).ellipse((x - r, y - r, x + r, y + r), outline=C["ink"] + (255,), width=14); return c
def cc_hut(a, b, k, x=W / 2, y=H / 2):    # cảnh cũ bị hút xoáy vô một điểm
    s = max(0.02, 1 - _muot(k)); q = a.resize((int(W * s), int(H * s)), Image.BILINEAR).rotate(-220 * k * k, expand=True, resample=Image.BILINEAR)
    c = b.copy(); u = _muot(k); dan(c, q, int(W / 2 + (x - W / 2) * u - q.width / 2), int(H / 2 + (y - H / 2) * u - q.height / 2)); return c
def cc_phu(a, b, k, ve=None):             # một đám đồ vật tràn qua che màn hình; ve(d, x, y, r, i)
    c = (a if k < 0.5 else b).copy(); d = ImageDraw.Draw(c); rnd = random.Random(5)
    for i in range(190):
        x = rnd.random() * W; y = (2.1 - 3.2 * k + rnd.random() * 1.2 - 0.6) * H; r = rnd.randint(70, 120)
        (ve or (lambda d, x, y, r, i: d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255), outline=C["ink"], width=5)))(d, x, y, r, i)
    return c
CC = {"cat": (cc_cat, 0.25, None), "truot": (cc_truot, 0.32, "whoosh"), "lia": (cc_lia, 0.34, "whoosh"), "lao": (cc_lao, 0.45, "whoosh"),
      "tron": (cc_tron, 0.45, "boing"), "hut": (cc_hut, 0.6, "slurp"), "phu": (cc_phu, 0.6, "whoosh")}

# ---------- biểu cảm phụ quanh nhân vật ----------
def tia_nhan(im, k=1.0, cx=W / 2, cy=700, col=(255, 255, 255), r=430, t=0):
    """Tia tập trung kiểu truyện tranh, dùng lúc sốc hay cao trào."""
    if k <= 0: return
    d = ImageDraw.Draw(im); rnd = random.Random(int(t * 12))
    for i in range(46):
        a = i / 46 * 2 * math.pi + rnd.random() * 0.1; r0 = r * (1.05 + 0.35 * rnd.random()) / k; w = 0.012 + 0.02 * rnd.random()
        d.polygon([(cx + r0 * math.cos(a), cy + r0 * 1.25 * math.sin(a)), (cx + 1700 * math.cos(a - w), cy + 1700 * math.sin(a - w)), (cx + 1700 * math.cos(a + w), cy + 1700 * math.sin(a + w))], fill=col)
def mo_hoi(d, x, y, t, s=1.0):
    for k in range(4):
        p = (t * 1.8 + k / 4) % 1; a = (-2.6, -2.1, -1.0, -0.5)[k]; q = (70 + 60 * p) * s
        X, Y = x + q * math.cos(a), y + q * math.sin(a) + 50 * p * p; r = 11 * s * (1 - p * 0.6)
        d.ellipse((X - r * 0.7, Y - r, X + r * 0.7, Y + r), fill=(150, 210, 255), outline=C["ink"], width=3)
def sao_quay(d, x, y, t, s=1.0):
    for k in range(4):
        a = t * 5 + k * math.pi / 2; sparkle(d, x + 95 * s * math.cos(a), y + 24 * s * math.sin(a), (17 + 5 * math.sin(a)) * s, C["yellow"])
def bui_dat(d, x, y, t, t0, s=1.0):
    p = (t - t0) / 0.45
    if 0 <= p <= 1:
        for k in (-2, -1, 1, 2):
            r = (26 - 6 * abs(k)) * s * (1 - p * 0.7); X = x + k * (50 + 45 * p) * s; Y = y - 22 * p * s
            d.ellipse((X - r, Y - r, X + r, Y + r), fill=(255, 250, 240), outline=C["ink"], width=3)
def cham_than(d, x, y, t, t0, s=1.0, chu="!"):
    k = ease_out_back((t - t0) / 0.25)
    if k > 0.05 and t - t0 < 1.3: d.text((x, y), chu, font=font(int(120 * s * k)), fill=C["red"], stroke_width=8, stroke_fill=(255, 255, 255), anchor="mm")
def bong_noi(im, text, x, y, t, t0=0, size=34, duoi=(0, 1)):
    """Bong bóng thoại nhỏ cho nhân vật mini hay tin nhắn."""
    k = ease_out_back((t - t0) / 0.3)
    if k <= 0.05: return
    f = font(max(8, int(size * k))); tw = f.getbbox(text)[2]; h = size * 0.85 * k; d = ImageDraw.Draw(im)
    d.polygon([(x - 14, y + duoi[1] * h * 0.8), (x + 14, y + duoi[1] * h * 0.8), (x + duoi[0] * 40, y + duoi[1] * (h + 30))], fill=(255, 255, 255), outline=C["ink"], width=5)
    d.rounded_rectangle((x - tw / 2 - 20, y - h, x + tw / 2 + 20, y + h), 22, fill=(255, 255, 255), outline=C["ink"], width=5)
    d.rectangle((x - 11, y + duoi[1] * h * 0.6 - 6, x + 11, y + duoi[1] * h * 0.6 + 6), fill=(255, 255, 255))
    d.text((x, y), text, font=f, fill=C["ink"], anchor="mm")
def dong_ho(im, giay, x=360, y=360, t=0):
    """Đồng hồ đếm ngược, dùng chung nhiều cảnh để giữ hồi hộp."""
    gap = giay <= 20; s = 1 + (0.06 * abs(math.sin(t * 8)) if gap else 0); f = font(int(50 * s)); txt = f"{int(giay) // 60:02d}:{int(giay) % 60:02d}"; d = ImageDraw.Draw(im)
    w = 96 * s; d.rounded_rectangle((x - w, y - 32 * s + 5, x + w, y + 32 * s + 5), 18, fill=(30, 20, 40))
    d.rounded_rectangle((x - w, y - 32 * s, x + w, y + 32 * s), 18, fill=C["red"] if gap else (45, 45, 62), outline=C["ink"], width=5); d.text((x, y + 2), txt, font=f, fill=(255, 255, 255), anchor="mm")

# ---------- nhân vật mini (nhân hóa đồ vật, kẻ phản diện hay đồng đội) ----------
def mini(im, x, y, r, t=0.0, mat="cuoi", mau=(240, 208, 135), dang="vun", tay=0.0, rot=0.0, i=0):
    """Nhân vật mini có mặt mũi tay chân. mat: cuoi, le_luoi, so, ngu. dang: vun (mảnh vụn), giot, tron. tay: 0 xuôi, 1 giơ cao."""
    n = int(r * 4); s = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(s); c = n / 2; ink = C["ink"]; lw = max(3, int(r * 0.09))
    v = math.sin(t * 9 + i)
    for sx in (-1, 1):
        d.line((c + sx * r * 0.35, c + r * 0.7, c + sx * r * 0.42, c + r * 1.15), fill=ink, width=lw + 2)
        d.line((c + sx * r * 0.42, c + r * 1.15, c + sx * r * 0.66, c + r * 1.15), fill=ink, width=lw + 2)
        ay = r * (0.45 - 1.25 * tay) + v * r * 0.12
        d.line((c + sx * r * 0.8, c + r * 0.1, c + sx * r * 1.35, c + ay), fill=ink, width=lw + 2)
    if dang == "vun":
        rnd = random.Random(i); pts = [(c + r * (0.86 + 0.24 * rnd.random()) * math.cos(a), c + r * (0.8 + 0.22 * rnd.random()) * math.sin(a)) for a in [k * 2 * math.pi / 7 + 0.2 for k in range(7)]]
        d.polygon(pts, fill=mau); d.line(pts + pts[:2], fill=ink, width=lw, joint="curve")
        for k in range(3): d.ellipse((c - r * 0.5 + k * r * 0.45, c - r * 0.62 + (k % 2) * r * 0.1, c - r * 0.38 + k * r * 0.45, c - r * 0.5 + (k % 2) * r * 0.1), fill=(205, 90, 60))
    elif dang == "giot":
        d.polygon([(c, c - r * 1.35), (c - r * 0.8, c), (c + r * 0.8, c)], fill=mau, outline=ink, width=lw); d.ellipse((c - r * 0.92, c - r * 0.6, c + r * 0.92, c + r), fill=mau, outline=ink, width=lw); d.polygon([(c, c - r * 1.15), (c - r * 0.72, c + r * 0.1), (c + r * 0.72, c + r * 0.1)], fill=mau)
    else: d.ellipse((c - r, c - r, c + r, c + r), fill=mau, outline=ink, width=lw)
    for sx in (-1, 1):
        ex, ey = c + sx * r * 0.33, c - r * 0.08
        if mat in ("cuoi", "le_luoi"): d.arc((ex - r * 0.18, ey - r * 0.14, ex + r * 0.18, ey + r * 0.22), 190, 350, fill=ink, width=lw)
        elif mat == "ngu": d.line((ex - r * 0.16, ey, ex + r * 0.16, ey), fill=ink, width=lw)
        else:
            q = r * 0.27; d.ellipse((ex - q, ey - q, ex + q, ey + q), fill=(255, 255, 255), outline=ink, width=max(2, lw - 1)); d.ellipse((ex - q * 0.3, ey - q * 0.3, ex + q * 0.3, ey + q * 0.3), fill=ink)
    my = c + r * 0.36
    if mat == "so": d.ellipse((c - r * 0.2, my - r * 0.1, c + r * 0.2, my + r * 0.32), fill=(150, 40, 50), outline=ink, width=lw)
    elif mat == "ngu": d.line((c - r * 0.1, my, c + r * 0.1, my), fill=ink, width=lw)
    else:
        d.chord((c - r * 0.3, my - r * 0.3, c + r * 0.3, my + r * 0.24), 0, 180, fill=(150, 40, 50), outline=ink, width=max(2, lw - 1))
        if mat == "le_luoi": d.rounded_rectangle((c - r * 0.13, my, c + r * 0.15, my + r * 0.42), int(r * 0.12), fill=(255, 130, 150), outline=ink, width=max(2, lw - 1))
    if rot: s = s.rotate(-rot, resample=Image.BICUBIC)
    dan(im, s, int(x - n / 2), int(y - n / 2))

def tay_gau(im, x0, y0, x1, y1, w=60, who="M"):
    """Cánh tay gấu kéo dài từ (x0, y0) tới bàn tay (x1, y1)."""
    mau = {"B": (250, 246, 242), "M": (196, 138, 94), "A": (230, 198, 162)}[who]; d = ImageDraw.Draw(im)
    for ex, c in ((6, (78, 50, 41)), (0, mau)):
        r = w / 2 + ex; d.line((x0, y0, x1, y1), fill=c, width=int(2 * r)); d.ellipse((x0 - r, y0 - r, x0 + r, y0 + r), fill=c); q = r * 1.22; d.ellipse((x1 - q, y1 - q, x1 + q, y1 + q), fill=c)
