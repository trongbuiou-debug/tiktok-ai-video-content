"""Style D (chosen): round squat chubby bears, animatable. Drop-in replacement for bears.bear()."""
import cairosvg, io, math
from functools import lru_cache
from PIL import Image

INK = "#4E3229"
FUR = {"B": ("#FFFFFF", "#EFE6DD", "#FFFDF9", "#FFC7D1"), "M": ("#C98F62", "#A6704A", "#E2B086", "#EBC09A"),
       "A": ("#E9C9A6", "#C79F78", "#F8E3CB", "#F6B9A8")}  # A: má (nhân vật phụ)
BODY = "M200 440 C104 440 62 410 60 344 C58 300 66 270 70 236 C78 150 132 116 200 116 C268 116 322 150 330 236 C334 270 342 300 340 344 C338 410 296 440 200 440 Z"
PIV = {-1: (96, 318), 1: (304, 318)}
ARM_L = 58

def arm_geom(sx, ang):
    a = math.radians(ang)
    px, py = PIV[sx]
    dx, dy = sx * math.sin(a), math.cos(a)
    return (px + dx * 30, py + dy * 30), (px + dx * ARM_L, py + dy * ARM_L), -sx * ang

def _mat(o, x, sx, fy, mood, blink, lx, ly):
    """Mắt theo tâm trạng. lx, ly: hướng nhìn từ -2 đến 2."""
    L = f'stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    if blink: o.append(f'<path d="M{x-11} {fy} L{x+11} {fy}" {L}/>')
    elif mood == "happy": o.append(f'<path d="M{x-13} {fy+3} Q{x} {fy-12} {x+13} {fy+3}" fill="none" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/>')
    elif mood == "laugh": o.append(f'<path d="M{x-sx*11} {fy-10} L{x+sx*9} {fy} L{x-sx*11} {fy+10}" {L}/>' if sx < 0 else f'<path d="M{x+11} {fy-10} L{x-9} {fy} L{x+11} {fy+10}" {L}/>')
    elif mood == "dizzy": o.append(f'<path d="M{x} {fy} q5 -5 7 2 q-1 9 -10 7 q-10 -5 -5 -16 q9 -9 19 0" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    elif mood == "love": o.append(f'<path d="M{x} {fy-18} l5 12 13 1 -10 8 3 13 -11 -7 -11 7 3 -13 -10 -8 13 -1 Z" fill="#FFD640" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>')
    elif mood == "panic":
        o.append(f'<circle cx="{x}" cy="{fy}" r="19" fill="#fff" stroke="{INK}" stroke-width="4.5"/><circle cx="{x+lx*4}" cy="{fy+ly*4}" r="6" fill="#2E1E1A"/>')
    else:
        r = 11 * (1.3 if mood == "shock" else 1); X, Y = x + lx * 3, fy + ly * 3
        o.append(f'<ellipse cx="{X}" cy="{Y}" rx="{r*.85}" ry="{r}" fill="#2E1E1A"/><circle cx="{X-r*.3}" cy="{Y-r*.42}" r="{r*.34}" fill="#fff"/><circle cx="{X+r*.3}" cy="{Y+r*.35}" r="{r*.14}" fill="#fff"/>')
        if mood == "smug": o.append(f'<path d="M{x-15} {fy-14} h30 v12 h-30 Z" fill="url(#g)"/><path d="M{x-14} {fy-2} L{x+14} {fy-2}" {L}/>')
        if mood == "cry": o.append(f'<path d="M{x-7} {fy+10} Q{x-12} {fy+44} {x-4} {fy+62} L{x+6} {fy+62} Q{x+10} {fy+40} {x+7} {fy+10} Z" fill="#9FD4FF" stroke="#5FA8E0" stroke-width="2.5"/>')
    if mood in ("angry", "brave"): o.append(f'<path d="M{x+sx*14} {fy-27} L{x-sx*10} {fy-17}" {L}/>')
    if mood in ("panic", "cry"): o.append(f'<path d="M{x-sx*8} {fy-34} L{x+sx*14} {fy-26}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')

def _them(o, acc, fy):
    """Đồ gắn trên mặt: 'vun' vụn bánh, 'kinh' kính đen, 'phong' phồng má."""
    if "vun" in acc:
        for k, (x, y) in enumerate(((150, 222), (178, 206), (214, 214), (246, 226), (132, 262), (268, 262), (196, 236), (226, 300), (166, 310), (120, 300), (284, 292), (204, 330))):
            o.append(f'<path d="M{x-9} {y+4} L{x-2} {y-8} L{x+10} {y-2} L{x+5} {y+8} Z" transform="rotate({k*47} {x} {y})" fill="#F0D28C" stroke="#A87A32" stroke-width="2.5" stroke-linejoin="round"/>')
    if "kinh" in acc:
        o.append(f'<path d="M118 {fy-18} H190 L184 {fy+12} Q154 {fy+24} 126 {fy+10} Z M210 {fy-18} H282 L274 {fy+10} Q246 {fy+24} 216 {fy+12} Z" fill="#1D1B26" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M188 {fy-13} H212" stroke="{INK}" stroke-width="7"/><path d="M134 {fy-10} L146 {fy+8} M226 {fy-10} L238 {fy+8}" stroke="#fff" stroke-width="5" opacity=".75" stroke-linecap="round"/>')

def _ma(o):
    """Tóc uốn và khăn rằn của má."""
    for x, y, r in ((128, 150, 27), (272, 150, 27), (146, 122, 30), (254, 122, 30), (176, 104, 32), (224, 104, 32), (200, 128, 34), (166, 146, 24), (234, 146, 24)):
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4A3440" stroke="#2E1E28" stroke-width="4"/>')
    for x, y in ((146, 122), (254, 122), (176, 104), (224, 104), (200, 130)): o.append(f'<path d="M{x-10} {y+3} q4 -15 16 -9" stroke="#7D5C6C" stroke-width="4" fill="none" stroke-linecap="round"/>')
    o.append('<path d="M84 332 Q200 380 316 332 L318 352 Q200 404 82 352 Z M228 366 L262 424 L236 430 L212 372 Z" fill="#F7F3EC" stroke="#2E1E28" stroke-width="4" stroke-linejoin="round"/>')
    o.append('<path d="M90 343 Q200 392 312 343 M222 370 L250 427" stroke="#2E1E28" stroke-width="5" fill="none" stroke-dasharray="8 7"/>')

def svg(who, mood, mouth, aL, aR, blink, lx=0, ly=0, turn=0, step=0, acc=()):
    fur, shade, light, inner = FUR[who]
    o = [f'''<defs><radialGradient id="g" cx="42%" cy="30%" r="75%"><stop offset="0%" stop-color="{light}"/><stop offset="65%" stop-color="{fur}"/><stop offset="100%" stop-color="{shade}"/></radialGradient>
<radialGradient id="ck" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="{'#FF8FA6' if who=='B' else '#F08A5C'}" stop-opacity=".9"/><stop offset="100%" stop-color="{'#FF8FA6' if who=='B' else '#F08A5C'}" stop-opacity="0"/></radialGradient>
<linearGradient id="hat" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#74D196"/><stop offset="100%" stop-color="#3D9C60"/></linearGradient></defs>''']
    S = f'fill="url(#g)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"'
    for x in (112, 288):
        o.append(f'<circle cx="{x}" cy="150" r="32" {S}/><circle cx="{x}" cy="152" r="16" fill="{inner}"/>')
    for x, up in ((150, max(0, step) * 9), (250, max(0, -step) * 9)):
        o.append(f'<ellipse cx="{x}" cy="{434-up}" rx="38" ry="20" {S}/><ellipse cx="{x}" cy="{438-up}" rx="14" ry="8" fill="{inner}" opacity=".8"/>')
    o.append(f'<path d="{BODY}" {S}/>')
    o.append(f'<ellipse cx="200" cy="378" rx="70" ry="48" fill="{"#F6EEE6" if who=="B" else "#E8C2A0"}" opacity=".85"/>')
    if who == "A": _ma(o)
    for sx, ang in ((-1, aL), (1, aR)):
        (cx, cy), _, rot = arm_geom(sx, ang)
        o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="22" ry="32" transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})" {S}/>')
    fy, ex = 268, 46
    o.append(f'<g transform="translate({turn*9} 0)">')   # quay mặt: dời cả nhóm mắt mũi miệng
    for sx in (-1, 1):
        x = 200 + sx * ex
        _mat(o, x, sx, fy, mood, blink, lx, ly)
        if mood == "worry":
            o.append(f'<path d="M{x-12} {fy-22+sx*0} L{x+12} {fy-26-sx*4}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
        kr = 1.35 if "phong" in acc else 1
        o.append(f'<ellipse cx="{200+sx*(ex+34)}" cy="{fy+28}" rx="{30*kr}" ry="{18*kr}" fill="url(#ck)"/>')
        if who == "M":
            for dx, dy in ((-10, 0), (0, 7), (10, 0)): o.append(f'<circle cx="{200+sx*(ex+34)+dx}" cy="{fy+26+dy}" r="2.4" fill="#93522C"/>')
    o.append(f'<ellipse cx="200" cy="{fy+12}" rx="7" ry="5" fill="{INK}"/>')
    my = fy + 24
    if "phong" in acc:
        o.append(f'<circle cx="200" cy="{my+8}" r="{5 if mouth == 0 else 9}" fill="#B84A5A" stroke="{INK}" stroke-width="3.5"/>')
    elif mood in ("panic", "cry", "dizzy"):   # miệng méo, mở to theo tiếng
        h = 9 + mouth * 5
        o.append(f'<path d="M184 {my+h} Q186 {my-3} 200 {my-3} Q214 {my-3} 216 {my+h} Q208 {my+h-6} 200 {my+h} Q192 {my+h+5} 184 {my+h} Z" fill="#B84A5A" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>')
    elif mood == "laugh":
        o.append(f'<path d="M180 {my-2} Q200 {my+40+mouth*5} 220 {my-2} Q200 {my+4} 180 {my-2} Z" fill="#B84A5A" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/><ellipse cx="200" cy="{my+15}" rx="9" ry="5" fill="#F28A9A"/>')
    elif mouth > 0:
        h = 8 + mouth * 8
        o.append(f'<path d="M188 {my} Q200 {my+h*2} 212 {my} Q200 {my+4} 188 {my} Z" fill="#B84A5A" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/><ellipse cx="200" cy="{my+h*0.9}" rx="5.5" ry="{2+mouth}" fill="#F28A9A"/>')
    elif mood == "shock":
        o.append(f'<ellipse cx="200" cy="{my+8}" rx="8" ry="10" fill="#B84A5A" stroke="{INK}" stroke-width="3.5"/>')
    elif mood in ("smug", "brave"):
        o.append(f'<path d="M188 {my+4} Q204 {my+11} 214 {my-3}" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>')
    elif mood in ("worry", "angry"):
        o.append(f'<path d="M190 {my+8} Q200 {my} 210 {my+8}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    else:
        o.append(f'<path d="M188 {my} Q194 {my+8} 200 {my} Q206 {my+8} 212 {my}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    _them(o, acc, fy)
    o.append('</g>')
    if mood in ("worry", "panic"):
        o.append(f'<path d="M318 214 Q330 236 318 244 Q306 236 318 214 Z" fill="#9FD4FF" stroke="{INK}" stroke-width="3"/>')
    if who == "B":
        bx, by = 292, 170
        o.append(f'<g stroke="#A8303F" stroke-width="4" stroke-linejoin="round"><path d="M{bx} {by} C{bx-52} {by-46} {bx-58} {by+34} {bx} {by} Z" fill="#EF4F62"/><path d="M{bx} {by} C{bx+52} {by-46} {bx+58} {by+34} {bx} {by} Z" fill="#EF4F62"/><circle cx="{bx}" cy="{by}" r="11" fill="#FF7584"/></g><path d="M{bx-38} {by-14} Q{bx-28} {by-24} {bx-16} {by-12}" stroke="#FFC0C8" stroke-width="3" fill="none" stroke-linecap="round"/>')
    elif who == "M":
        top = 122
        o.append(f'<path d="M122 {top+70} C122 {top-14} 278 {top-14} 278 {top+70} Z" fill="url(#hat)" stroke="#2C6E45" stroke-width="5" stroke-linejoin="round"/>')
        for k in range(5): x = 146 + k * 27; o.append(f'<path d="M{x} {top+20} Q{x+4} {top+44} {x} {top+62}" stroke="#2F8A55" stroke-width="3" fill="none" opacity=".6"/>')
        o.append(f'<rect x="114" y="{top+56}" width="172" height="26" rx="13" fill="#3E9E62" stroke="#2C6E45" stroke-width="5"/><circle cx="200" cy="{top-2}" r="18" fill="#FFF8EE" stroke="#2C6E45" stroke-width="5"/>')
    return "\n".join(o)

VW, VH = 420, 470  # viewBox (x from -10)


@lru_cache(maxsize=350)
def sprite(who, mood, mouth, aL, aR, blink, h, lx=0, ly=0, turn=0, step=0, acc=()):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{VW}" height="{VH}" viewBox="-10 0 {VW} {VH}">{svg(who, mood, mouth, aL, aR, blink, lx, ly, turn, step, acc)}</svg>'
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_height=h))).convert("RGBA")

def bear(im, who, x, y, size, t=0.0, mood="happy", talk=0.0, arms=(12, 12), face=0.0, hop=0.0, held=None,
         rot=0.0, sq=0.0, look=(0, 0), turn=0, step=0, acc=()):
    """Vẽ một gấu. x, y là chỗ đặt chân; size gần bằng chiều cao.
    mood: happy normal shock worry angry brave smug laugh love dizzy panic cry
    rot: nghiêng cả thân (độ, dương là ngả sang phải). sq: co giãn (dương là kéo cao, âm là bẹp xuống).
    look: hướng mắt (-2..2). turn: quay mặt (-3..3). step: -1, 0, 1 chân bước. acc: ('vun','kinh','phong')."""
    h = int(size * 1.25 * VH / 355)
    mouth = 0 if talk < 0.1 else (1 if talk < 0.4 else (2 if talk < 0.7 else 3))
    aL = int(round(max(-10, min(150, arms[0])) / 4) * 4); aR = int(round(max(-10, min(150, arms[1])) / 4) * 4)
    blink = (t % 3.7) < 0.12 and mood not in ("happy", "laugh", "love", "dizzy")
    spr = sprite(who, mood, mouth, aL, aR, blink, h, int(round(look[0])), int(round(look[1])), int(round(turn)), step, tuple(acc))
    breathe = math.sin(t * 2.4 + (0 if who == "B" else 1.3))
    sy = (1 + 0.018 * breathe + 0.03 * talk * math.sin(t * 20)) * (1 + sq)
    sx = 1 / math.sqrt(sy) if abs(sq) < 0.01 else 1 / sy ** 0.8
    w2, h2 = max(1, int(spr.width * sx)), max(1, int(spr.height * sy))
    spr2 = spr.resize((w2, h2), Image.BILINEAR)
    ang = -face * -4 + rot        # face giữ nghĩa cũ: nghiêng nhẹ
    lift = hop * size * 0.22
    fy = h2 * (454 / VH)          # chân trong ảnh
    pad = 0
    if abs(ang) > 0.3:
        pad = int(h2 * 0.35)
        big = Image.new("RGBA", (w2 + 2 * pad, h2 + 2 * pad), (0, 0, 0, 0)); big.paste(spr2, (pad, pad))
        spr2 = big.rotate(-ang, resample=Image.BICUBIC, center=(pad + w2 / 2, pad + fy))
    ox, oy = x - w2 / 2, y - fy - lift
    dan(im, spr2, int(ox - pad), int(oy - pad))
    a = math.radians(ang); hands = []
    for s_, g in ((-1, aL), (1, aR)):
        _, (hx, hy), _ = arm_geom(s_, g)
        dx, dy = (hx + 10) * w2 / VW - w2 / 2, hy * h2 / VH - fy
        hands.append((int(x + dx * math.cos(a) - dy * math.sin(a)), int(y - lift + dx * math.sin(a) + dy * math.cos(a))))
    if held:
        from PIL import ImageDraw
        held(ImageDraw.Draw(im), hands[1][0], hands[1][1], size / 300)
    return hands

def dan(im, spr, x, y):
    """Dán ảnh trong suốt, cho phép tràn ra ngoài khung."""
    if im.size == (900, 1600): x, y = x + 32, y + 62     # khung() trong ve_co_ban.py: KW, KH, OX, OY
    x0, y0 = max(0, -x), max(0, -y); x1, y1 = min(spr.width, im.width - x), min(spr.height, im.height - y)
    if x1 > x0 and y1 > y0: im.alpha_composite(spr.crop((x0, y0, x1, y1)), (x + x0, y + y0))
