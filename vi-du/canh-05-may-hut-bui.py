import os
GOI = os.environ["GOI_SKILL"]      # lam-video.py đặt sẵn
VD = os.environ["THU_MUC_VIDEO"]
exec(open(os.path.join(GOI, "scripts", "engine.py"), encoding="utf-8").read())

CRUMB = (236, 205, 140)
def crumb(d, x, y, r=7, rot=0.0):
    pts = [(x + r * math.cos(rot + a), y + r * 0.8 * math.sin(rot + a)) for a in (0, 2.1, 3.9, 5.2)]
    d.polygon(pts, fill=CRUMB, outline=(170, 130, 70))

SEAT_CR = [(random.Random(k).randint(250, 470), random.Random(k + 99).randint(985, 1040), random.Random(k).random() * 6) for k in range(26)]

def sofa(im, crumbs=1.0, t=0.0, sucked_to=None, suck_k=0.0, clean_spark=False):
    d = ImageDraw.Draw(im)
    x0, x1 = 90, 630
    d.rounded_rectangle((x0 + 30, 820, x1 - 30, 1000), 34, fill=(240, 120, 90), outline=C["ink"], width=6)
    d.line((360, 840, 360, 990), fill=(200, 90, 70), width=5)
    d.rounded_rectangle((x0 + 20, 970, x1 - 20, 1070), 26, fill=(250, 140, 105), outline=C["ink"], width=6)
    d.line((360, 975, 360, 1065), fill=C["ink"], width=5)
    for ax in (x0, x1 - 70):
        d.rounded_rectangle((ax - 10, 900, ax + 80, 1090), 30, fill=(225, 105, 80), outline=C["ink"], width=6)
    for fx in (x0 + 50, x1 - 50): d.rectangle((fx - 12, 1088, fx + 12, 1120), fill=C["woodd"], outline=C["ink"], width=3)
    n = int(len(SEAT_CR) * crumbs)
    for (cx, cy, r) in SEAT_CR[:n]:
        if sucked_to and suck_k > 0:
            cx = cx + (sucked_to[0] - cx) * suck_k; cy = cy + (sucked_to[1] - cy) * suck_k
            if suck_k > 0.98: continue
        crumb(d, cx, cy, 9, r + t * 2 * suck_k)
    if clean_spark:
        for i in range(4): sparkle(d, 200 + i * 110, 990 - 20 * (i % 2), 16 * abs(math.sin(t * 4 + i)))

_bgs = {}
def living():
    if "liv" in _bgs: return _bgs["liv"]
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        u = y / H; d.line((0, y, W, y), fill=(int(190 - 30 * u), int(230 - 30 * u), int(215 - 35 * u)))
    for x in range(0, W, 60): d.line((x, 0, x, 1100), fill=(178, 220, 204), width=3)
    d.rectangle((0, 1100, W, H), fill=(196, 150, 110)); d.line((0, 1100, W, 1100), fill=C["ink"], width=5)
    d.rounded_rectangle((250, 420, 470, 600), 12, fill=(255, 250, 235), outline=C["ink"], width=6)
    d.ellipse((290, 460, 350, 520), fill=(255, 214, 64)); d.polygon([(270, 585), (340, 500), (400, 585)], fill=(80, 180, 120))
    d.polygon([(340, 585), (410, 520), (455, 585)], fill=(60, 150, 100))
    d.ellipse((560, 320, 660, 420), fill=C["white"], outline=C["ink"], width=5)
    d.line((610, 370, 610, 338), fill=C["ink"], width=5); d.line((610, 370, 634, 380), fill=C["ink"], width=5)
    _bgs["liv"] = im
    return im

def vac(im, x, y, s, facing=1, t=0.0, run=0.0, battery_dy=0.0):
    """handheld vacuum/blower gun; (x,y) = grip centre. Illustration only."""
    lay = Image.new("RGBA", (int(660 * s) + 20, int(360 * s) + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    S = lambda v: v * s
    ox, oy = S(230), S(150)  # grip in layer
    P = lambda px, py: (ox + S(px), oy + S(py))
    ink = C["ink"]; lw = max(3, int(5 * s))
    # nozzle (front, to the right)
    d.polygon([P(80, -70), P(270, -50), P(270, -26), P(80, -10)], fill=(70, 74, 88), outline=ink)
    d.rounded_rectangle((*P(262, -56), *P(282, -20)), int(S(6)), fill=(40, 42, 52), outline=ink, width=lw)
    # body
    d.rounded_rectangle((*P(-170, -110), *P(110, 0)), int(S(48)), fill=(250, 250, 252), outline=ink, width=lw)
    d.rounded_rectangle((*P(-150, -96), *P(-60, -14)), int(S(30)), fill=(255, 150, 40), outline=ink, width=lw)
    for k in range(4): d.line((*P(-136 + k * 18, -80), *P(-136 + k * 18, -30)), fill=(200, 100, 20), width=max(2, int(4 * s)))
    d.text(P(30, -55), "BFJ", font=font(max(1, int(36 * s))), fill=C["blue"], anchor="mm")
    # rear blow vent
    d.rounded_rectangle((*P(-192, -86), *P(-166, -24)), int(S(8)), fill=(60, 64, 80), outline=ink, width=lw)
    # handle
    d.polygon([P(-40, -10), P(20, -10), P(10, 90), P(-30, 90)], fill=(60, 64, 80), outline=ink)
    d.rounded_rectangle((*P(-2, 0), *P(14, 30)), int(S(4)), fill=(255, 150, 40), outline=ink, width=max(2, int(3 * s)))
    # battery
    by = 90 + battery_dy
    d.rounded_rectangle((*P(-80, by), *P(60, by + 70)), int(S(14)), fill=(40, 120, 200), outline=ink, width=lw)
    d.rectangle((*P(-60, by + 22), *P(40, by + 34)), fill=(80, 230, 120) if battery_dy == 0 else (200, 200, 200))
    if run > 0:
        for k in range(5):
            ph = (t * 3 + k / 5) % 1
            yy = -70 + 50 * (k / 4)
            d.line((*P(300 + 120 * (1 - ph), yy - 10), *P(300 + 120 * (1 - ph) + 40, yy - 10)), fill=(255, 255, 255, int(220 * run)), width=max(2, int(5 * s)))
    if facing < 0: lay = lay.transpose(Image.FLIP_LEFT_RIGHT); gx = lay.width - ox
    else: gx = ox
    im.alpha_composite(lay, (int(x - gx), int(y - oy)))

def vac_held(run=0.0, t=0.0):
    def f(d, hx, hy, k):
        vac(f.im, hx, hy, 0.55 * k / 0.9, 1, t, run)
    return f

def snack_bag(d, hx, hy, k):
    s = k
    d.polygon([(hx - 36 * s, hy - 96 * s), (hx + 36 * s, hy - 96 * s), (hx + 44 * s, hy + 6 * s), (hx - 44 * s, hy + 6 * s)], fill=(255, 214, 64), outline=C["ink"])
    d.rectangle((hx - 40 * s, hy - 64 * s, hx + 40 * s, hy - 36 * s), fill=C["red"])
    d.line((hx - 36 * s, hy - 96 * s, hx + 36 * s, hy - 96 * s), fill=C["ink"], width=max(2, int(4 * s)))
    for q in range(3): crumb(d, hx - 16 * s + q * 16 * s, hy - 104 * s, 6 * s, q)

def wind(d, x, y, t, dirx=-1, n=4, col=(255, 255, 255)):
    for k in range(n):
        ph = (t * 2.2 + k / n) % 1
        xx = x + dirx * 260 * ph; yy = y - 30 + k * 22
        d.line((xx, yy, xx + dirx * 70, yy), fill=col, width=5)

# ---------- scenes ----------
def S0(t, ss):
    im = living().copy().convert("RGBA")
    sofa(im, 1.0, t)
    d = ImageDraw.Draw(im)
    for k in range(10):  # crumbs drifting down like snow
        ph = (t * 0.25 + k / 10) % 1
        crumb(d, 230 + (k * 53) % 270 + 12 * math.sin(t * 2 + k), 700 + ph * 300, 6, t + k)
    B(im, 130, 1190, 220, t, "shock" if t < ss[1] else "normal", arms=(15, 70 if t < ss[1] else 15), face=0.4, hop=hopk(t, 0.1))
    chew = 95 + 10 * math.sin(t * 8) if t < ss[1] else 95
    M(im, 560, 1190, 220, t, "happy", arms=(15, chew - 35), face=-0.4, held=snack_bag)
    label(im, "TUYẾT RƠI?", 360, 300, C["blue"], t, 58, -4, delay=0.4)
    if t > ss[1]: label(im, "VỤN BÁNH TRÁNG!", 360, 640, C["orange"], t, 52, 3, delay=ss[1] + 0.5)
    return im

def S1(t, ss):
    im = living().copy().convert("RGBA")
    blow = ss[0] + 1.6 < t
    tb = t - (ss[0] + 1.6)
    sofa(im, 0.5 if blow else 1.0, t)
    d = ImageDraw.Draw(im)
    hit = t > ss[1]
    B(im, 130, 1190, 220, t, "shock" if hit else "normal", arms=(110 if hit else 15, 110 if hit else 15), face=0.4, hop=hopk(t, ss[1]))
    M(im, 560, 1190, 220, t, "happy" if not hit else "worry", arms=(15, 15), face=-0.6)
    if blow:
        ev("blow", "blow", GT - tb)
        wind(d, 470, 760, t, -1, 4)
        for k in range(14):
            ph = min(1, max(0, tb * 1.1 - k * 0.04))
            sx, sy = 260 + (k * 37) % 220, 1000
            ex, ey = 100 + (k * 19) % 70, 960 + (k * 23) % 60
            cx = sx + (ex - sx) * ph; cy = sy + (ey - sy) * ph - 120 * math.sin(math.pi * ph)
            if ph > 0: crumb(d, cx, cy, 7, k + t * 6)
    label(im, "PHÙ PHÙ!", 470, 640, C["yellow"], t, 56, 4, delay=1.2)
    if hit: label(im, "BAY VÔ MẶT!", 360, 300, C["red"], t, 58, -3, delay=ss[1] + 0.2)
    return im

def gap_section(im, t, paw=False, crumbs_in=True):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 380, 340, 900), 60, fill=(250, 140, 105), outline=C["ink"], width=8)
    d.rounded_rectangle((380, 380, 680, 900), 60, fill=(250, 140, 105), outline=C["ink"], width=8)
    d.rectangle((340, 420, 380, 900), fill=(80, 40, 40))
    d.text((360, 930), "KHE GHẾ", font=font(34), fill=C["white"], anchor="mm")
    if crumbs_in:
        for k in range(9):
            ph = min(1, ((t * 0.6) + k / 9) % 1.3)
            y = 360 + ph * 520
            crumb(d, 360 + 6 * math.sin(k * 2), min(y, 860 - (k % 4) * 14), 8, k)
    if paw:
        py = 300 + 40 * math.sin(t * 5)
        d.ellipse((290, py - 60, 430, py + 60), fill=(170, 112, 78), outline=C["ink"], width=6)
        for k in range(3): d.ellipse((312 + k * 34, py + 14, 342 + k * 34, py + 44), fill=(245, 200, 170))
        d.ellipse((520, 240, 600, 320), fill=C["red"], outline=C["ink"], width=4)
        d.line((540, 260, 580, 300), fill=C["white"], width=9); d.line((580, 260, 540, 300), fill=C["white"], width=9)

def S2(t, ss):
    im = bg("space_purple").copy().convert("RGBA")
    gap_section(im, t, paw=t > ss[1] + 0.4)
    if t > ss[1] + 0.4: ev("x", "buzz", GT - t + ss[1] + 0.4)
    label(im, "CHUI XUỐNG KHE", 360, 300, C["orange"], t, 52, -3, delay=ss[0] + 2.0)
    if t > ss[1]: label(im, "TAY KHÔNG LỌT", 360, 1010, C["red"], t, 50, 3, delay=ss[1] + 0.8)
    B(im, 120, 1250, 170, t, "normal", arms=(15, 110), face=0.5)
    M(im, 600, 1250, 170, t, "worry" if t > ss[1] else "normal", arms=(15, 60 if t > ss[1] else 15), face=-0.5)
    return im

def S3(t, ss):
    im = living().copy().convert("RGBA")
    sofa(im, 0.5, t)
    reveal = t > ss[1]
    aim = ramp(t, 0.2, 0.5)
    hands = B(im, 130, 1190, 220, t, "happy", arms=(15, 20 + 70 * aim), face=0.4, hop=hopk(t, ss[1]))
    vac(im, hands[1][0], hands[1][1], 0.6, 1, t)
    scared = ss[0] + 1.0 < t < ss[1] + 0.8
    M(im, 560, 1190, 220, t, "shock" if scared else "normal", arms=(140, 140) if scared else (15, 15), face=-0.4, hop=hopk(t, ss[0] + 1.0))
    label(im, "SÚNG GÌ VẬY?", 360, 300, C["red"], t, 56, -4, delay=0.4)
    if reveal: label(im, "MÁY HÚT BỤI!", 360, 640, C["green"], t, 56, 3, delay=ss[1] + 0.9)
    if reveal: ev("rv", "ding", GT - t + ss[1] + 0.9)
    return im

def S4(t, ss):
    im = bg("burst_orange").copy().convert("RGBA")
    k = max(0.05, ease_out_back(t / 0.5))
    seg = 0 if t < ss[1] else (1 if t < ss[2] else 2)
    bdy = 0.0
    if seg == 2:
        tt = t - ss[2]; bdy = 120 * (math.sin(min(1, tt / 2.4) * math.pi))
    vac(im, 380, 640 + 6 * math.sin(t * 3), 1.0 * k, 1, t, run=1.0 if seg == 1 else 0.0, battery_dy=bdy)
    d = ImageDraw.Draw(im)
    if seg == 1:
        tt = t - ss[1]; ev("suck", "suck", GT - tt)
        for q in range(8):
            ph = (tt * 0.9 + q / 8) % 1
            cx = 700 - 120 * ph; cy = 590 + 50 * math.sin(q) * (1 - ph)
            crumb(d, cx, cy, 8, q + t * 5)
        wind(d, 170, 590, t, -1, 3, (255, 255, 255))
        label(im, "HÚT", 600, 470, C["green"], t, 50, -3, delay=ss[1] + 0.3)
        label(im, "THỔI", 140, 470, C["blue"], t, 50, 3, delay=ss[1] + 1.4)
        if t > ss[1] + 1.4: ev("bl", "blow", GT - tt + 1.4)
    B(im, 140, 1190, 230, t, "happy", arms=(15, 115), face=0.5, hop=hopk(t, 0.05))
    if seg == 0:
        label(im, "MÁY HÚT + THỔI BỤI", 360, 300, C["yellow"], t, 46, -3, delay=0.5)
        label(im, "LỰC HÚT 28.000Pa", 470, 1000, C["red"], t, 46, 3, delay=ss[0] + 3.6)
        small_caption(im, "Thông số theo mô tả của shop", 470, 1090, t, ss[0] + 3.6)
    elif seg == 2:
        label(im, "PIN THÁO RỜI", 470, 1000, C["blue"], t, 50, -3, delay=ss[2] + 0.6)
        label(im, "SẠC & THAY DỄ", 480, 1095, C["green"], t, 46, 3, delay=ss[2] + 1.6)
        if t > ss[2] + 1.2: ev("clk", "click", GT - (t - ss[2]) + 2.3)
    return im

def S5(t, ss):
    im = bg("kraft").copy().convert("RGBA")
    label(im, "LƯU Ý", 360, 300, C["red"], t, 70, -3)
    label(im, "XÀI XONG ĐỔ BỤI", 360, 450, C["blue"], t, 48, 2, delay=0.5)
    label(im, "ĐỌC KỸ HƯỚNG DẪN", 360, 580, C["orange"], t, 48, -3, delay=1.8)
    if t > ss[1]: label(im, "KHÔNG THỔI VÔ MẶT!", 360, 720, C["yellow"], t, 46, 3, delay=ss[1] + 0.8)
    B(im, 180, 1170, 260, t, "happy", arms=(15, 120 if t < ss[1] else 15), face=0.4)
    M(im, 540, 1170, 260, t, "happy" if t > ss[1] else "normal", arms=(15, 140 if t > ss[1] else 15), face=-0.4, hop=hopk(t, ss[1]))
    return im

def S6(t, ss):
    im = living().copy().convert("RGBA")
    sofa(im, 0.0, t, clean_spark=t < ss[1] + 0.5)
    if t < 0.6: ev("shine", "ding", GT - t + 0.2)
    bag = t > ss[1] - 0.2
    B(im, 130, 1190, 220, t, "shock" if ss[1] <= t < ss[2] else "happy", arms=(15, 120 if t > ss[1] else 15), face=0.4)
    M(im, 560, 1190, 220, t, "happy", arms=(15, 60 if bag else wave_arm(t, 110, 20, 5)), face=-0.4, held=snack_bag if bag else None, hop=hopk(t, 0.2) + hopk(t, ss[2] + 0.3))
    label(im, "SẠCH BONG!", 360, 300, C["green"], t, 60, -4, delay=0.4)
    if t > ss[2]: label(im, "CÓ CỚ XÀI MÁY!", 360, 640, C["orange"], t, 52, 3, delay=ss[2] + 0.5)
    return im

def S7(t, ss):
    im = bg("burst_red").copy().convert("RGBA"); d = ImageDraw.Draw(im)
    cart(d, 470, 430, 1.2, t); ev("cash", "kaching", GT - t + 0.3)
    arrow_down(d, 600, 300, t)
    label(im, "BẤM GIỎ HÀNG", 440, 570, C["red"], t, 50, -3, delay=0.3)
    B(im, 200, 1080, 270, t, "happy", arms=(15, 115), face=0.4, held=hold_phone)
    M(im, 540, 1080, 250, t, "happy", arms=(15, wave_arm(t, 100, 25, 6) if t >= ss[1] else 15), face=-0.4, hop=hopk(t, ss[1]))
    if t >= ss[1]: label(im, "GỬI ĐỨA HAY ĂN VẶT", 360, 300, C["yellow"], t, 40, -2, delay=ss[1] + 0.3)
    return im

SC = [S0, S1, S2, S3, S4, S5, S6, S7]
SAME_BG = {1, 3, 6}
run()
