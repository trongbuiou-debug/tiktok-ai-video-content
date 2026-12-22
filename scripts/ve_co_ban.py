"""Khung vẽ cơ bản: màu, chữ, nền, nhãn, đồ vật. engine.py nạp file này, không chạy riêng."""
import os, math, random, json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 720, 1280, 30
SS = 1  # draw scale

# ---------- khung an toàn: chừa chỗ cho giao diện TikTok ----------
# Đo từ ảnh chụp màn hình điện thoại 22/12/2026, quy về khung 720x1280. Điện thoại dài còn xén mỗi bên khoảng 34 điểm.
VUNG_CHE = {"ô tìm kiếm": (34, 0, 686, 134), "cột nút bên phải": (596, 585, 686, 1185), "thẻ sản phẩm, tên kênh, mô tả": (34, 980, 596, 1190), "thanh thông báo": (34, 1190, 686, 1280)}
AN_TOAN = (40, 138, 592, 975)          # mặt nhân vật, sản phẩm, chữ quan trọng phải nằm trong đây
# khung() là tờ giấy vẽ lớn hơn màn hình. Hàm cảnh vẫn vẽ theo tọa độ 720x1280 như cũ, engine thu cả tờ còn TI_LE rồi dồn
# lên trên, sang trái. Nền tự tràn ra phần bị che, nên không có viền trống.
TI_LE, OX, OY = .8, 32, 62
KW, KH = int(W / TI_LE), int(H / TI_LE)
def khung(): return Image.new("RGBA", (KW, KH))
def ra_man(x, y): return (x + OX) * TI_LE, (y + OY) * TI_LE     # tọa độ trong cảnh -> tọa độ trên màn hình
class _VeDich(ImageDraw.ImageDraw):    # bút vẽ tự dời gốc tọa độ khi vẽ lên khung()
    @staticmethod
    def _d(xy):
        xy = list(xy)
        if xy and isinstance(xy[0], (tuple, list)): return [(a + OX, b + OY) for a, b in xy]
        return [v + (OY if k % 2 else OX) for k, v in enumerate(xy)]
for _t in ("line", "polygon", "ellipse", "rectangle", "rounded_rectangle", "arc", "chord", "pieslice", "point"):
    def _boc(goc):
        def ham(self, xy, *a, **k):
            if getattr(self, "_trong", 0): return goc(self, xy, *a, **k)      # Pillow gọi lồng nhau thì chỉ dời một lần
            self._trong = 1
            try: return goc(self, self._d(xy), *a, **k)
            finally: self._trong = 0
        return ham
    setattr(_VeDich, _t, _boc(getattr(ImageDraw.ImageDraw, _t)))
def _chu_dich(self, xy, *a, **k): return ImageDraw.ImageDraw.text(self, (xy[0] + OX, xy[1] + OY), *a, **k)
_VeDich.text = _chu_dich
if not hasattr(ImageDraw, "_goc"): ImageDraw._goc = ImageDraw.Draw
ImageDraw.Draw = lambda im, mode=None: _VeDich(im, mode) if im.size == (KW, KH) else ImageDraw._goc(im, mode)
FONT = os.path.join(GOI, "fonts", "Baloo2.ttf")
FONT2 = os.path.join(GOI, "fonts", "Nunito.ttf")

C = dict(
    ink=(40, 30, 45), skin=(255, 222, 196), hair=(120, 72, 40), pink=(250, 190, 205), pinkd=(230, 150, 175),
    yellow=(255, 214, 64), orange=(255, 140, 40), red=(230, 50, 60), green=(40, 190, 100), blue=(50, 110, 230),
    white=(255, 255, 255), wood=(150, 90, 50), woodd=(110, 62, 32), woodl=(185, 120, 70),
)
_fc = {}
def font(sz, f=FONT):
    k = (sz, f)
    if k not in _fc: 
        _fc[k] = ImageFont.truetype(f, max(1, sz)); _fc[k].set_variation_by_axes([900 if f == FONT2 else 800])
    return _fc[k]

def ease_out_back(x):
    x = max(0, min(1, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def ease(x):
    x = max(0, min(1, x)); return 1 - (1 - x) ** 3

# ---------- backgrounds (cached) ----------
_bg = {}
def bg(kind):
    if kind in _bg: return _bg[kind]
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    rnd = random.Random(kind)
    if kind.startswith("space"):
        cols = {"space_blue": ((15, 25, 90), (40, 70, 190)), "space_red": ((70, 10, 20), (170, 30, 40)),
                "space_green": ((5, 50, 30), (20, 120, 70)), "space_purple": ((35, 15, 80), (110, 60, 190))}[kind]
        for y in range(H):
            pass
        # radial gradient
        g = Image.radial_gradient("L").resize((W * 2, H * 2)).crop((W // 2, H // 2, W // 2 + W, H // 2 + H))
        a = Image.new("RGB", (W, H), cols[1]); b = Image.new("RGB", (W, H), cols[0])
        im = Image.composite(b, a, g); d = ImageDraw.Draw(im)
        for _ in range(90):
            x, y, r = rnd.randrange(W), rnd.randrange(H), rnd.choice([1, 1, 2])
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255))
    elif kind == "grid":
        im.paste((40, 90, 200), (0, 0, W, H))
        for x in range(0, W, 40): d.line((x, 0, x, H), fill=(60, 110, 215), width=2)
        for y in range(0, H, 40): d.line((0, y, W, y), fill=(60, 110, 215), width=2)
    elif kind == "kraft":
        small = Image.new("RGB", (W // 8, H // 8))
        sd = ImageDraw.Draw(small)
        for x in range(W // 8):
            for y in range(H // 8):
                v = rnd.randint(-14, 14); sd.point((x, y), (232 + v, 214 + v, 172 + v))
        im = small.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3))
    elif kind.startswith("burst"):
        cols = {"burst_orange": ((255, 150, 30), (255, 200, 70)), "burst_red": ((210, 40, 60), (245, 90, 100)),
                "burst_blue": ((40, 100, 220), (90, 150, 245))}[kind]
        im.paste(cols[0], (0, 0, W, H))
        cx, cy = W // 2, int(H * 0.42)
        for i in range(24):
            if i % 2: continue
            a0 = i * 2 * math.pi / 24; a1 = (i + 1) * 2 * math.pi / 24
            d.polygon([(cx, cy), (cx + 2000 * math.cos(a0), cy + 2000 * math.sin(a0)), (cx + 2000 * math.cos(a1), cy + 2000 * math.sin(a1))], fill=cols[1])
        glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse((cx - 260, cy - 260, cx + 260, cy + 260), fill=170)
        glow = glow.filter(ImageFilter.GaussianBlur(90))
        im = Image.composite(Image.new("RGB", (W, H), (255, 250, 220)), im, glow)
    elif kind in ("room", "room_bright"):
        top = (255, 226, 170) if kind == "room" else (255, 236, 190)
        for y in range(H):
            t = y / H
            d.line((0, y, W, y), fill=(int(top[0] - 20 * t), int(top[1] - 40 * t), int(top[2] - 50 * t)))
        d.rectangle((0, 900, W, H), fill=(170, 105, 70)); d.line((0, 900, W, 900), fill=C["ink"], width=5)
        # couplets
        for x in (60, 600):
            d.rounded_rectangle((x, 140, x + 60, 560), 8, fill=C["red"], outline=C["ink"], width=4)
            for k in range(5):
                cx0, cy0 = x + 30, 190 + k * 78
                d.polygon([(cx0, cy0 - 18), (cx0 + 18, cy0), (cx0, cy0 + 18), (cx0 - 18, cy0)], fill=C["yellow"])
        # window
        d.rounded_rectangle((250, 150, 470, 380), 14, fill=(170, 220, 250), outline=C["ink"], width=5)
        d.line((360, 150, 360, 380), fill=C["ink"], width=5); d.line((250, 265, 470, 265), fill=C["ink"], width=5)
        # mai vase
        d.polygon([(520, 900), (545, 760), (625, 760), (650, 900)], fill=(60, 120, 200), outline=C["ink"])
        br = [(585, 760, 540, 620), (540, 620, 500, 520), (585, 760, 640, 600), (640, 600, 690, 500), (540, 620, 600, 560)]
        for b in br: d.line(b, fill=C["woodd"], width=7)
        for _ in range(28):
            bx, by, ex, ey = rnd.choice(br); t = rnd.random(); x = bx + (ex - bx) * t + rnd.randint(-14, 14); y = by + (ey - by) * t + rnd.randint(-14, 14)
            d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=C["yellow"], outline=(230, 150, 20), width=2)
    _bg[kind] = im
    return im

# ---------- drawing primitives ----------
def label(im, text, cx, cy, col, t, size=46, rot=-3, txtcol=None, delay=0):
    k = ease_out_back((t - delay) / 0.35)
    if k <= 0.01: return
    if im.size == (KW, KH): cy = max(cy, 356)      # chừa chỗ cho phụ đề hai dòng
    f = font(size)
    tw = f.getbbox(text)[2]; th = size
    pad = 22
    w, h = tw + pad * 2, int(th * 1.35)
    s = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.rounded_rectangle((8, 12, w + 8, h + 12), 18, fill=(30, 20, 40, 255))
    d.rounded_rectangle((4, 4, w + 4, h + 4), 18, fill=col, outline=C["ink"], width=5)
    tc = txtcol or ((40, 30, 45) if col in (C["yellow"], C["white"]) else (255, 255, 255))
    d.text((w / 2 + 4, h / 2 + 4), text, font=f, fill=tc, anchor="mm")
    s = s.rotate(rot, expand=True, resample=Image.BICUBIC)
    nw, nh = max(1, int(s.width * k)), max(1, int(s.height * k))
    s = s.resize((nw, nh), Image.BICUBIC)
    dan(im, s, int(cx - nw / 2), int(cy - nh / 2))

def small_caption(im, text, cx, cy, t, delay=0):
    if t < delay: return
    f = font(26 if im.size == (KW, KH) else 22, FONT2); tw = f.getbbox(text)[2]
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((cx - tw / 2 - 12, cy - 18, cx + tw / 2 + 12, cy + 18), 8, fill=(20, 20, 30, 230), outline=(255, 255, 255), width=2)
    d.text((cx, cy), text, font=f, fill=(255, 255, 255), anchor="mm")

def eyes(d, x, y, s, mood):
    for dx in (-0.38, 0.38):
        ex = x + dx * s
        if mood == "happy":
            d.arc((ex - 0.16 * s, y - 0.12 * s, ex + 0.16 * s, y + 0.14 * s), 200, 340, fill=C["ink"], width=max(3, int(s * 0.05)))
        else:
            r = 0.17 * s if mood == "shock" else 0.14 * s
            d.ellipse((ex - r * 0.8, y - r, ex + r * 0.8, y + r), fill=C["white"], outline=C["ink"], width=3)
            pr = r * 0.55
            d.ellipse((ex - pr * 0.8, y - pr + r * 0.2, ex + pr * 0.8, y + pr + r * 0.2), fill=(90, 50, 30))
            d.ellipse((ex - pr * 0.3, y - pr * 0.2, ex + pr * 0.1, y + pr * 0.2), fill=C["white"])

def mouth(d, x, y, s, mood):
    if mood == "happy":
        d.chord((x - 0.25 * s, y - 0.15 * s, x + 0.25 * s, y + 0.25 * s), 0, 180, fill=(200, 60, 70), outline=C["ink"], width=3)
    elif mood == "shock":
        d.ellipse((x - 0.1 * s, y - 0.06 * s, x + 0.1 * s, y + 0.2 * s), fill=(150, 40, 50), outline=C["ink"], width=3)
    elif mood == "angry":
        d.arc((x - 0.18 * s, y, x + 0.18 * s, y + 0.25 * s), 200, 340, fill=C["ink"], width=4)
    else:
        d.arc((x - 0.15 * s, y - 0.08 * s, x + 0.15 * s, y + 0.12 * s), 20, 160, fill=C["ink"], width=4)

def girl(im, x, y, s, mood="happy", t=0, arm=None):
    """x,y = head center; s = head radius"""
    d = ImageDraw.Draw(im)
    bob = math.sin(t * 6) * s * 0.03
    y = y + bob
    # back hair
    d.rounded_rectangle((x - 1.1 * s, y - 0.9 * s, x + 1.1 * s, y + 2.1 * s), int(s * 0.9), fill=C["hair"], outline=C["ink"], width=4)
    # body
    d.rounded_rectangle((x - 1.25 * s, y + 1.15 * s, x + 1.25 * s, y + 4.2 * s), int(s * 0.7), fill=C["pink"], outline=C["ink"], width=4)
    d.arc((x - 0.4 * s, y + 0.95 * s, x + 0.4 * s, y + 1.55 * s), 0, 180, fill=C["pinkd"], width=6)
    # neck + head
    d.rectangle((x - 0.25 * s, y + 0.7 * s, x + 0.25 * s, y + 1.2 * s), fill=C["skin"])
    d.ellipse((x - s, y - s, x + s, y + s), fill=C["skin"], outline=C["ink"], width=4)
    # bangs
    d.chord((x - 1.05 * s, y - 1.1 * s, x + 1.05 * s, y + 0.3 * s), 180, 360, fill=C["hair"], outline=C["ink"], width=4)
    d.rounded_rectangle((x + 0.25 * s, y - 0.75 * s, x + 0.7 * s, y - 0.6 * s), 6, fill=C["yellow"], outline=C["ink"], width=3)
    # cheeks
    for dx in (-0.6, 0.6):
        d.ellipse((x + dx * s - 0.15 * s, y + 0.25 * s, x + dx * s + 0.15 * s, y + 0.4 * s), fill=(255, 170, 170))
    eyes(d, x, y + 0.05 * s, s, mood); mouth(d, x, y + 0.5 * s, s, mood)
    if mood == "angry":
        for dx in (-1, 1): d.line((x + dx * 0.55 * s, y - 0.3 * s, x + dx * 0.2 * s, y - 0.18 * s), fill=C["ink"], width=5)
    if mood == "worry":
        d.ellipse((x + 0.85 * s, y - 0.4 * s, x + 1.05 * s, y - 0.1 * s), fill=(120, 190, 255))
    if arm:
        ax, ay = arm
        d.line((x + 1.0 * s, y + 1.8 * s, ax, ay), fill=C["pinkd"], width=int(s * 0.32))
        d.ellipse((ax - 0.22 * s, ay - 0.22 * s, ax + 0.22 * s, ay + 0.22 * s), fill=C["skin"], outline=C["ink"], width=3)

def mom(im, x, y, s, mood="angry", t=0):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - 1.3 * s, y + 1.1 * s, x + 1.3 * s, y + 4.2 * s), int(s * 0.7), fill=(200, 40, 50), outline=C["ink"], width=4)
    d.ellipse((x - 0.45 * s, y - 1.55 * s, x + 0.45 * s, y - 0.7 * s), fill=(50, 35, 30), outline=C["ink"], width=4)  # bun
    d.ellipse((x - s, y - s, x + s, y + s), fill=C["skin"], outline=C["ink"], width=4)
    d.chord((x - 1.05 * s, y - 1.1 * s, x + 1.05 * s, y + 0.1 * s), 180, 360, fill=(50, 35, 30), outline=C["ink"], width=4)
    eyes(d, x, y + 0.05 * s, s, "happy" if mood == "happy" else "normal"); mouth(d, x, y + 0.5 * s, s, mood)
    if mood == "angry":
        for dx in (-1, 1): d.line((x + dx * 0.6 * s, y - 0.32 * s, x + dx * 0.15 * s, y - 0.15 * s), fill=C["ink"], width=6)

def boy(im, x, y, s, mood="shock", t=0):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - 1.2 * s, y + 1.1 * s, x + 1.2 * s, y + 4.2 * s), int(s * 0.7), fill=(245, 245, 245), outline=C["ink"], width=4)
    d.ellipse((x - s, y - s, x + s, y + s), fill=C["skin"], outline=C["ink"], width=4)
    pts = [(x - 1.05 * s, y - 0.1 * s)] + [(x - 1.0 * s + i * 0.25 * s, y - 1.25 * s + (0.25 * s if i % 2 else 0)) for i in range(9)] + [(x + 1.05 * s, y - 0.1 * s), (x, y - 0.55 * s)]
    d.polygon(pts, fill=(30, 25, 30), outline=C["ink"])
    eyes(d, x, y + 0.1 * s, s, mood); mouth(d, x, y + 0.55 * s, s, mood)

def table(im, cx, cy, w, state="dull", t=0, shine=0):
    d = ImageDraw.Draw(im)
    top = {"dull": (150, 95, 60), "shiny": (165, 85, 40)}.get(state, (150, 95, 60))
    d.rectangle((cx - w / 2 + 30, cy + 40, cx - w / 2 + 60, cy + 230), fill=C["woodd"], outline=C["ink"], width=4)
    d.rectangle((cx + w / 2 - 60, cy + 40, cx + w / 2 - 30, cy + 230), fill=C["woodd"], outline=C["ink"], width=4)
    d.rounded_rectangle((cx - w / 2, cy - 40, cx + w / 2, cy + 45), 14, fill=top, outline=C["ink"], width=5)
    for k in range(4):
        yy = cy - 25 + k * 18
        d.arc((cx - w / 2 + 40 + k * 30, yy - 8, cx + w / 2 - 80 + k * 10, yy + 12), 190, 350, fill=C["woodd"], width=3)
    if state == "stain":
        rnd = random.Random(3)
        for _ in range(9):
            x = cx + rnd.randint(-int(w / 2) + 40, int(w / 2) - 60); y = cy + rnd.randint(-28, 22); r = rnd.randint(18, 40)
            d.ellipse((x - r, y - r * 0.45, x + r, y + r * 0.45), fill=(235, 230, 220))
    if state == "shiny":
        d.polygon([(cx - w / 2 + 50, cy - 30), (cx - w / 2 + 110, cy - 30), (cx - w / 2 + 60, cy + 35), (cx - w / 2 + 0 + 20, cy + 35)], fill=(215, 150, 100))
        for i in range(3):
            ph = (t * 2 + i * 0.33) % 1
            sx = cx - w / 2 + 120 + i * 180; sy = cy - 60 - ph * 30; r = 18 * math.sin(ph * math.pi)
            sparkle(d, sx, sy, r)

def sparkle(d, x, y, r, col=(255, 255, 255)):
    if r <= 1: return
    d.polygon([(x, y - r), (x + r * 0.25, y - r * 0.25), (x + r, y), (x + r * 0.25, y + r * 0.25), (x, y + r), (x - r * 0.25, y + r * 0.25), (x - r, y), (x - r * 0.25, y - r * 0.25)], fill=col, outline=C["ink"])

def face(d, x, y, s, mood="happy"):
    for dx in (-0.3, 0.3):
        d.ellipse((x + dx * s - 0.1 * s, y - 0.12 * s, x + dx * s + 0.1 * s, y + 0.12 * s), fill=C["white"], outline=C["ink"], width=2)
        d.ellipse((x + dx * s - 0.05 * s, y - 0.04 * s, x + dx * s + 0.05 * s, y + 0.08 * s), fill=C["ink"])
    if mood == "happy": d.arc((x - 0.2 * s, y + 0.05 * s, x + 0.2 * s, y + 0.35 * s), 20, 160, fill=C["ink"], width=3)
    elif mood == "sly": d.arc((x - 0.25 * s, y + 0.1 * s, x + 0.15 * s, y + 0.3 * s), 0, 150, fill=C["ink"], width=3)
    else: d.arc((x - 0.15 * s, y + 0.2 * s, x + 0.15 * s, y + 0.4 * s), 200, 340, fill=C["ink"], width=3)

def bottle(im, cx, cy, s=1.0, t=0, logo=True):
    d = ImageDraw.Draw(im)
    w, h = 170 * s, 330 * s
    d.rounded_rectangle((cx - 28 * s, cy - h / 2 - 70 * s, cx + 28 * s, cy - h / 2 + 10 * s), 8, fill=(240, 240, 240), outline=C["ink"], width=4)
    d.rounded_rectangle((cx - 40 * s, cy - h / 2 - 95 * s, cx + 40 * s, cy - h / 2 - 60 * s), 8, fill=(255, 140, 30), outline=C["ink"], width=4)
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(40 * s), fill=(230, 150, 40), outline=C["ink"], width=5)
    d.rounded_rectangle((cx - w / 2 + 14 * s, cy - h / 2 + 60 * s, cx + w / 2 - 14 * s, cy + h / 2 - 40 * s), 14, fill=(255, 248, 230), outline=C["ink"], width=3)
    if logo:
        d.text((cx, cy - h / 2 + 100 * s), "LOXUS", font=font(int(38 * s)), fill=(150, 60, 20), anchor="mm")
        d.text((cx, cy - h / 2 + 145 * s), "SÁP ONG", font=font(int(24 * s), FONT2), fill=C["ink"], anchor="mm")
        d.text((cx, cy - h / 2 + 175 * s), "LAU GỖ", font=font(int(24 * s), FONT2), fill=C["ink"], anchor="mm")
        orange_slice(d, cx, cy + 50 * s, 32 * s)
        d.text((cx, cy + h / 2 - 60 * s), "250ml", font=font(int(22 * s), FONT2), fill=C["ink"], anchor="mm")

def orange_slice(d, x, y, r):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 150, 30), outline=C["ink"], width=3)
    d.ellipse((x - r * 0.8, y - r * 0.8, x + r * 0.8, y + r * 0.8), fill=(255, 200, 80))
    for k in range(8):
        a = k * math.pi / 4; d.line((x, y, x + r * 0.8 * math.cos(a), y + r * 0.8 * math.sin(a)), fill=(255, 150, 30), width=3)

def drop(d, x, y, s, mood="sly"):
    d.polygon([(x, y - 1.3 * s), (x - 0.75 * s, y), (x + 0.75 * s, y)], fill=(110, 190, 255))
    d.ellipse((x - 0.8 * s, y - 0.6 * s, x + 0.8 * s, y + 0.9 * s), fill=(110, 190, 255), outline=C["ink"], width=3)
    face(d, x, y + 0.1 * s, s, mood)

def soap(d, x, y, s=1.0, mood="sly"):
    d.rounded_rectangle((x - 55 * s, y - 120 * s, x + 55 * s, y + 120 * s), int(30 * s), fill=(80, 200, 120), outline=C["ink"], width=4)
    d.rectangle((x - 18 * s, y - 165 * s, x + 18 * s, y - 120 * s), fill=(240, 240, 240), outline=C["ink"], width=3)
    face(d, x, y - 20 * s, 90 * s, mood)

def cloth(d, x, y, s=1.0, mood="sad"):
    d.rounded_rectangle((x - 80 * s, y - 60 * s, x + 80 * s, y + 60 * s), 20, fill=(120, 180, 240), outline=C["ink"], width=4)
    for k in range(3): d.line((x - 70 * s, y - 30 * s + k * 30 * s, x + 70 * s, y - 30 * s + k * 30 * s), fill=(90, 150, 220), width=3)
    face(d, x, y, 110 * s, mood)

def phone(im, x, y, s=1.0):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - 80 * s, y - 150 * s, x + 80 * s, y + 150 * s), 18, fill=(30, 30, 40), outline=C["ink"], width=4)
    d.rectangle((x - 66 * s, y - 130 * s, x + 66 * s, y + 130 * s), fill=C["white"])
    bottle(im, x, y - 40 * s, 0.28 * s, logo=False)
    d.rectangle((x - 50 * s, y + 40 * s, x + 40 * s, y + 52 * s), fill=(200, 200, 200))
    d.rectangle((x - 50 * s, y + 62 * s, x, y + 72 * s), fill=C["red"])
    d.rectangle((x - 60 * s, y + 90 * s, x + 60 * s, y + 122 * s), fill=C["red"])
    d.text((x, y + 106 * s), "MUA NGAY", font=font(int(24 * s)), fill=C["white"], anchor="mm")

def cart(d, x, y, s=1.0, t=0):
    yy = y + math.sin(t * 8) * 6
    d.line((x - 90 * s, yy - 60 * s, x - 60 * s, yy - 60 * s, x - 30 * s, yy + 30 * s, x + 70 * s, yy + 30 * s), fill=C["red"], width=int(14 * s), joint="curve")
    d.polygon([(x - 50 * s, yy - 40 * s), (x + 95 * s, yy - 40 * s), (x + 75 * s, yy + 15 * s), (x - 35 * s, yy + 15 * s)], fill=C["red"])
    for dx in (-20, 55): d.ellipse((x + dx * s - 14 * s, yy + 45 * s, x + dx * s + 14 * s, yy + 73 * s), fill=C["red"])

def arrow_down(d, x, y, t):
    yy = y + math.sin(t * 9) * 12
    d.polygon([(x - 18, yy - 40), (x + 18, yy - 40), (x + 18, yy), (x + 38, yy), (x, yy + 40), (x - 38, yy), (x - 18, yy)], fill=C["yellow"], outline=C["ink"])

def duster(d, x, y, ang):
    ex, ey = x + 220 * math.cos(ang), y + 220 * math.sin(ang)
    d.line((x, y, ex, ey), fill=C["woodd"], width=12)
    for k in range(9):
        a = ang + (k - 4) * 0.22
        d.ellipse((ex + 40 * math.cos(a) - 30, ey + 40 * math.sin(a) - 30, ex + 40 * math.cos(a) + 30, ey + 40 * math.sin(a) + 30), fill=(70, 60, 80), outline=C["ink"], width=2)

def switch(d, x, y, on, text):
    d.rounded_rectangle((x, y, x + 470, y + 80), 16, fill=C["white"], outline=C["ink"], width=4)
    d.text((x + 24, y + 40), text, font=font(36), fill=C["ink"], anchor="lm")
    col = C["green"] if on else (190, 190, 190)
    d.rounded_rectangle((x + 370, y + 18, x + 450, y + 62), 22, fill=col, outline=C["ink"], width=3)
    kx = x + 428 if on else x + 392
    d.ellipse((kx - 18, y + 22, kx + 18, y + 58), fill=C["white"], outline=C["ink"], width=3)

def fibers(d, cx, cy, t, swell):
    for i in range(5):
        x = cx - 240 + i * 120
        w = 40 + 26 * swell
        d.rounded_rectangle((x - w, cy - 260, x + w, cy + 260), int(w), fill=(205, 140, 85), outline=C["ink"], width=4)
        d.rounded_rectangle((x - w * 0.45, cy - 240, x + w * 0.45, cy + 240), int(w * 0.45), fill=(170, 105, 60))

def ricepaper(d, x, y, state, t):
    if state == "wet":
        d.ellipse((x - 120, y - 70, x + 120, y + 70), fill=(250, 245, 230), outline=C["ink"], width=4)
        for k in range(5): drop_small(d, x - 80 + k * 40, y - 100 - ((t * 120 + k * 30) % 60))
    else:
        d.polygon([(x - 130, y - 20), (x - 60, y - 75), (x + 40, y - 40), (x + 130, y - 90), (x + 110, y + 30), (x + 10, y + 70), (x - 90, y + 50)], fill=(240, 225, 190), outline=C["ink"])

def drop_small(d, x, y):
    d.ellipse((x - 9, y - 9, x + 9, y + 12), fill=(110, 190, 255), outline=C["ink"], width=2)

def source_card(im, t, delay=0):
    k = ease((t - delay) / 0.4)
    if k <= 0: return
    d = ImageDraw.Draw(im)
    y0 = 150 + (1 - k) * 60
    d.rounded_rectangle((70, y0, 650, y0 + 230), 20, fill=C["white"], outline=C["ink"], width=5)
    d.rounded_rectangle((70, y0, 650, y0 + 70), 20, fill=C["blue"], outline=C["ink"], width=5)
    d.rectangle((75, y0 + 50, 645, y0 + 66), fill=C["blue"])
    d.text((360, y0 + 36), "USDA FOREST PRODUCTS LAB", font=font(34), fill=C["white"], anchor="mm")
    d.text((360, y0 + 120), "Wood Handbook:", font=font(34, FONT2), fill=C["ink"], anchor="mm")
    d.text((360, y0 + 170), "gỗ hút ẩm thì trương, khô thì co", font=font(32, FONT2), fill=C["ink"], anchor="mm")

def flash(im, k):
    if k <= 0: return im
    return Image.blend(im, Image.new("RGBA", im.size, (255, 255, 255, 255)), min(1, k))

