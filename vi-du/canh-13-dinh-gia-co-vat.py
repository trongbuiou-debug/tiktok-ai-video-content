"""Cáp sạc bọc dù, bản 1 phút: "Định giá cổ vật". Kiểu hook: nghi lễ lố, dây sạc quấn băng keo đem đi định giá đồ cổ.
Mạch: khoe cổ vật, thử vô pin, định giá không đồng, đổi sợi mới, chỉ cách xài. Cú lật: Mít lấy băng keo quấn luôn sợi mới."""
import os
GOI = os.environ["GOI_SKILL"]; VD = os.environ["THU_MUC_VIDEO"]
NGHI = {(0, 1): .3, (1, 1): .1, (1, "cuoi"): .05, (2, 1): .15, (3, 1): .1, (4, 1): .1, (4, 2): .1, (5, 1): .1, (6, 1): .15, (7, "cuoi"): .6}
CHOT = {(0, 1): (.95, 300, 800), (1, 1): (.7, 440, 850), (2, 1): (.95, 400, 900), (4, 2): (.75, 480, 880), (5, 2): (.45, 260, 900), (6, 1): (1.25, 425, 880)}
CHUYEN = {1: ("lao", {"x": 360, "y": 730}), 2: "cat", 3: "lia", 4: "cat", 5: "cat", 6: "lia", 7: ("tron", {"x": 360, "y": 800})}
NHAC = {0: "bua", 2: "cang", 3: "hung", 4: "vui", 5: "vui", 6: "bua"}
AN_PHU_DE = {(0, 0)}
MEME = [(0, 0, "Cổ", "dap", .4, 360, 690), (2, 0, 0, "chop", .2), (2, 0, "không", "dap", .4, 400, 800), (3, 0, "áo", "dap", .35, 360, 720), (6, 0, 0, "dap", .35, 360, 850)]
TIENG = [(0, 0, 0, "trong_don", .7), (0, 0, "Cổ", "boom"), (0, 0, ("cuoi", 0), "tada", .6), (0, 1, 0, "nghi", .7), (0, 1, ("cuoi", .05), "bonk", 1.2), (0, 1, ("cuoi", .4), "g_que"),
         (1, 0, "Đứng", "boing"), (1, 0, "nghiêng", "gay", .8), (1, 0, "vô", "buzz", .7), (1, 1, 0, "thang", .7), (1, 1, ("cuoi", .1), "ken", .8),
         (2, 0, 0, "bao_dong", .7), (2, 0, "đừng", "bonk"), (2, 0, "không", "phich", 1.2), (2, 1, 0, "de", .6), (2, 1, ("cuoi", .05), "quac", 1.2), (2, 1, ("cuoi", .5), "tic"),
         (3, 0, -.2, "thien_than"), (3, 0, "áo", "tada", .7), (3, 0, "khỏi", "rop"), (3, 1, "hai", "huyt_len", .7), (3, 1, "võng", "boing"),
         (4, 0, "Một,", "ding"), (4, 0, "cắm", "click", 1.2), (4, 1, "Hai,", "ding"), (4, 1, "cắm", "click", 1.2), (4, 1, "Ba,", "ding"), (4, 1, "giật", "buzz", .7), (4, 2, 0, "dun_dun", .8), (4, 2, ("cuoi", .05), "boom"), (4, 2, ("cuoi", .3), "g_oi_doi_oi", .8),
         (5, 0, "20W,", "phich"), (5, 0, "lẹ!", "len_cap", .8), (5, 1, "cắm", "keng", .8), (5, 2, "lỗ", "ding"), (5, 2, ("cuoi", .05), "bonk"),
         (6, 0, 0, "dung_dia", .8), (6, 0, "quấn", "rop"), (6, 1, 0, "nghi", .7), (6, 1, "ba", "lap_lanh"), (6, 1, ("cuoi", .05), "boom", 1.2), (6, 1, ("cuoi", .45), "g_cuoi"),
         (7, 0, "giỏ", "kaching"), (7, 0, "đúng", "ding"), (7, 1, "quấn", "rop"), (7, 1, ("cuoi", .1), "ngo", .7)]
exec(open(os.path.join(GOI, "scripts", "engine.py"), encoding="utf-8").read())
INK5 = C["ink"]; SP = "sp_01.png"; MO_TA = "Ảnh thật, thông tin theo mô tả của shop"
# mép từng sợi cáp đo trên ảnh gốc 630x630
CAP = {"tim": [(425, 0), (418, 50), (400, 95), (375, 145), (340, 195), (314, 236), (305, 238), (275, 266), (263, 262), (204, 317), (179, 344), (180, 355), (207, 373), (216, 370), (228, 377), (242, 373), (301, 321), (300, 308), (327, 284), (326, 273), (340, 262), (375, 215), (410, 150), (432, 95), (443, 40), (448, 0)],
       "duong": [(472, 0), (470, 50), (464, 100), (445, 160), (415, 225), (385, 285), (360, 326), (353, 329), (327, 354), (312, 357), (253, 416), (231, 449), (232, 458), (258, 475), (270, 470), (282, 478), (297, 473), (352, 415), (351, 405), (377, 380), (375, 365), (402, 340), (440, 285), (470, 215), (488, 130), (494, 60), (496, 0)],
       "la": [(530, 0), (536, 70), (535, 130), (525, 190), (505, 250), (480, 305), (456, 350), (448, 351), (423, 376), (413, 381), (355, 441), (333, 478), (334, 486), (362, 505), (373, 500), (383, 507), (399, 500), (452, 443), (450, 430), (473, 398), (471, 385), (497, 362), (525, 300), (548, 230), (558, 160), (559, 100), (556, 40), (552, 0)],
       "hong": [(587, 0), (600, 60), (605, 110), (604, 190), (592, 260), (575, 320), (555, 370), (543, 392), (530, 400), (512, 426), (500, 428), (448, 492), (429, 525), (430, 535), (455, 553), (467, 550), (480, 556), (499, 549), (547, 482), (543, 465), (565, 440), (563, 428), (580, 397), (605, 330), (622, 250), (628, 150), (625, 80), (612, 0)]}
def _vien(a, v):     # viền trắng kiểu miếng dán
    e = v + 4; n = Image.new("RGBA", (a.width + 2 * e, a.height + 2 * e), (0, 0, 0, 0)); n.paste(a, (e, e)); al = n.getchannel("A"); o = Image.new("RGBA", n.size, (0, 0, 0, 0))
    for r, c in ((2 * v + 7, C["ink"]), (2 * v + 1, (255, 255, 255))): q = Image.new("RGBA", n.size, c + (255,)); q.putalpha(al.filter(ImageFilter.MaxFilter(r)).filter(ImageFilter.GaussianBlur(1))); o.alpha_composite(q)
    o.alpha_composite(n); return o
def cap_anh(ten, cao, v=5):       # ten: danh sách màu; giữ nguyên vị trí như trong ảnh thật
    k = ("cap", tuple(ten), int(cao))
    if k not in _sp:
        a = Image.open(f"{D}/anh/{SP}").convert("RGBA"); m = Image.new("L", (a.width * 3, a.height * 3), 0); d = ImageDraw.Draw(m); [d.polygon([(x * 3, y * 3) for x, y in CAP[q]], fill=255) for q in ten]
        a.putalpha(m.resize(a.size, Image.LANCZOS)); a = a.crop(a.getchannel("A").getbbox()); s = cao / a.height; _sp[k] = _vien(a.resize((int(a.width * s), int(cao)), Image.LANCZOS), v)
    return _sp[k]
BON = lambda cao: cap_anh(("tim", "duong", "la", "hong"), cao)
DAU = {"tim": (252, 312), "duong": (302, 410), "la": (404, 436), "hong": (497, 480)}     # tâm thân trắng của đầu cắm
@lru_cache(maxsize=80)
def _cap_dung(mau, cao, mat):
    """Sợi cáp thật dựng đứng, đầu cắm chổng lên trời. Chỉ thêm mắt miệng vô phần nhựa trắng trơn."""
    a = Image.open(f"{D}/anh/{SP}").convert("RGBA"); m = Image.new("L", (a.width * 3, a.height * 3), 0); ImageDraw.Draw(m).polygon([(x * 3, y * 3) for x, y in CAP[mau]], fill=255); a.putalpha(m.resize(a.size, Image.LANCZOS))
    n = 1000; b = Image.new("RGBA", (n, n), (0, 0, 0, 0)); cx, cy = DAU[mau]; b.paste(a, (n // 2 - cx, n // 2 - cy)); b = b.rotate(-133, resample=Image.BICUBIC); bb = b.getchannel("A").getbbox(); b = b.crop(bb); s = cao / b.height; b = b.resize((int(b.width * s), int(cao)), Image.LANCZOS)
    if mat:
        d = ImageDraw.Draw(b); x, y = (n / 2 - bb[0]) * s, (n / 2 - bb[1]) * s; r = 9.5 * s; w = max(2, int(3.4 * s))
        for q in (-1, 1):
            X = x + q * 13 * s
            if mat == "cuoi": d.arc((X - r * .8, y - r * .6, X + r * .8, y + r * .9), 195, 345, fill=C["ink"], width=w)
            else: z = r * (.72 if mat == "so" else .95); d.ellipse((X - z, y - z, X + z, y + z), fill=C["ink"]); d.ellipse((X - z * .5, y - z * .7, X + z * .05, y - z * .15), fill=(255, 255, 255))
            if mat == "gian": d.line((X - r * 1.1 * q * -1, y - r * 1.7, X - r * .7 * q, y - r * 1.05), fill=C["ink"], width=w)
        Y = y + 19 * s; h = 8 * s
        if mat == "so": d.ellipse((x - h * .6, Y - h * .6, x + h * .6, Y + h * .8), fill=(184, 74, 90), outline=C["ink"], width=w)
        elif mat == "gian": d.arc((x - h, Y - h * .2, x + h, Y + h), 200, 340, fill=C["ink"], width=w)
        else: d.chord((x - h, Y - h, x + h, Y + h * .8), 0, 180, fill=(184, 74, 90), outline=C["ink"], width=w)
    return _vien(b, 5)
def cap_dung(im, x, y, cao, t=0.0, mau="la", mat="cuoi", rot=0.0, k=1.0):
    if mat == "mo" and t % 3.3 < .12: mat = "cuoi"
    dan_sp(im, _cap_dung(mau, int(cao), mat), x, y, rot, k)

# ---------- đồ vật vẽ tay ----------
def day_cu(im, x, y, s=1.0, t=0.0, mat="thuong", rot=0.0, noi=None):
    """Ông dây sạc cũ quấn băng keo, có chân mày bạc và râu."""
    noi = speaking("A", GT) if noi is None else noi; k = f"dc{mat}{int(noi * 2.9)}"
    if k not in _nv:
        o = "".join(_p(f"M70 130 Q30 {130+a} 8 {128+a*1.5}", s=c, v=7) for a, c in ((-34, "#D98A3C"), (-12, "#E2483D"), (12, "#43A35E"), (34, "#D98A3C")))
        o += _p("M500 120 q40 -10 52 -40", s="#EDEDED", v=26) + _p("M500 120 q40 -10 52 -40", s="#D8D2C4", v=17) + f'<g transform="rotate(38 566 60)">' + _r(536, 22, 60, 62, "#F1EBDC", 8, 6) + _r(549, -8, 34, 32, "#C7CED3", 6, 5) + "".join(_r(553 + q * 8, 0, 4, 16, "#D9A441", 0, 0) for q in range(4)) + "</g>"
        o += _r(60, 70, 450, 120, "#3F4147", 54, 7) + '<clipPath id="c"><rect x="64" y="74" width="442" height="112" rx="50"/></clipPath><g clip-path="url(#c)">' + "".join(f'<g transform="rotate({a} {x_} 130)">' + _r(x_ - 30, 50, 60, 160, m, 0, 4) + "</g>" for x_, a, m in ((92, 14, "#E8DDB4"), (140, -10, "#5A5D66"), (192, 12, "#E2483D"), (396, -14, "#E8DDB4"), (446, 12, "#3E7FC4"), (494, -8, "#5A5D66"))) + _r(222, 60, 146, 140, "#EFE6C6", 0, 4) + _p("M222 172 L368 156", s="#D3C595", v=4) + "</g>"
        for q in (-1, 1):
            X = 295 + q * 32
            o += _p(f"M{X-18} {94 + (q * 7 if mat == 'gian' else 0)} q18 -14 36 0", s="#fff", v=13) + _p(f"M{X-18} {94 + (q * 7 if mat == 'gian' else 0)} q18 -14 36 0", s="#B9B4A8", v=3)
            o += {"thuong": _p(f"M{X-12} 116 H{X+12}", v=6) + _c(X, 121, 6, _IN, 0), "cuoi": _p(f"M{X-12} 122 Q{X} 106 {X+12} 122", v=6), "so": _c(X, 119, 14, "#fff", 4) + _c(X, 119, 5, _IN, 0), "gian": _c(X, 120, 8, _IN, 0)}[mat]
        o += (_c(295, 160, 12, "#B84A5A", 5, (5, 10, 17)[int(noi * 2.9)]) if noi > .1 else _p("M283 162 q12 7 24 0", v=5)) + _p("M295 142 q-14 -10 -40 6 q18 12 40 0 q22 12 40 0 q-26 -16 -40 -6 Z", "#fff", 3.5)
        _nv[k] = _svg(f'<g transform="translate(6 24)">{o}</g>', 620, 240)
    L = _nv[k]; dan_sp(im, L.resize((int(620 * s), int(240 * s)), Image.BILINEAR), x, y, rot)
def be(im, y=850, w=430):       # bệ trưng bày cổ vật, gối nhung
    if "be" not in _nv: _nv["be"] = _svg(_p("M70 90 H430 L400 150 H100 Z", "#8A5532", 7) + _r(110, 150, 280, 420, "#A86A3E", 0, 7) + _r(140, 190, 220, 340, "#8A5532", 6, 5) + _p("M20 60 Q250 -6 480 60 Q500 90 474 104 Q250 130 26 104 Q0 90 20 60 Z", "#C42E3C", 7) + _p("M40 66 Q250 14 460 66", s="#F07C7C", v=6) + _c(20, 82, 17, "#FFD640", 5) + _c(480, 82, 17, "#FFD640", 5), 500, 580)
    s = w / 500; dan_sp(im, _nv["be"].resize((w, int(580 * s)), Image.BILINEAR), 360, y + 230 * s)
def kinh_lup(im, x, y, s=1.0, rot=0.0):
    if "lup" not in _nv: _nv["lup"] = _svg(_r(88, 176, 24, 120, "#8A5532", 10, 6) + _c(100, 96, 80, "#CFF1FF", 0).replace("/>", ' fill-opacity=".35"/>') + f'<circle cx="100" cy="96" r="80" fill="none" stroke="{_IN}" stroke-width="22"/><circle cx="100" cy="96" r="80" fill="none" stroke="#FFD640" stroke-width="11"/>' + _p("M58 80 q10 -30 36 -36", s="#fff", v=9), 200, 304)
    dan_sp(im, _nv["lup"].resize((int(200 * s), int(304 * s)), Image.BILINEAR), x, y, rot)
def bien_gia(im, x, y, chu, s=1.0, rot=0.0, k=1.0, mau="#FFF6DC"):
    q = f"bg{chu}"
    if q not in _nv: w = 70 + 38 * len(chu); _nv[q] = _svg(_r(8, 8, w - 16, 104, mau, 14, 8) + _chu(w / 2, 84, 68, chu, "#C0392B"), w, 120)
    L = _nv[q]; dan_sp(im, L.resize((int(L.width * s), int(120 * s)), Image.BILINEAR), x, y, rot, k)
def cu_sac(im, x, y, s=1.0, cu=False, rot=0.0):    # củ sạc: đời cũ lỗ dẹt, hoặc lỗ tròn dài
    k = f"cs{cu}"
    if k not in _nv: _nv[k] = _svg(_r(70, 4, 14, 46, "#C7CED3", 3, 5) + _r(156, 4, 14, 46, "#C7CED3", 3, 5) + _r(20, 46, 200, 190, "#EAD9A8" if cu else "#FFFFFF", 34, 8) + (_r(70, 190, 100, 28, "#5A5D66", 4, 5) + _r(78, 204, 84, 9, "#E9E3D2", 0, 0) if cu else _r(82, 190, 76, 26, "#33363D", 13, 5) + _r(94, 200, 52, 6, "#8D939C", 3, 0)) + (_p("M60 90 l30 16 l-12 22 l26 14", s="#B59B5C", v=5) + _chu(150, 130, 36, "2009", "#A98B4A", -8) if cu else _chu(120, 130, 46, "20W", "#6A48D7")), 240, 244)
    dan_sp(im, _nv[k].resize((int(240 * s), int(244 * s)), Image.BILINEAR), x, y, rot)
def dau_c(im, x, y, s=1.0, rot=0.0):              # đầu Type-C minh họa, chổng lên
    if "dc_" not in _nv: _nv["dc_"] = _svg(_r(34, 6, 52, 44, "#C7CED3", 14, 6) + _r(44, 16, 32, 7, "#8D939C", 3, 0) + _r(18, 46, 84, 116, "#FFFFFF", 16, 7) + _r(38, 160, 44, 44, "#D9DEE8", 8, 6), 120, 210)
    dan_sp(im, _nv["dc_"].resize((int(120 * s), int(210 * s)), Image.BILINEAR), x, y, rot)
def soi(im, pts, w=22, mau=(150, 226, 180), v2=(110, 196, 146)):     # đoạn dây dù minh họa
    d = ImageDraw.Draw(im); p = []
    for k in range(41): u = k / 40; a, b, c, e = pts; p.append(tuple((1 - u) ** 3 * a[q] + 3 * (1 - u) ** 2 * u * b[q] + 3 * (1 - u) * u * u * c[q] + u ** 3 * e[q] for q in (0, 1)))
    d.line(p, fill=INK5, width=w + 10, joint="curve"); d.line(p, fill=mau, width=w, joint="curve")
    for k in range(1, 40, 2): d.line((p[k][0] - w * .3, p[k][1] + 4, p[k][0] + w * .3, p[k][1] - 4), fill=v2, width=4)
def dt(im, x, y, h, pin, t=0.0, rot=0.0, sac=True):  # điện thoại hiện phần trăm pin
    k = f"pin{pin}{int(t*3)%3 if sac else 9}"
    if k not in _nv:
        m = "#E2483D" if pin < 20 else "#43A35E"; q = pin / 100 if not sac else max(pin / 100, (int(t * 3) % 3 + 1) / 3 if pin >= 20 else .08)
        _nv[k] = _svg(_r(0, 0, 200, 200, "#22283A", 0, 0) + _r(30, 22, 124, 66, "none", 14, 7, 'style="stroke:#fff"') + _r(158, 42, 12, 26, "#fff", 4, 0) + _r(40, 32, 104 * q, 46, m, 6, 0) + _chu(100, 168, 74, f"{pin}%", "#FF7B6B" if pin < 20 else "#8BE8A4"), 200, 200)
    may_truoc(im, x, y, h, 0, rot, _nv[k])
def cuon(im, x, y, s=1.0, rot=0.0):           # cuộn băng keo
    if "cuon" not in _nv: _nv["cuon"] = _svg(_p("M150 236 H288 V262 L276 250 L264 262 L252 250 L240 262 H150 Z", "#EFE6C6", 6) + _c(130, 140, 118, "#E8DDB4", 8) + _c(130, 140, 88, "#D3C595", 4) + _c(130, 140, 62, "#A86A3E", 7) + _c(130, 140, 44, "#FFF6E2", 5) + _p("M52 92 Q74 52 112 42", s="#fff", v=10), 300, 280)
    dan_sp(im, _nv["cuon"].resize((int(300 * s), int(280 * s)), Image.BILINEAR), x, y, rot)
def vong(im, t, bien=8):        # Mít nằm võng sạc điện thoại; trả về độ lắc
    g = bien * math.sin(t * 3.2); a = math.radians(g); P = lambda x, y: (360 + (x - 360) * math.cos(a) - (y - 520) * math.sin(a), 520 + (x - 360) * math.sin(a) + (y - 520) * math.cos(a)); d = ImageDraw.Draw(im)
    for x in (-10, 730): d.line((x, 420, x, 1300), fill=INK5, width=44); d.line((x, 420, x, 1300), fill=(150, 98, 58), width=32)
    x, y = P(545, 1100); M(im, x, y, 420, t, "love", arms=(20, 116), face=0, rot=-58 + g, look=(1, 0)); d = ImageDraw.Draw(im)
    v = [P(60 + 600 * u, 800 + 270 * math.sin(math.pi * u)) for u in [k / 30 for k in range(31)]]; w = [P(60 + 600 * u, 800 + 395 * math.sin(math.pi * u)) for u in [k / 30 for k in range(31)]]
    d.polygon(v + w[::-1], fill=(62, 142, 134)); d.line(v, fill=INK5, width=7); d.line(w, fill=INK5, width=7)
    for k in range(2, 30, 3): d.line((v[k], w[k]), fill=(255, 226, 107), width=7)
    d.line(((-10, 700), v[0]), fill=INK5, width=12); d.line(((730, 700), v[-1]), fill=INK5, width=12); return P

def S0(t, ss):    # hook: đem dây sạc băng keo đi định giá cổ vật
    im = khung(); nen(im, "coxua", t); s1 = ss[1] - .1; co = luc(0, "Cổ"); be(im, 790); u = max(0, t - co)
    d = ImageDraw.Draw(im); [d.line((330 + 250 * math.cos(a), 680 + 170 * math.sin(a), 330 + (330 + 24 * math.sin(t * 7)) * math.cos(a), 680 + (232 + 20 * math.sin(t * 7)) * math.sin(a)), fill=(255, 232, 130), width=12) for a in [t * .5 + q * .5236 for q in range(12)]]
    day_cu(im, 325, 672 + 6 * math.sin(t * 3), .74, t, "cuoi" if t < s1 else "so", 2 * math.sin(t * 2.2), 0)
    cap_dung(im, 632, 690, 350, t, "la", "so" if t < s1 else "gian", 6 + 4 * math.sin(t * 8))
    M(im, 565, 1290, 350, t, "love" if t < s1 else "shock", arms=(118 + 6 * math.sin(t * 12), 40), face=0, turn=-1, look=(-2, -2), rot=3 * math.sin(t * 9)); hb = B(im, 160, 1290, 350, t, "normal" if t < s1 else "smug", arms=(30, 118), face=0, turn=1, look=(2, -2), acc=("kinh",) if t < s1 else ())
    kinh_lup(im, hb[1][0] + kf(t, (s1, 0), (s1 + .3, 40)), hb[1][1] - kf(t, (s1, 40), (s1 + .3, 90)), .72, kf(t, (s1, 8), (s1 + .3, 24)))
    if t < s1: chu_hook(im, [("ĐỊNH GIÁ CỔ VẬT:", C["white"]), ("DÂY SẠC BA ĐỜI!!!", C["yellow"])], t, 205, 0, 100)
    else: label(im, "NIÊN ĐẠI: ĐỜI NHÀ QUẤN", 360, 400, C["orange"], t, 50, -3, delay=luc(1, "nhà"))
    return may_quay(im, 1 + .008 * t, 360, 760, rung(t, co, .3, 18))

def S1(t, ss):    # thử vô pin: đứng một chân, nghiêng dây
    im = khung(); nen(im, "phong", t + 2); du = luc(0, "Đứng"); ng = luc(0, "nghiêng"); vo = ss[1] - .08
    if t < vo:
        r = kf(t, (du - .1, 0), (du + .15, 13), (ng, 13), (ng + .25, -13)) + 3 * math.sin(t * 14)
        hm = M(im, 400, 1290, 420, t, "smug" if t < ng else "panic", arms=(110, 126), face=0, turn=-1, look=(-2, -1), rot=r, step=1 if t > du else 0); x, y = hm[1]; dt(im, min(615, x + 10), y - 95, 250, 0, t, r * .8, False); d = ImageDraw.Draw(im); mo_hoi(d, 400 + r * 6, 810, t, 1.3) if t > du else None
        a, b = hm[0]; soi(im, [(-40, 1010), (60, 1250), (40, 1000), (a - 90, b + 30)], 16, (214, 208, 196), (180, 172, 158)); day_cu(im, a + 8, b - 22, .6, t, "so" if t < ng else "gian", -38 + r * .8, 0)
        cap_dung(im, 640, 600, 300, t, "duong", "so", 6 + 3 * math.sin(t * 9)); label(im, "TƯ THẾ SẠC PIN GIA TRUYỀN", 360, 390, C["orange"], t, 48, -3, delay=du); return im
    M(im, 560, 1330, 410, t, "cry", arms=(116, 40), face=0, turn=-1, look=(-2, -1), rot=5 * math.sin(t * 13)); dt(im, 260, 780, 600, 1, t, -5 + 2 * math.sin(t * 8)); day_cu(im, 250, 1090, .55, t, "cuoi", 4, 0); cap_dung(im, 620, 670, 320, t, "duong", "gian", 7); label(im, "MỪNG RỚT NƯỚC MẮT", 360, 390, C["green"], t, 54, -3, delay=ss[1]); return im

def S2(t, ss):    # phán quyết: hở lõi thì bỏ, giá không đồng
    im = khung(); nen(im, "coxua", t + 5); te = ss[1] - .08; kd = luc(0, "không")
    if t < te:
        be(im, 900, 470); day_cu(im, 380, 790, .92, t, "so", 3 * math.sin(t * 16), 0); d = ImageDraw.Draw(im)
        if int(t * 9) % 3: [sparkle(d, 118 + 26 * math.sin(q * 2.1 + t * 7), 780 + 60 * math.cos(q * 1.7 + t * 5), 30, C["yellow"]) for q in range(4)]
        k = (t - luc(0, "Hở")) / .3; [d.arc((52 - q, 700 - q, 196 + q, 868 + q), -100, -100 + 372 * max(0, min(1, k)), fill=(226, 40, 50), width=9) for q in (0, 5)]
        B(im, 170, 1310, 390, t, "angry", arms=(30, 126 if t < kd else 84), face=0, turn=1, look=(1, -2), rot=4 * math.sin(t * 13)); cap_dung(im, 610, 960, 330, t, "hong", "gian" if t < kd else "cuoi", 8 + 3 * math.sin(t * 7))
        if t >= kd: bien_gia(im, 415, 960, "0 ĐỒNG", 1.35, -6, ease_out_back((t - kd + .03) / .25))
        label(im, "HỞ LÕI: ĐỪNG XÀI NỮA!", 360, 392, C["red"], t, 54, -4, delay=luc(0, "đừng")); return im
    hm = M(im, 370, 1265, 470, t, "worry", arms=(108, 108), face=0, look=(0, 0), rot=2 * math.sin(t * 5)); y = min(hm[0][1], hm[1][1]) + 150; cuon(im, 370, y, .7, 5 * math.sin(t * 5)); cap_dung(im, 85, 760, 340, t, "hong", "so", -7 + 3 * math.sin(t * 9)); day_cu(im, 590, 690, .42, t, "gian", 8, 0); return im

def S3(t, ss):    # lộ hàng thật, rồi nằm võng sạc
    im = khung(); vg = ss[1] - .06
    if t < vg:
        nen(im, "loto", t, .04); tia_nhan(im, max(0, 1 - t / .7), 360, 740, r=330, t=t); m2 = luc(0, "áo"); dan_sp(im, BON(570), 360, 712 + 7 * math.sin(t * 2.4), 2.5 * math.sin(t * 1.8), ease_out_back((t + .08) / .4))
        B(im, 130, 1290, 300, t, "happy", arms=(20, 120), face=0, turn=1, look=(1, -2)); M(im, 590, 1290, 290, t, "shock" if t < m2 else "love", arms=(60, 60), face=0, turn=-1, look=(-1, -2))
        label(im, "CÁP BỌC DÙ, 4 MÀU", 360, 362, C["green"], t, 58, -3, delay=.12) if t < m2 else label(im, "MAY ÁO DÙ SẴN LUÔN!", 360, 362, C["orange"], t, 54, 3, delay=m2); small_caption(im, MO_TA, 360, 436, t, .25); return may_quay(im, 1 + .2 * max(0, 1 - t / .4), 360, 720)
    nen(im, "nha", t); P = vong(im, t, 8); x, y = P(520, 700); soi(im, [(40, 1120), (180, 1320), (640, 1220), (x + 10, y + 150)], 22); dt(im, x, y, 300, 80, t, 6 * math.sin(t * 3.2)); cap_dung(im, x + 4, y + 236, 200, t, "la", "cuoi", 5 * math.sin(t * 3.2)); label(im, "SHOP CÓ LOẠI 1 MÉT, 2 MÉT", 360, 392, C["green"], t, 48, -3, delay=luc(1, "hai")); return im

def buoc(im, n, t):   # thanh ba bước, bước xong thì đánh dấu xanh
    d = ImageDraw.Draw(im)
    for q in range(3):
        x = 248 + q * 112; d.line((x + 34, 452, x + 78, 452), fill=INK5, width=8) if q < 2 else None; m = (67, 163, 94) if n > q + 1 else ((255, 206, 60) if n == q + 1 else (236, 232, 224)); r = 32 + (4 * math.sin(t * 9) if n == q + 1 else 0); d.ellipse((x - r, 452 - r, x + r, 452 + r), fill=m, outline=INK5, width=5)
        if n > q + 1: d.line((x - 15, 453, x - 3, 466, x + 17, 438), fill=(255, 255, 255), width=9, joint="curve")
        else: d.text((x, 452), str(q + 1), font=font(44), fill=INK5, anchor="mm")
def S4(t, ss):    # hướng dẫn nhanh: Type-C vô củ, đầu dẹt vô máy, rút cầm đầu
    im = khung(); h2 = ss[1] - .05; b3 = luc(1, "Ba,") - .05; dv = ss[2] - .06
    if t > dv:       # hóa ra thủ phạm làm hư sợi cũ là Mít
        nen(im, "phong", t + 3); g = abs(math.sin((t - dv) * 6)); hm = M(im, 470 + 26 * g, 1320, 450, t, "shock" if t > dv + .5 else "brave", arms=(104, 40), face=0, turn=-1, look=(-2, -1) if t < dv + .5 else (0, 0), rot=8 * g); d = ImageDraw.Draw(im); d.rounded_rectangle((44, 700, 124, 800), 12, fill=(250, 246, 236), outline=INK5, width=6); [d.rectangle((x, 730, x + 8, 762), fill=INK5) for x in (68, 92)]
        a, b = hm[0]; soi(im, [(90, 770), (150, 840 + 60 * (1 - g)), (160, 850), (a - 160, b + 10)], 16, (214, 208, 196), (180, 172, 158)); day_cu(im, a - 58, b + 10, .6, t, "so", -12, 0); cap_dung(im, 615, 640, 280, t, "la", "gian", 6); label(im, "THỦ PHẠM LỘ DIỆN!", 360, 392, C["red"], t, 60, -4, delay=ss[2] + .1); return im
    n = 1 if t < h2 else (2 if t < b3 else 3); nen(im, "caphe", t, .3); d = ImageDraw.Draw(im); d.rounded_rectangle((-40, 1090, 880, 1560), 20, fill=(196, 134, 82), outline=INK5, width=6)
    if n == 1:
        c = luc(0, "cắm"); u = ease((t - c + .3) / .32); y = 1075 - 135 * u; soi(im, [(400, y + 90), (400, 1290), (640, 1240), (780, 1180)], 24); dau_c(im, 400, y, 1.15); cu_sac(im, 400, 735, 1.5); tay_gau(im, 220, 1200, 366, y + 44, 48, "B"); once("c1", "click", t, c)
        if c < t < c + .5: d = ImageDraw.Draw(im); [sparkle(d, 400 + a, 900 + b, 34 * (1 - (t - c) / .5), (255, 255, 255)) for a, b in ((-130, -20), (130, -10), (-90, 60), (100, 60))]
        cap_dung(im, 640, 930, 330, t, "la", "cuoi", 5 + 3 * math.sin(t * 5)); small_caption(im, "Đầu Type-C: hình minh họa", 400, 520, t, .5)
    else:
        c = luc(1, "cắm"); r = luc(1, "rút"); g = luc(1, "giật"); u = ease((t - c + .3) / .32) if n == 2 else 1 - .55 * ease((t - r) / .5) * (1 if t < g - .1 else 1 - ease((t - g + .1) / .2)); y = 1130 - 92 * u
        xx = 430; cap_dung(im, xx, y, 400, 0, "la", None); dt(im, xx, 695, 440, 20 if n == 2 and t < c else 60, t, 0, t >= c)
        if t > g - .05: d = ImageDraw.Draw(im); z = ease_out_back((t - g + .05) / .25) * 44; X, Y = 620, 1040; [d.line((X - z, Y - s * z, X + z, Y + s * z), fill=f_, width=w_) for w_, f_ in ((32, (255, 255, 255)), (20, (226, 40, 50))) for s in (-1, 1)]; tay_gau(im, 700, 1200, 520, 1140, 40, "M")
        tay_gau(im, 220, 1210, xx - 42, y - 64, 46, "B"); once("c2", "click", t, c)
    B(im, 140, 1300, 350, t, "happy", arms=(20, 60), face=0, turn=1, look=(2, -1))
    ten = ("1. TYPE-C VÔ CỦ SẠC", "2. ĐẦU DẸT VÔ MÁY", "3. RÚT THÌ CẦM ĐẦU")[n - 1]; m1 = luc(0, "Một,")
    if t < m1: label(im, "HƯỚNG DẪN NHANH", 360, 362, C["red"], t, 58, -3, delay=.02)
    else: label(im, ten, 360, 362, (C["blue"], C["orange"], C["green"])[n - 1], t, 54, -3, delay=(m1, h2, b3)[n - 1])
    buoc(im, n if t > m1 else 0, t); return im

def khoanh(im, x, y, rx, ry, k):               # khoanh đỏ vẽ tay
    if k > 0: d = ImageDraw.Draw(im); [d.arc((x - rx - q, y - ry - q, x + rx + q, y + ry + q), -100 + q * 4, -100 + 372 * min(1, k), fill=(226, 40, 50), width=9) for q in (0, 5)]
def S5(t, ss):    # 20W trên ảnh thật; củ đời cũ cắm không vừa
    im = khung(); s1 = ss[1] - .06; s2 = ss[2] - .06
    if t < s1:
        nen(im, "loto", t, .04); w = luc(0, "nhớ"); q = 560 / 630; x, y = 365, 770; dan_sp(im, anh_sp(SP, 560, None, 7, 26), x, y); khoanh(im, x + (176 - 315) * q, y + (197 - 315) * q, 160, 42, (t - luc(0, "20W,") + .3) / .3)
        if t > w: cu_sac(im, 565, 660, 1.0 * max(.05, ease_out_back((t - w) / .3)), False, 5 * math.sin(t * 5))
        B(im, 130, 1295, 300, t, "happy", arms=(20, 118), face=0, turn=1, look=(1, -2)); M(im, 585, 1295, 290, t, "normal", arms=(30, 60), face=0, turn=-1, look=(-2, -2)); label(im, "SHOP GHI: 20W", 350, 362, C["yellow"], t, 60, -4, delay=.15) if t < w else label(im, "CẦN CỦ SẠC 20W NỮA", 350, 362, C["orange"], t, 54, 3, delay=w); small_caption(im, MO_TA, 360, 440, t, .15); return im
    nen(im, "phong", t + 6)
    if t < s2:
        c = luc(1, "cắm"); v = abs(math.sin((t - c + .2) * 13)) if t > c - .2 else 1; M(im, 520, 1320, 450, t, "panic", arms=(120, 40), face=0, turn=-1, look=(-2, -1), rot=5 * math.sin(t * 15)); cu_sac(im, 215, 690, 1.5, True, 3 * math.sin(t * 20)); y = 945 + 60 * v; soi(im, [(215, y + 90), (215, 1300), (90, 1300), (-60, 1250)], 24); dau_c(im, 215, y, 1.1, 5 * math.sin(t * 22)); tay_gau(im, 420, 1130, 250, y + 40, 50, "M"); cap_dung(im, 640, 690, 220, t, "tim", "so", 7); label(im, "KHÔNG VỪA!", 360, 392, C["red"], t, 74, -4, delay=c); return im
    l = luc(2, "lỗ"); B(im, 190, 1330, 440, t, "smug", arms=(30, 124), face=0, turn=1, look=(2, -1), rot=3 * math.sin(t * 8)); cu_sac(im, 460, 745, 1.75, False, 2 * math.sin(t * 4)); s = 1.75; khoanh(im, 460, 745 + (203 - 122) * s, 105, 46, (t - l + .1) / .3); cap_dung(im, 640, 1010, 260, t, "tim", "cuoi", 7); label(im, "CỦ CÓ LỖ TYPE-C", 360, 392, C["green"], t, 62, -3, delay=l - .15); return im

@lru_cache(maxsize=8)
def _duong_day(cao):     # đường giữa sợi cáp xanh lá sau khi dựng đứng, tính từ tâm hình
    g = math.radians(133); cx, cy = DAU["la"]; q = lambda x, y: ((x - cx) * math.cos(g) - (y - cy) * math.sin(g), (x - cx) * math.sin(g) + (y - cy) * math.cos(g))
    v = [q(*p) for p in CAP["la"]]; x0, x1, y0, y1 = min(p[0] for p in v), max(p[0] for p in v), min(p[1] for p in v), max(p[1] for p in v); s = cao / (y1 - y0)
    return [((x - (x0 + x1) / 2) * s, (y - (y0 + y1) / 2) * s) for x, y in (q(*p) for p in ((462, 372), (490, 328), (513, 277), (532, 220), (543, 170), (547, 120), (547, 70), (544, 25)))], s
def _quan_keo(im, x, y, cao, u, t):     # sợi cáp thật bị Mít quấn băng keo, u từ 0 đến 1
    cap_dung(im, x, y, cao, t, "la", "so" if u < 1 else "gian", 0); d = ImageDraw.Draw(im); p, s = _duong_day(cao); n = 13
    for q in range(int(u * n)):
        v = q / n * (len(p) - 1); a = int(v); f = v - a; (x0, y0), (x1, y1) = p[a], p[a + 1]; X, Y = x + x0 + (x1 - x0) * f, y + y0 + (y1 - y0) * f; g = math.atan2(y1 - y0, x1 - x0) + .35 * (-1) ** q; l, w = 15 * s, 20 * s
        d.polygon([(X + l * i * math.cos(g) - w * k * math.sin(g), Y + l * i * math.sin(g) + w * k * math.cos(g)) for i, k in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=((239, 230, 198), (226, 72, 61), (90, 93, 102), (239, 230, 198), (62, 127, 196))[q % 5], outline=INK5, width=5)
def S6(t, ss):    # cú lật: dây mới tinh mà cũng đem quấn băng keo
    im = khung(); nen(im, "coxua", t + 9); s1 = ss[1] - .06; bn = luc(1, "ba")
    if t < s1:
        M(im, 540, 1310, 420, t, "brave", arms=(116, 40), face=0, turn=-1, look=(-2, 0), rot=4 * math.sin(t * 16)); _quan_keo(im, 330, 770, 500, min(1, .35 + t * .4), t); a = t * 11; cuon(im, 330 + 105 * math.cos(a), 800 + 40 * math.sin(a), .5, t * 300 % 360)
        B(im, kf(t, (0, -160), (.3, 120)), 1310, 370, t, "shock", arms=(30, 118), face=0, turn=1, look=(2, -1), rot=4 * math.sin(t * 13)); label(im, "DÂY MỚI TINH MÀ?!", 360, 392, C["red"], t, 64, -4, delay=luc(0, "mới")); return im
    _quan_keo(im, 262, 770, 440, 1, t); hm = M(im, 540, 1300, 430, t, "smug", arms=(100, 40), face=0, turn=-1, look=(-1, 0), acc=("kinh",), rot=3 * math.sin(t * 6)); B(im, 90, 1330, 300, t, "dizzy", arms=(20, 20), face=0, turn=1)
    if t > bn: bien_gia(im, 302, 1030, "ĐỒ CỔ 2100", .48, -4, ease_out_back((t - bn + .03) / .3))
    return im

def S7(t, ss):    # chốt đơn
    im = khung(); nen(im, "cho", t + 8); g = ss[1] - .1; bk = luc(1, "quấn")
    dan_sp(im, BON(500), 365, 705 + 8 * math.sin(t * 2.6), 3 * math.sin(t * 2), ease_out_back((t + .02) / .35)); B(im, 160, 1300, 345, t, "happy" if t < g else "laugh", arms=(20, 100 + 8 * math.sin(t * 7)), face=0, turn=1)
    M(im, 565, 1300, 340, t, "normal" if t < g else "brave", arms=(40, 45), face=0, turn=-1, look=(-2, -1) if t < g else (0, 0), rot=3 * math.sin(t * 6)); d = ImageDraw.Draw(im); cart(d, 625, 560, .8, t) if t < g else None
    if t > bk: day_cu(im, 575, 610, .42 * ease_out_back((t - bk + .05) / .3), t, "so", -14 + 5 * math.sin(t * 8), 0)
    if t < g: label(im, "COI ĐÚNG CỔNG MÁY NHA", 350, 368, C["red"], t, 50, -3, delay=luc(0, "coi"))
    else: label(im, "GỬI ĐỨA QUẤN BĂNG KEO!", 360, 368, C["yellow"], t, 50, -4, delay=g + .3)
    d = ImageDraw.Draw(im); arrow_down(d, 362, 1085, t); small_caption(im, "Ảnh và thông tin theo mô tả của shop", 360, 440, t, .3); return im
SC = [S0, S1, S2, S3, S4, S5, S6, S7]
if __name__ == "__main__": run()
