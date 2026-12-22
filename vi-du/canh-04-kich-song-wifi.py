import os
GOI = os.environ["GOI_SKILL"]      # lam-video.py đặt sẵn
VD = os.environ["THU_MUC_VIDEO"]
exec(open(os.path.join(GOI, "scripts", "engine.py"), encoding="utf-8").read())

# ---------- props ----------
def wifi_icon(d, x, y, s, bars, col=(40, 30, 45), dim=(200, 200, 210)):
    """fan-shaped wifi icon, bars 0..3 lit"""
    d.ellipse((x - 7 * s, y - 7 * s, x + 7 * s, y + 7 * s), fill=col if bars > 0 else dim)
    for k in range(1, 4):
        r = 18 * s * k
        d.arc((x - r, y - r, x + r, y + r), 225, 315, fill=col if bars > k else dim, width=max(2, int(8 * s)))

def phone_bars(bars, playing=False, t=0.0):
    def f(d, hx, hy, k):
        s = k
        d.rounded_rectangle((hx - 32 * s, hy - 116 * s, hx + 32 * s, hy + 6 * s), int(9 * s), fill=(30, 30, 40), outline=(70, 48, 40), width=max(2, int(3 * s)))
        d.rectangle((hx - 26 * s, hy - 106 * s, hx + 26 * s, hy - 4 * s), fill=(255, 255, 255))
        col = (40, 190, 100) if bars >= 3 else (230, 50, 60)
        wifi_icon(d, hx, hy - 64 * s, 0.9 * s, bars + 1 if bars else 1, col)
        if playing:
            d.polygon([(hx - 9 * s, hy - 40 * s), (hx - 9 * s, hy - 20 * s), (hx + 10 * s, hy - 30 * s)], fill=(230, 50, 60))
        else:
            a = (t * 360) % 360
            r = 10 * s
            d.arc((hx - r, hy - 40 * s - r, hx + r, hy - 40 * s + r), a, a + 270, fill=(120, 120, 130), width=max(2, int(3 * s)))
    return f

def map_paper(d, hx, hy, k):
    s = k
    x0, y0 = hx - 70 * s, hy - 120 * s
    d.rounded_rectangle((x0, y0, x0 + 140 * s, y0 + 110 * s), int(6 * s), fill=(255, 248, 220), outline=(70, 48, 40), width=max(2, int(3 * s)))
    pts = [(x0 + 18 * s, y0 + 88 * s), (x0 + 45 * s, y0 + 60 * s), (x0 + 75 * s, y0 + 78 * s), (x0 + 112 * s, y0 + 30 * s)]
    for a, b in zip(pts, pts[1:]):
        for q in range(4):
            u = q / 4; v = u + 0.12
            d.line((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v), fill=(230, 50, 60), width=max(2, int(4 * s)))
    cx, cy = pts[-1]
    d.line((cx - 9 * s, cy - 9 * s, cx + 9 * s, cy + 9 * s), fill=(230, 50, 60), width=max(2, int(5 * s)))
    d.line((cx + 9 * s, cy - 9 * s, cx - 9 * s, cy + 9 * s), fill=(230, 50, 60), width=max(2, int(5 * s)))

def router(d, x, y, s=1.0):
    d.rounded_rectangle((x - 50 * s, y - 22 * s, x + 50 * s, y + 18 * s), int(10 * s), fill=(60, 64, 80), outline=C["ink"], width=4)
    for dx in (-30, 30):
        d.line((x + dx * s, y - 22 * s, x + dx * s * 1.3, y - 75 * s), fill=C["ink"], width=int(7 * s))
    for k in range(3): d.ellipse((x - 22 * s + k * 20 * s - 4, y - 4, x - 22 * s + k * 20 * s + 4, y + 4), fill=(80, 230, 120))

def repeater(im, x, y, s, t=0.0, glow=True):
    """white box with four antennas (illustration)"""
    d = ImageDraw.Draw(im)
    if glow:
        for k in range(3):
            r = (120 + ((t * 120 + k * 60) % 180)) * s; a = max(0, 1 - ((t * 120 + k * 60) % 180) / 180)
            d.arc((x - r, y - r - 40 * s, x + r, y + r - 40 * s), 200, 340, fill=(255, 255, 255), width=max(1, int(6 * s * a)))
    for dx, ang in ((-78, -14), (-30, -5), (30, 5), (78, 14)):
        bx = x + dx * s; by = y - 70 * s
        ex = bx + math.sin(math.radians(ang)) * 150 * s; ey = by - math.cos(math.radians(ang)) * 150 * s
        d.line((bx, by, ex, ey), fill=C["ink"], width=int(22 * s))
        d.line((bx, by, ex, ey), fill=(55, 58, 70), width=int(14 * s))
        d.ellipse((ex - 9 * s, ey - 9 * s, ex + 9 * s, ey + 9 * s), fill=(55, 58, 70), outline=C["ink"], width=3)
    d.rounded_rectangle((x - 110 * s, y - 80 * s, x + 110 * s, y + 80 * s), int(34 * s), fill=(250, 250, 252), outline=C["ink"], width=max(3, int(6 * s)))
    d.rounded_rectangle((x - 96 * s, y - 66 * s, x + 96 * s, y - 30 * s), int(14 * s), fill=(232, 236, 245))
    d.text((x, y - 4 * s), "WiFi 6", font=font(max(1, int(44 * s))), fill=C["blue"], anchor="mm")
    for k in range(4):
        on = (t * 3 + k) % 4 < 3
        d.ellipse((x - 54 * s + k * 36 * s - 7 * s, y + 46 * s - 7 * s, x - 54 * s + k * 36 * s + 7 * s, y + 46 * s + 7 * s), fill=(80, 230, 120) if on else (190, 200, 200))

def stool(d, x, y):
    d.rounded_rectangle((x - 110, y, x + 110, y + 30), 10, fill=C["woodl"], outline=C["ink"], width=5)
    for dx in (-85, 85): d.rectangle((x + dx - 12, y + 30, x + dx + 12, y + 170), fill=C["wood"], outline=C["ink"], width=4)
    d.rectangle((x - 85, y + 110, x + 85, y + 124), fill=C["wood"], outline=C["ink"], width=3)

_bgs = {}
def bedroom():
    if "bed" in _bgs: return _bgs["bed"]
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        u = y / H; d.line((0, y, W, y), fill=(int(120 - 30 * u), int(140 - 30 * u), int(205 - 40 * u)))
    d.rectangle((0, 980, W, H), fill=(110, 80, 120)); d.line((0, 980, W, 980), fill=C["ink"], width=5)
    d.rounded_rectangle((60, 300, 290, 560), 14, fill=(30, 40, 90), outline=C["ink"], width=5)
    d.ellipse((190, 330, 250, 390), fill=(255, 240, 170)); d.ellipse((210, 322, 262, 380), fill=(30, 40, 90))
    for (sx, sy) in ((100, 360), (140, 470), (240, 500), (120, 520)): sparkle(d, sx, sy, 7)
    d.line((175, 300, 175, 560), fill=C["ink"], width=5); d.line((60, 430, 290, 430), fill=C["ink"], width=5)
    # bed on the right
    d.rounded_rectangle((420, 760, 700, 1000), 18, fill=(250, 230, 240), outline=C["ink"], width=5)
    d.rounded_rectangle((430, 830, 690, 990), 16, fill=(255, 170, 190), outline=C["ink"], width=4)
    d.rounded_rectangle((440, 780, 560, 840), 20, fill=C["white"], outline=C["ink"], width=4)
    d.rectangle((410, 700, 440, 1010), fill=C["wood"], outline=C["ink"], width=4)
    # poster
    d.rounded_rectangle((380, 330, 560, 520), 12, fill=(255, 214, 64), outline=C["ink"], width=5)
    wifi_icon(d, 470, 470, 2.2, 4, C["ink"])
    _bgs["bed"] = im
    return im

# ---------- floor plan ----------
PLAN = (50, 360, 670, 880)
WALLS = (260, 460)
def plan(im, t, rep=None, mit_bars=1, show_runner=False, spot=None):
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = PLAN
    d.rounded_rectangle((x0, y0, x1, y1), 16, fill=(250, 244, 230), outline=C["ink"], width=8)
    d.rectangle((x0 + 4, y0 + 4, WALLS[0], y1 - 4), fill=(225, 240, 255))
    d.rectangle((WALLS[1], y0 + 4, x1 - 4, y1 - 4), fill=(255, 228, 236))
    # waves
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    def waves(cx, cy, base, phase):
        for k in range(6):
            r = (t * 150 + k * 90 + phase) % 540
            st = base
            if cx + r > WALLS[0] + 2 and cx < WALLS[0]: st *= 0.5
            if cx + r > WALLS[1] + 2 and cx < WALLS[1]: st *= 0.4
            a = int(255 * st * max(0, 1 - r / 560)); wdt = max(2, int(12 * st))
            if a > 8: ld.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(50, 110, 230, a), width=wdt)
    waves(150, 620, 1.0, 0)
    if rep: waves(rep[0], rep[1], 0.9, 45)
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((x0 + 6, y0 + 6, x1 - 6, y1 - 6), fill=255)
    im.paste(lay, (0, 0), Image.composite(lay.split()[3], Image.new("L", (W, H), 0), m))
    d = ImageDraw.Draw(im)
    for wx in WALLS:
        d.rectangle((wx - 9, y0, wx + 9, 560), fill=(120, 85, 70), outline=C["ink"], width=3)
        d.rectangle((wx - 9, 660, wx + 9, y1), fill=(120, 85, 70), outline=C["ink"], width=3)
        d.arc((wx - 2, 560, wx + 98, 660), 180, 270, fill=C["ink"], width=3)
    d.text((155, 400), "PHÒNG KHÁCH", font=font(26), fill=C["ink"], anchor="mm")
    d.text((565, 400), "PHÒNG MÍT", font=font(26), fill=C["ink"], anchor="mm")
    router(d, 150, 650, 0.9)
    if rep:
        repeater(im, rep[0], rep[1] + 10, 0.32, t, glow=False); d = ImageDraw.Draw(im)
    d.rounded_rectangle((500, 720, 630, 800), 14, fill=C["white"], outline=C["ink"], width=4)
    wifi_icon(d, 565, 785, 1.3, mit_bars, C["green"] if mit_bars >= 3 else C["red"])
    if show_runner:
        u = (t * 0.35) % 1; rx = 160 + 380 * u; ry = 830
        sl = max(0.35, 1 - u * 0.8)
        wifi_icon(d, rx, ry - 10, 1.0 * sl + 0.3, 4, C["blue"])
        for k, ph in enumerate((0, math.pi)):
            lx = rx + 10 * math.sin(t * 14 * sl + ph); d.line((rx - 4 + 8 * k, ry - 4, lx, ry + 22), fill=C["ink"], width=4)
        if u > 0.45:
            d.ellipse((rx + 18, ry - 52, rx + 30, ry - 36), fill=(120, 195, 255), outline=C["ink"], width=2)
    if spot:
        for (sx, sy, ok, delay) in spot:
            if t < delay: continue
            col = C["green"] if ok else C["red"]
            d.ellipse((sx - 34, sy - 34, sx + 34, sy + 34), fill=col, outline=C["ink"], width=4)
            if ok: d.line((sx - 16, sy, sx - 4, sy + 14, sx + 18, sy - 14), fill=C["white"], width=8)
            else:
                d.line((sx - 14, sy - 14, sx + 14, sy + 14), fill=C["white"], width=8); d.line((sx + 14, sy - 14, sx - 14, sy + 14), fill=C["white"], width=8)
            ev(f"spot{sx}", "ding" if ok else "buzz", GT - t + delay)

def pair_low(im, t, bmood="happy", mmood="normal", barms=(15, 110), marms=(15, 15), held_m=None, bhop=0, mhop=0):
    B(im, 130, 1265, 160, t, bmood, arms=barms, face=0.5, hop=bhop)
    M(im, 600, 1265, 160, t, mmood, arms=marms, face=-0.5, held=held_m, hop=mhop)

# ---------- scenes ----------
def S0(t, ss):
    im = bedroom().copy().convert("RGBA"); d = ImageDraw.Draw(im)
    stool(d, 520, 1000)
    wob = math.sin(t * 3.2) * 0.35
    B(im, 180, 1170, 280, t, "shock" if t > ss[1] else "normal", arms=(15, 60 if t > ss[1] else 15), face=0.4, hop=hopk(t, ss[1]))
    M(im, 520 + wob * 10, 1005, 270, t, "worry" if t < 1.0 else "happy", arms=(70 + 15 * math.sin(t * 3.2), 140), face=wob, held=phone_bars(1, False, t))
    label(im, "1 VẠCH WIFI", 360, 290, C["red"], t, 54, -4, delay=0.6)
    if t > ss[1]: label(im, "TẬP THỂ DỤC?", 220, 690, C["yellow"], t, 46, 4, delay=ss[1] + 0.4)
    return im

def S1(t, ss):
    im = bedroom().copy().convert("RGBA"); d = ImageDraw.Draw(im)
    mm = "shock" if t > ss[1] + 0.8 else "happy"
    B(im, 170, 1170, 280, t, "happy", arms=(15, 120 if t > ss[1] else 15), face=0.4, hop=hopk(t, ss[1]))
    M(im, 470, 1170, 290, t, mm, arms=(15, 95), face=-0.4, held=map_paper)
    if t < ss[1]: label(im, "WIFI ĐI LẠC?", 360, 290, C["blue"], t, 56, -3, delay=0.4)
    if t > ss[1]:
        qmarks(ImageDraw.Draw(im), 470, 680, t)
        label(im, "KHÔNG BIẾT ĐỌC BẢN ĐỒ!", 360, 300, C["orange"], t, 40, 3, delay=ss[1] + 0.6)
    return im

def S2(t, ss):
    im = bg("grid").copy().convert("RGBA")
    bars = 1
    plan(im, t, mit_bars=bars, show_runner=True)
    label(im, "XUYÊN TƯỜNG = YẾU BỚT", 360, 935, C["yellow"], t, 42, -2, delay=0.6)
    if t > ss[1]: label(im, "CÒN CHÚT XÍU", 360, 1020, C["red"], t, 46, 3, delay=ss[1] + 1.0)
    mm = "worry" if t > ss[2] else "normal"
    pair_low(im, t, "happy", mm, barms=(15, wave_arm(t, 110, 15, 3)), marms=(15, 60 if mm == "worry" else 15))
    return im

def S3(t, ss):
    im = bg("grid").copy().convert("RGBA")
    plan(im, t, mit_bars=1)
    d = ImageDraw.Draw(im)
    if t < ss[1]:
        k = ease(t / 1.2); rx = 150 + 390 * k
        d.line((150, 700, rx, 700), fill=C["red"], width=6)
        d.polygon([(rx, 686), (rx + 22, 700), (rx, 714)], fill=C["red"])
        label(im, "DỜI CỤC WIFI?", 360, 935, C["orange"], t, 48, -3, delay=0.5)
    else:
        tt = t - ss[1]
        d.ellipse((230 - 6, 700 - 6, 230 + 6, 700 + 6), fill=C["red"])
        label(im, "KHỎI DỜI!", 360, 935, C["green"], t, 54, -3, delay=ss[1] + 0.1)
        label(im, "NGƯỜI TIẾP SỨC", 360, 1020, C["yellow"], t, 50, 3, delay=ss[1] + 0.9)
        # baton
        bx, by = 360, 560 - 20 * math.sin(tt * 5)
        if tt > 0.8:
            d.rounded_rectangle((bx - 50, by - 12, bx + 50, by + 12), 10, fill=C["orange"], outline=C["ink"], width=4)
    mm = "worry" if t < ss[1] else "happy"
    pair_low(im, t, "happy", mm, barms=(15, 120 if t > ss[1] else 15), marms=(15, 15), bhop=hopk(t, ss[1]))
    return im

def S4(t, ss):
    if t < ss[1]:
        im = bg("burst_blue").copy().convert("RGBA")
        k = max(0.05, ease_out_back(t / 0.5))
        repeater(im, 450, 700 + 6 * math.sin(t * 3), 1.15 * k, t)
        ev("reveal", "ding", GT - t + 0.1)
        B(im, 160, 1180, 250, t, "happy", arms=(15, 115), face=0.5, hop=hopk(t, 0.05))
        label(im, "KÍCH SÓNG WIFI 6", 360, 300, C["yellow"], t, 48, -3, delay=0.5)
        label(im, "1800 Mbps", 520, 1000, C["red"], t, 54, 3, delay=ss[0] + 3.4)
        small_caption(im, "Tốc độ theo mô tả của shop", 470, 1090, t, ss[0] + 3.4)
        return im
    tt = t - ss[1]
    im = bg("grid").copy().convert("RGBA")
    plan(im, tt, rep=(360, 600), mit_bars=3 if tt > 1.6 else 1)
    if tt > 1.6: ev("full", "ding", GT - tt + 1.6)
    label(im, "MỞ RỘNG VÙNG PHỦ SÓNG", 360, 935, C["green"], t, 40, -2, delay=ss[1] + 0.8)
    if t >= ss[2]:
        small_caption(im, "Tốc độ thực tế tùy gói cước và cục wifi", 360, 1020, t, ss[2])
    pair_low(im, tt, "happy", "happy" if tt > 1.6 else "normal", barms=(15, 110), marms=(15, 120 if tt > 1.6 else 15), mhop=hopk(tt, 1.6))
    return im

def S5(t, ss):
    im = bg("grid").copy().convert("RGBA")
    ok = t > 0.8
    plan(im, t, rep=(360, 600) if ok else None, mit_bars=3 if ok else 1,
         spot=[(360, 520, True, 0.8), (600, 500, False, ss[0] + 2.2)])
    label(im, "ĐẶT Ở KHOẢNG GIỮA", 360, 935, C["green"], t, 46, -3, delay=0.3)
    if t >= ss[1]:
        label(im, "CHUYỀN GẬY!", 360, 1020, C["orange"], t, 50, 3, delay=ss[1] + 0.5)
    if t >= ss[2]: label(im, "CHUẨN LUÔN!", 360, 300, C["yellow"], t, 56, -4, delay=ss[2])
    pair_low(im, t, "happy", "happy", barms=(15, 110 if t < ss[2] else wave_arm(t, 120, 20, 6)), marms=(15, 15), bhop=hopk(t, ss[2]), mhop=hopk(t, ss[2] + 0.1))
    return im

def S6(t, ss):
    im = bedroom().copy().convert("RGBA")
    habit = t > ss[1] - 0.3
    raise_k = ramp(t, ss[1] - 0.3, 0.5) if habit else 0
    marm = 95 + 45 * raise_k
    B(im, 170, 1170, 280, t, "shock" if ss[1] <= t < ss[2] else "happy", arms=(15, 120 if t > ss[1] else 15), face=0.4, hop=hopk(t, ss[1]))
    M(im, 480, 1170, 290, t, "happy", arms=(15, marm), face=-0.4, held=phone_bars(3, True, t), hop=hopk(t, 0.2) + hopk(t, ss[2] + 0.4))
    label(im, "MƯỢT RE!", 360, 300, C["green"], t, 60, -4, delay=0.5)
    if t > ss[2]: label(im, "QUEN TAY!", 360, 690, C["orange"], t, 56, 4, delay=ss[2] + 0.4)
    return im

def S7(t, ss):
    im = bg("burst_red").copy().convert("RGBA"); d = ImageDraw.Draw(im)
    cart(d, 470, 430, 1.2, t); ev("cash", "kaching", GT - t + 0.3)
    arrow_down(d, 600, 300, t)
    label(im, "BẤM GIỎ HÀNG", 440, 570, C["red"], t, 50, -3, delay=0.3)
    B(im, 200, 1080, 270, t, "happy", arms=(15, 115), face=0.4, held=hold_phone)
    M(im, 540, 1080, 250, t, "happy", arms=(15, wave_arm(t, 100, 25, 6) if t >= ss[1] else 15), face=-0.4, hop=hopk(t, ss[1]))
    if t >= ss[1]: label(im, "GỬI ĐỨA HAY LEO GHẾ", 360, 300, C["yellow"], t, 40, -2, delay=ss[1] + 0.3)
    return im

SC = [S0, S1, S2, S3, S4, S5, S6, S7]
SAME_BG = {1, 3, 5}
run()
