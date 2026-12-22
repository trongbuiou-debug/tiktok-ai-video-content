"""Kính bảo vệ camera 2 tầng, bản 1 phút: "Camera nộp đơn nghỉ việc". Kiểu hook: đồ vật nổi loạn, nói chuyện công sở.
Có mục hướng dẫn dùng nhanh 3 bước, giới hạn của sản phẩm nằm trong cú lật cuối (màn hình cũng xin nghỉ)."""
import os
GOI = os.environ["GOI_SKILL"]; VD = os.environ["THU_MUC_VIDEO"]
TEN_PHU = "Camera"
NGHI = {(0, 1): .5, (0, "cuoi"): .1, (1, 0): .05, (1, 2): .1, (1, "cuoi"): .4, (2, 1): .1, (2, "cuoi"): .4, (3, 1): .3, (3, 2): .1, (3, "cuoi"): .4, (4, 0): .25, (4, 1): .45, (4, 2): .15, (4, "cuoi"): .45, (5, 1): .1, (5, "cuoi"): .3, (6, 1): .3, (6, 2): .15, (6, "cuoi"): .55, (7, 2): .2, (7, "cuoi"): 1.3}
CHUYEN = {1: ("lao", {"x": 190, "y": 700}), 2: "cat", 3: "lia", 4: "cat", 5: "cat", 6: "lia", 7: ("tron", {"x": 360, "y": 800})}
NHAC = {0: "bua", 2: "cang", 3: "hung", 4: "vui", 5: "hung", 6: "bua"}
AN_PHU_DE = {(0, 0)}
MEME = [(0, 0, "việc!", "dap", .4, 330, 900), (1, 2, ("cuoi", .0), "xam", .3, 360, 800), (3, 0, 0, "dap", .35, 300, 850), (4, 2, "tăng", "dap", .35, 330, 850), (6, 1, 0, "chop", .2), (6, 2, "nghỉ", "dap", .4, 480, 900), (7, 2, "nè!", "dap", .35, 540, 900)]
TIENG = [(0, 0, 0, "dun_dun", .8), (0, 0, "việc!", "bonk"), (0, 0, ("cuoi", .02), "boom"), (0, 1, 0, "nghi", .7), (0, 1, ("cuoi", .05), "quac"),
         (1, 0, "nhét", "vut"), (1, 0, "chìa", "clink"), (1, 0, ("cuoi", 0), "keng", .8), (1, 1, "lau", "rop"), (1, 1, "nước", "drip"), (1, 2, 0, "slurp"), (1, 2, "cuoi", "ngo", .8),
         (2, 0, 0, "chup"), (2, 0, "khoai", "bum"), (2, 0, ("cuoi", .02), "bum"), (2, 1, ("cuoi", .02), "g_que"),
         (3, 0, 0, "whoosh"), (3, 0, "ký!", "bonk"), (3, 1, -.25, "thien_than"), (3, 1, "tầng!", "tada", .7), (3, 2, 0, "nghi", .7), (3, 2, ("cuoi", .02), "quac"),
         (4, 0, "Một,", "ding"), (4, 0, "lau", "slurp", .6), (4, 1, "Hai,", "ding"), (4, 1, "Ba,", "ding"), (4, 1, ("cuoi", .02), "lap_lanh"), (4, 2, 0, "nghi", .6), (4, 2, "tăng", "bao_dong", .7),
         (5, 0, "AR", "phich"), (5, 1, "Đà", "blow", .8), (5, 1, "săn", "chup"), (5, 2, "gỡ", "vut", .7), (5, 2, "tháo", "ding"),
         (6, 0, "rút", "rop"), (6, 0, ("cuoi", 0), "thang", .7), (6, 1, 0, "dun_dun"), (6, 1, ("cuoi", 0), "phich"), (6, 2, 0, "g_oi_doi_oi", .7), (6, 2, "nghỉ", "boom", .8),
         (7, 0, "giỏ", "kaching"), (7, 0, "đúng", "ding"), (7, 2, "luôn", "vut"), (7, 2, "nè!", "bonk"), (7, 2, ("cuoi", .1), "g_cuoi", .8)]
exec(open(os.path.join(GOI, "scripts", "engine.py"), encoding="utf-8").read())
INK5 = C["ink"]; SP = "sp_01.png"
# mép món hàng đo trên ảnh gốc 630x630
THE_DG = [(229, 250), (232, 243), (241, 237), (313, 239), (328, 241), (332, 244), (335, 253), (341, 263), (350, 273), (360, 279), (372, 281), (386, 280), (398, 274), (406, 265), (410, 254), (411, 246), (417, 245), (427, 248), (432, 256), (435, 300), (440, 420), (447, 520), (451, 566), (449, 572), (443, 575), (360, 574), (270, 572), (251, 569), (244, 562), (241, 500), (233, 330)]
MAY_DG = [(54, 260), (55, 222), (62, 203), (75, 189), (92, 185), (118, 189), (226, 214), (227, 330), (231, 440), (235, 552), (150, 549), (90, 541), (56, 533)]
THE = lambda cao: anh_sp(SP, cao, THE_DG, 5)
MAYT = lambda cao: anh_sp(SP, cao, MAY_DG, 7)
VONG = [("tron", 297, 420, 41, 27), ("tron", 302, 513, 41, 27), ("tron", 386, 469, 41, 27)]
def ao(n=3): return [anh_sp(SP, 120, VONG[k], 0) if k < n else None for k in range(3)]
def cam_the(im, h, cao, rot=0.0, k=1.0):      # tấm hàng thật nằm trong tay
    dan_sp(im, THE(cao), h[0], h[1] - cao * .36, rot, k)
def chum(im, x, y, s, t, mat="le_luoi", rot=0.0):   # chùm chìa khóa quậy phá
    n = int(330 * s); L = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(L); o = n / 2; lw = max(3, int(6 * s))
    for a, m in ((-46, (240, 190, 70)), (-8, (190, 200, 212)), (34, (232, 150, 80))):
        q = Image.new("RGBA", (n, n), (0, 0, 0, 0)); e_ = ImageDraw.Draw(q); e_.rounded_rectangle((o - 13 * s, o + 40 * s, o + 13 * s, o + 146 * s), int(6 * s), fill=m, outline=INK5, width=lw)
        for z in (92, 114): e_.rectangle((o + 11 * s, o + z * s, o + 28 * s, o + (z + 12) * s), fill=m, outline=INK5, width=lw)
        e_.ellipse((o - 30 * s, o + 14 * s, o + 30 * s, o + 70 * s), fill=m, outline=INK5, width=lw); L.alpha_composite(q.rotate(a + 7 * math.sin(t * 9 + a), center=(o, o - 10 * s), resample=Image.BICUBIC))
    dan_sp(im, L, x, y, rot); mini(im, x, y - 22 * s, 46 * s, t, mat, (226, 72, 61), "tron", .9 if mat == "le_luoi" else .3, rot)
def the_mat(cao, mat="mo", look=(0, 0), t=0.0):
    """Tấm hàng thật, ba cái vòng thành ba con mắt. Chỉ thêm tròng mắt trong lòng kính và cái miệng ở chỗ trống, chữ trên tấm giữ nguyên."""
    L = THE(cao).copy(); q = cao / 338; d = ImageDraw.Draw(L); P = lambda a, b: ((a - 229) * q + 9, (b - 237) * q + 9); r = 25 * q
    for a, b in ((297, 420), (302, 513), (386, 469)):
        x, y = P(a, b); w = max(2, int(5 * q))
        if mat == "cuoi" or (mat != "so" and t % 3.3 < .12): d.arc((x - r * .65, y - r * .4, x + r * .65, y + r * .8), 195, 345, fill=INK5, width=w)
        elif mat == "gian": d.ellipse((x - r * .45, y - r * .3, x + r * .45, y + r * .6), fill=INK5); d.line((x - r * .8, y - r * .75, x + r * .8, y - r * .25), fill=INK5, width=w)
        else: z = r * (.34 if mat == "so" else .52); X, Y = x + look[0] * r * .3, y + look[1] * r * .3; d.ellipse((X - z, Y - z, X + z, Y + z), fill=INK5); d.ellipse((X - z * .5, Y - z * .7, X, Y - z * .2), fill=(255, 255, 255))
    x, y = P(388, 535); m = 15 * q; w = max(2, int(5 * q))
    if mat == "so": d.ellipse((x - m * .6, y - m * .7, x + m * .6, y + m * .7), fill=(184, 74, 90), outline=INK5, width=w)
    elif mat == "gian": d.arc((x - m, y - m * .3, x + m, y + m), 200, 340, fill=INK5, width=w)
    else: d.chord((x - m, y - m, x + m, y + m * .8), 0, 180, fill=(184, 74, 90), outline=INK5, width=w)
    return L
def cam_mat(im, h, cao, t, mat="mo", look=(0, 0), rot=0.0): dan_sp(im, the_mat(cao, mat, look, t), h[0], h[1] - cao * .36, rot)
def gie(im, x, y, s, rot=0.0, sach=False):      # vạt áo dính mỡ, hoặc khăn mềm sạch
    k = "gie%d" % sach
    if k not in _nv:
        a, b = ("#8FD3E8", "#5FB4D0") if sach else ("#F7E3C0", "#E2BE8C")
        _nv[k] = _svg(_p("M40 60 Q90 20 150 46 Q220 18 262 70 Q286 130 250 176 Q262 236 200 250 Q150 284 104 250 Q36 250 44 184 Q12 120 40 60 Z", a, 7) + _p("M96 80 Q130 120 110 180 M170 76 Q160 130 196 196 M214 110 Q206 140 226 160", s=b, v=8) + ("" if sach else _c(120, 130, 24, "#D9862E", 0, 18) + _c(190, 176, 17, "#C97420", 0, 13) + _c(206, 100, 12, "#D9862E", 0) + _c(92, 200, 11, "#C97420", 0)), 300, 300)
    n = int(300 * s); dan_sp(im, _nv[k].resize((n, n), Image.BILINEAR), x, y, rot)
def khoanh(im, x, y, rx, ry, k):               # khoanh đỏ vẽ tay
    if k > 0: d = ImageDraw.Draw(im); [d.arc((x - rx - q, y - ry - q, x + rx + q, y + ry + q), -100 + q * 4, -100 + 372 * min(1, k), fill=(226, 40, 50), width=9) for q in (0, 5)]
def tui_quan(im, t):   # bên trong túi quần jean
    if "tui" not in _nv:
        o = _r(0, 0, W, H, "url(#a)", 0, 0) + "".join(_p(f"M{x} 0 V{H}", s="#3A628F", v=3, them='opacity=".5"') for x in range(0, W, 16)) + _p("M0 0 H720 V250 Q360 400 0 250 Z", "#BFE3F2", 0) + _p("M-10 236 Q360 392 730 236 V300 Q360 456 -10 300 Z", "#2F5580", 7) + _p("M0 268 Q360 424 720 268", s="#F4B64C", v=6, them='stroke-dasharray="20 15"')
        o += _p("M40 330 V1090 Q360 1240 680 1090 V330", s="#F4B64C", v=6, them='stroke-dasharray="20 15"') + _p("M470 700 h140 v120 h-140 Z", "#7CA6CF", 5) + _p("M480 710 h120 v100 h-120 Z", s="#F4B64C", v=4, them='stroke-dasharray="12 9"') + _c(86, 372, 20, "#E2A04A", 5) + _c(634, 372, 20, "#E2A04A", 5); _nv["tui"] = _svg(o, defs=_lg("a", "#6E9DCB", "#4A7AAE", "#345C8A"))
    im.paste(_nv["tui"].resize((KW, KH), Image.BILINEAR), (0, 0)) if im.size == (KW, KH) else im.paste(_nv["tui"], (0, 0))
def don(im, x, y, s=1.0, rot=0.0, ky="Camera", nua=0):     # tờ đơn nghỉ việc; nua: -1, 1 là nửa tờ đã xé
    k = f"don{ky}"
    if k not in _nv:
        o = _r(6, 6, 288, 370, "#FFFDF4", 6, 7) + _chu(150, 66, 44, "ĐƠN XIN", "#C0392B") + _chu(150, 116, 44, "NGHỈ VIỆC", "#C0392B") + "".join(_p(f"M36 {y} H{x}", s="#B9AE9C", v=7) for y, x in ((156, 262), (184, 240), (212, 262), (240, 190))) + _chu(190, 292, 26, "Ký tên:", "#4E3229") + _chu(190, 336, 38, ky, "#2F5FC4", -6)
        _nv[k] = _svg(o, 300, 384)
    L = _nv[k]
    if nua: L = L.crop((0, 0, 150, 384) if nua < 0 else (150, 0, 300, 384))
    dan_sp(im, L.resize((max(1, int(L.width * s)), int(384 * s)), Image.BILINEAR), x, y, rot)
def tay_cam(im, g, bx, by, sx=1, w=30):          # tay của camera, cùng màu vỏ máy
    x0, y0 = g(200 if sx > 0 else 10, 250); d = ImageDraw.Draw(im)
    for ex, c in ((5, INK5), (0, (250, 236, 218))): r = w / 2 + ex; d.line((x0, y0, bx, by), fill=c, width=int(2 * r)); q = r * 1.3; d.ellipse((bx - q, by - q, bx + q, by + q), fill=c)
def ca_vat(im, x, y, sz, t):                     # cà vạt sếp
    d = ImageDraw.Draw(im); s = sz / 400; Y = y - .415 * sz; a = 5 * math.sin(t * 4)
    d.polygon([(x - 20 * s, Y), (x + 20 * s, Y), (x + 12 * s, Y + 28 * s), (x - 12 * s, Y + 28 * s)], fill=(200, 40, 50), outline=INK5, width=5); d.polygon([(x - 12 * s, Y + 28 * s), (x + 12 * s, Y + 28 * s), (x + 27 * s + a, Y + 112 * s), (x + a, Y + 140 * s), (x - 27 * s + a, Y + 112 * s)], fill=(226, 60, 70), outline=INK5, width=5)
def sep(im, x, y, sz, t, mood, **k): h = M(im, x, y, sz, t, mood, face=0, **k); ca_vat(im, x, y, sz, t); return h
def ban(im, y=1120, bien=True):                  # bàn làm việc của sếp
    d = ImageDraw.Draw(im); d.rectangle((-40, y + 26, 880, 1560), fill=(166, 106, 66), outline=INK5, width=6); d.rounded_rectangle((-50, y, 890, y + 32), 10, fill=(214, 150, 96), outline=INK5, width=6)
    if bien: d.rounded_rectangle((40, y - 50, 210, y + 4), 8, fill=(255, 214, 92), outline=INK5, width=5); d.text((125, y - 24), "SẾP MÍT", font=font(38), fill=INK5, anchor="mm")

def S0(t, ss):    # hook: camera đập đơn nghỉ việc xuống bàn sếp
    im = khung(); nen(im, "vanphong", t); vc = luc(0, "việc!"); s1 = ss[1] - .1; dap = t > vc
    sep(im, 560, 1235, 375, t, ("brave" if t < .5 else "shock") if t < s1 else "smug", arms=(112, 40) if t < s1 else (30, 118), turn=-1, look=(-2, -1), rot=-5 * max(0, 1 - abs(t - vc - .12) / .2), acc=() if t < s1 else ("kinh",))
    ban(im); dan_sp(im, the_mat(190, "so" if t < s1 else "gian", (-1, 0), t), 655, 690, 5 + 4 * math.sin(t * 9))
    g = may(im, 160, 800, 600, t, "nham" if t < s1 else "so", rot=(-5 + 3 * math.sin(t * 20)) if t < s1 else 3, look=(2, 1), mieng="so" if int(t * 7) % 2 and t < s1 - .2 else "meo")
    Y = kf(t, (0, 850), (vc - .22, 770), (vc, 1000)); don(im, 335, Y, .66, -5 + (4 * math.sin(t * 18) if not dap else 0)); tay_cam(im, g, 285, Y + 66); d = ImageDraw.Draw(im)
    if dap and t < vc + .5: r = 120 + 300 * (t - vc); [d.line((335 + r * math.cos(a), 1050 + .5 * r * math.sin(a), 335 + (r + 60) * math.cos(a), 1050 + .5 * (r + 60) * math.sin(a)), fill=(255, 255, 255), width=10) for a in (k * .7 for k in range(9))]
    if t < s1: chu_hook(im, [("CAMERA NỘP ĐƠN", C["white"]), ("NGHỈ VIỆC!!!", C["yellow"])], t, 205, 0, 100)
    else: label(im, "LƯƠNG THÁNG: 0 ĐỒNG", 360, 430, C["orange"], t, 52, -3, delay=luc(1, "lương"))
    return may_quay(im, 1 + .015 * t, 360, 760, rung(t, vc, .3, 20))

def S1(t, ss):    # kể tội sếp: sáng túi quần, trưa áo dính nước mắm
    im = khung(); ao_ = ss[1] - .1; mam = ss[2] - .08
    if t < ao_:
        tui_quan(im, t); khoa = luc(0, "chìa"); may(im, 235, 760, 640, t, "so", rot=-6 + 3 * math.sin(t * 22), look=(2, 0), mieng="so"); x = kf(t, (khoa - .6, 800), (khoa + .1, 560)); chum(im, x, 800 + 14 * math.sin(t * 9), 1.35, t, "le_luoi", -14 + 10 * math.sin(t * 9)); dan_sp(im, the_mat(210, "so", (-1, 1), t), 590, 560, 8 + 4 * math.sin(t * 8))
        label(im, "SÁNG: Ở CHUNG CHÌA KHÓA", 360, 385, C["orange"], t, 46, -3, delay=luc(0, "nhét")); return im
    nen(im, "phong", t + 4)
    if t < mam:
        M(im, 505, 1320, 430, t, "brave", arms=(60, 40), face=0, turn=-1, look=(-2, -1), rot=4 * math.sin(t * 19)); g = may(im, 230, 780, 560, t, "nham", rot=-5 + 3 * math.sin(t * 23), mieng="meo"); a, b = g(84, 88); dx = 62 * math.sin(t * 23)
        tay_gau(im, 420, 1010, a + dx + 26, b + 40, 58, "M"); gie(im, a + dx, b + 14 * math.cos(t * 23), .72, 14 * math.sin(t * 23)); d = ImageDraw.Draw(im)
        for q in range(4): u = (t * 1.5 + q / 4) % 1; X = a + dx + (q - 1.5) * 34; Y = b + 90 + 230 * u; d.ellipse((X - 10, Y - 14, X + 10, Y + 14), fill=(196, 104, 30), outline=INK5, width=3)
        chai_mam(im, 640, 640, 1.0); label(im, "TRƯA: ÁO DÍNH NƯỚC MẮM", 360, 385, C["red"], t, 46, -3, delay=luc(1, "áo")); dan_sp(im, the_mat(175, "so", (-1, 0), t), 70, 1010, -8 + 4 * math.sin(t * 12)); return im
    hm = M(im, 340, 1340, 500, t, "love", arms=(30, 116), face=0, look=(1, 0), rot=5 * math.sin(t * 8)); chai_mam(im, hm[1][0] + 6, hm[1][1] - 80, 1.15, 10); dan_sp(im, the_mat(215, "gian", (1, 0), t), 95, 720, -7); label(im, "NGON ĐÂU PHẢI Ở ĐÓ!", 360, 385, C["yellow"], t, 52, 3, delay=ss[2] + .1); return im
def chai_mam(im, x, y, s=1.0, rot=0.0):
    if "mam" not in _nv: _nv["mam"] = _svg(_r(76, 6, 48, 34, "#E2483D", 8, 6) + _p("M80 40 H120 V84 Q160 104 160 146 V286 Q160 300 146 300 H54 Q40 300 40 286 V146 Q40 104 80 84 Z", "#B5602A", 7) + _p("M58 150 V270", s="#E39A5B", v=9) + _r(40, 156, 120, 96, "#FFF3D6", 0, 5) + _chu(100, 196, 32, "NƯỚC", "#C0392B") + _chu(100, 234, 36, "MẮM", "#C0392B"), 200, 310)
    L = _nv["mam"]; dan_sp(im, L.resize((int(200 * s), int(310 * s)), Image.BILINEAR), x, y, rot)

def S2(t, ss):    # chụp sếp ra củ khoai lang
    im = khung(); nen(im, "hem", t + 2); do = luc(0, "đổ")
    if "khoai" not in _nv:   # nhòe thật từ hình Mít, ám tím như khoai lang
        q = Image.new("RGBA", (W, H)); nen(q, "hem", 1.0); M(q, 360, 1165, 440, 1.0, "smug", arms=(0, 0), face=0); q = q.crop((60, 560, 660, 1160)); b = q.resize((20, 20), Image.BOX).resize((600, 600), Image.BICUBIC).filter(ImageFilter.GaussianBlur(9)); _nv["khoai"] = Image.blend(b, Image.new("RGBA", b.size, (150, 84, 120, 255)), .34)
    an_ = t > ss[1] - .05; M(im, 535, 1310, 390, t, "panic" if t < do else ("angry" if not an_ else "smug"), arms=(120, 40), face=0, turn=-1, look=(-2, -1), rot=4 * math.sin(t * 13)); g = may(im, 150, 950, 430, t, "xiu" if t < do else "so", rot=-6 + 3 * math.sin(t * 10), look=(1, -1), mieng="meo"); d = ImageDraw.Draw(im); [mo_hoi(d, 235, 860, t, 1.3)]
    tam_anh(im, _nv["khoai"], 375, 645, 400, 4 + 2 * math.sin(t * 4), ease_out_back((t + .02) / .3), "CHÂN DUNG SẾP MÍT"); dan_sp(im, the_mat(180, "cuoi", (0, 0), t), 650, 700, 8)
    if an_: label(im, "GÓC ĐÓ ĂN ẢNH MÀ!", 360, 390, C["yellow"], t, 58, -4, delay=ss[1])
    elif t < do: label(im, "SẾP = CỦ KHOAI LANG", 360, 390, C["orange"], t, 54, -3, delay=luc(0, "khoai"))
    else: label(im, "LỖI TUI HẢ?!", 360, 390, C["red"], t, 68, 4, delay=do)
    return may_quay(im, 1 + .005 * t, 360, 760)

def S3(t, ss):    # Bông xông vô, lộ hàng thật
    im = khung(); lo = ss[1] - .22
    if t < lo:
        nen(im, "vanphong", t + 6); sep(im, 575, 1240, 350, t, "smug" if t < .35 else "shock", arms=(60, 40), turn=-1, look=(-2, 1)); ban(im, 1120, False); don(im, 480, 1060, .5, -4); x = kf(t, (0, -260), (.28, 170)); h, q = nhay(t, .28, .35, .5)
        hb = B(im, x, 1300, 370, t, "angry", arms=(30, 120), face=0, turn=1, look=(2, 0), hop=h, sq=q); cam_mat(im, (hb[1][0] + 6, hb[1][1] + 20), 205, t, "cuoi", (1, 0), 6 * math.sin(t * 10)); label(im, "KHOAN KÝ!", 360, 385, C["red"], t, 78, -4, delay=.1); label(im, "BẢO HỘ LAO ĐỘNG TỚI!", 380, 500, C["green"], t, 46, 3, delay=luc(0, "bảo")); return im
    nen(im, "loto", t, .04); t0 = t - lo; tia_nhan(im, max(0, 1 - t0 / .7), 360, 700, r=330, t=t); ba = luc(1, "Ba"); x = kf(t, (ba - .2, 350), (ba + .1, 225)); dan_sp(im, THE(500), x, 710 + 7 * math.sin(t * 2.4), 4 * math.sin(t * 1.8), ease_out_back((t0 + .05) / .4))
    for q in range(3):
        u = ease_out_back((t - ba - q * .2) / .3)
        if u > .03: dan_sp(im, anh_sp(SP, 190, VONG[q], 5), 505 + (q % 2) * 75, 535 + q * 155 + 6 * math.sin(t * 5 + q), 0, u); once(f"v{q}", "pop", t, ba + q * .2)
    B(im, 165, 1290, 300, t, "happy", arms=(20, 120), face=0, turn=1, look=(1, -2)); M(im, 560, 1290, 295, t, "love" if t < ss[2] - .05 else "normal", arms=(60, 60), face=0, turn=-1, look=(-1, -2))
    label(im, "KÍNH CAMERA 2 TẦNG", 360, 362, C["green"], t, 54, -3, delay=ss[1]) if t < ss[2] - .05 else label(im, "CÓ THANG MÁY HÔNG?", 360, 362, C["orange"], t, 54, 3, delay=ss[2]); small_caption(im, "Ảnh thật, thông tin theo mô tả của shop", 360, 436, t, lo + .2); return may_quay(im, 1.0 + .2 * max(0, 1 - t0 / .4), 360, 700)

def buoc(im, n, t):   # thanh ba bước, bước xong thì đánh dấu xanh
    d = ImageDraw.Draw(im)
    for q in range(3):
        x = 248 + q * 112; d.line((x + 34, 452, x + 78, 452), fill=INK5, width=8) if q < 2 else None; m = (67, 163, 94) if n > q + 1 else ((255, 206, 60) if n == q + 1 else (236, 232, 224)); r = 32 + (4 * math.sin(t * 9) if n == q + 1 else 0); d.ellipse((x - r, 452 - r, x + r, 452 + r), fill=m, outline=INK5, width=5)
        if n > q + 1: d.line((x - 15, 453, x - 3, 466, x + 17, 438), fill=(255, 255, 255), width=9, joint="curve")
        else: d.text((x, 452), str(q + 1), font=font(44), fill=INK5, anchor="mm")
def S4(t, ss):    # hướng dẫn dùng nhanh: 1 lau, 2 úp, 3 ấn, rồi Mít chen vô bước 4
    im = khung(); up = ss[1] - .05; an = luc(1, "Ba,") - .05; ca = ss[2] - .06
    if t > ca:
        nen(im, "vanphong", t + 3); hm = sep(im, 470, 1340, 480, t, "smug", arms=(40, 118), turn=-1, look=(-2, 0), acc=("kinh",)); don(im, 560, 1140, .5, 8, "Mít"); may(im, 140, 850, 470, t, "so", rot=-7 + 4 * math.sin(t * 20), look=(2, 0), mieng="so", ao=ao()); dan_sp(im, the_mat(180, "gian", (1, 0), t), 650, 660, 6); label(im, "4. TĂNG CA?!", 360, 390, C["red"], t, 74, -4, delay=luc(2, "tăng")); return im
    n = 1 if t < up else (2 if t < an else 3); g = [up + .35, up + .7, up + 1.05]; k = sum(t > q + .2 for q in g)
    nen(im, "caphe", t, .3); d = ImageDraw.Draw(im); d.rounded_rectangle((-40, 1070, 880, 1560), 20, fill=(196, 134, 82), outline=INK5, width=6)
    B(im, 150, 1290, 330, t, "happy", arms=(20, 60), face=0, turn=1, look=(2, -1)); diem = may(im, 480, 820, 640, t, "nham" if n == 1 else ("cuoi" if k == 3 else "mo"), rot=6, look=(-2, 0), mieng="cuoi", ao=ao(k)); dan_sp(im, THE(380), 150, 725, -7 + 1.5 * math.sin(t * 2))
    if n == 1 and t > luc(0, "lau") - .2: x = 62 * math.sin(t * 13); a, b = diem(84, 88); tay_gau(im, 285, 1170, a + x - 30, b + 40, 48, "B"); gie(im, a + x, b, .62, x * .3, True); d = ImageDraw.Draw(im); [sparkle(d, a + p, b + q, 30 * abs(math.sin(t * 6 + p)), (255, 255, 255)) for p, q in ((-120, -70), (130, 50))]
    for q, t0 in enumerate(g):
        if t0 - .15 < t < t0 + .2: u = ease((t - t0 + .15) / .35); a, b = diem(*MAT_CAM[q]); x0, y0 = ((110, 675), (125, 810), (195, 745))[q]; dan_sp(im, anh_sp(SP, 120, VONG[q], 0), x0 + (a - x0) * u, y0 + (b - y0) * u - 150 * math.sin(math.pi * u), 200 * (1 - u), 1 + .5 * math.sin(math.pi * u))
        once(f"g{q}", "click", t, t0 + .18, 1.2)
    if n == 3: a, b = diem(*MAT_CAM[int((t - an) * 3.2) % 3]); z = 16 * abs(math.sin((t - an) * 10)); tay_gau(im, 285, 1170, a - 6, b + 44 - z, 46, "B"); d = ImageDraw.Draw(im); r = 48 + 2.6 * z; d.ellipse((a - r, b - r, a + r, b + r), outline=(255, 255, 255), width=7)
    ten = ("1. LAU SẠCH BỤI", "2. ĐẶT ĐÚNG TỪNG MẮT", "3. ẤN NHẸ CHO KHÍT")[n - 1]
    if t < luc(0, "Một,"): label(im, "HƯỚNG DẪN NHANH", 360, 362, C["red"], t, 58, -3, delay=.02)
    else: label(im, ten, 360, 362, (C["blue"], C["orange"], C["green"])[n - 1], t, 54, -3, delay=(luc(0, "Một,"), up, an)[n - 1])
    buoc(im, n if t > luc(0, "Một,") else 0, t); return im

def S5(t, ss):    # chữ in thật trên tấm: AR + AF, Đà Lạt, đồ tháo
    im = khung(); da = ss[1] - .06; go = ss[2] - .06; q = 590 / 338; x, y = 350, 770
    if da < t < go:
        nen(im, "dalat", t); hm = M(im, 500, 1320, 420, t, "love", arms=(118, 40), face=0, turn=-1, look=(-2, -1), rot=4 * math.sin(t * 6)); may(im, 215, 820, 500, t, "cuoi", rot=-5 + 3 * math.sin(t * 6), mieng="cuoi", ao=ao()); dan_sp(im, the_mat(190, "cuoi", (0, 0), t), 655, 720, 7); L = Image.new("RGBA", (225, 400), (0, 0, 0, 0)); e = ImageDraw.Draw(L)
        for k in range(7): X = ((k * 53 + t * 40) % 300) - 40; e.ellipse((X - 50, 262 + (k * 31) % 70, X + 50, 290 + (k * 31) % 70), fill=(255, 255, 255, 120))
        im.alpha_composite(L.resize(im.size, Image.BILINEAR)); label(im, "ĐÀ LẠT SĂN MÂY!", 360, 390, C["blue"], t, 62, -4, delay=luc(1, "Đà")); return may_quay(im, 1.02, 360, 760)
    nen(im, "loto", t, .04); d2 = t >= go; dan_sp(im, THE(590), x, y, 0, 1 if not d2 else ease_out_back((t - go + .15) / .3)); B(im, 125, 1265, 295, t, "happy", arms=(20, 20), face=0, turn=1, look=(1, -2)); M(im, 575, 1265, 290, t, "normal" if not d2 else "love", arms=(30, 112), face=0, turn=-1, look=(-2, -2))
    if not d2:
        khoanh(im, x + (293 - 340) * q, y + (267 - 406) * q, 78, 42, (t - luc(0, "AR") + .1) / .3); s = luc(0, "chống"); label(im, "AR + AF", 330, 362, C["yellow"], t, 60, -4, delay=luc(0, "AR")) if t < s else label(im, "CHỐNG MỜ SƯƠNG", 350, 362, C["green"], t, 58, -3, delay=s); small_caption(im, "Ảnh thật, thông tin theo mô tả của shop", 360, 436, t, .15)
    else:
        k = luc(2, "đồ"); khoanh(im, x + (375 - 340) * q, y + (266 - 406) * q, 100, 64, (t - k + .1) / .3); label(im, "MUỐN GỠ?", 350, 362, C["orange"], t, 62, -3, delay=ss[2]) if t < k else label(im, "ĐỒ THÁO CÓ SẴN NÈ!", 350, 362, C["green"], t, 54, -3, delay=k); small_caption(im, 'Trên tấm in: "LENS REMOVAL TOOL"', 360, 436, t, k)
    return im

def man_hinh(im, x, y, h, t, rot=0.0):           # màn hình điện thoại biết nói
    k = int(t * 8) % 2; q = f"mh{k}"
    if q not in _nv: _nv[q] = _svg(_r(0, 0, 200, 200, "#6EBEE1", 0, 0) + "".join(_c(a, 74, 22, "#fff", 5) + _c(a - 5, 80, 9, "#17181F", 0) + _p(f"M{a-26} {44 + (8 if a > 100 else 0)} L{a+26} {44 + (0 if a > 100 else 8)}", v=7) for a in (58, 142)) + (_c(100, 144, 24, "#B84A5A", 5, 16) if k else _p("M74 148 Q100 126 126 148", v=7)), 200, 200)
    may_truoc(im, x, y, h, 0, rot, _nv[q])
def S6(t, ss):    # camera rút đơn, màn hình nộp đơn
    im = khung(); mh = ss[1] - .08; het = ss[2] - .06; nen(im, "vanphong", t + 9); xe = luc(0, "rút")
    m_ = "love" if t < mh else ("shock" if t < het else "cry"); sep(im, 520 if t < mh else 470, 1290, 390, t, m_, arms=(60, 60) if t < mh else (124, 124), turn=-1 if t < mh else 0, look=(-2, 0) if t < mh else (0, 0), rot=5 * math.sin(t * 15) if t > het else 0); ban(im, 1120, t < mh)
    if t < mh:
        g = may(im, 200, 800, 580, t, "cuoi", rot=-4 + 3 * math.sin(t * 8), mieng="cuoi", ao=ao()); u = max(0, t - xe); dan_sp(im, the_mat(190, "cuoi", (0, 0), t), 655, 690, 5)
        if u == 0: don(im, 390, 850, .7, 4 * math.sin(t * 16)); tay_cam(im, g, 330, 900)
        else: don(im, 340 - 240 * u, 850 + 500 * u * u - 160 * u, .7, -160 * u, nua=-1); don(im, 440 + 260 * u, 850 + 500 * u * u - 200 * u, .7, 190 * u, nua=1); tay_cam(im, g, 330, 760)
        label(im, "CAMERA RÚT ĐƠN!", 360, 385, C["green"], t, 60, -4, delay=xe); return im
    may(im, 90, 790, 400, t, "so", rot=-6, look=(2, 0), mieng="so", ao=ao()); X = kf(t, (mh, 1100), (mh + .3, 560 if t < het else 590)); man_hinh(im, X, 720, 500, t, 4 + 3 * math.sin(t * 12)); don(im, 335, kf(t, (mh + .2, 500), (mh + .5, 800)) if t < het else 800, .72, -4, "Màn hình") if t > mh + .2 else None
    if t < het: label(im, "KHÔNG CHE MÀN HÌNH", 360, 385, C["red"], t, 54, -3, delay=luc(1, "che")); dan_sp(im, the_mat(180, "so", (1, 0), t), 90, 1060, -6)
    else: dan_sp(im, the_mat(180, "so", (1, 0), t), 90, 1060, -6); label(im, "NGHỈ HẾT TRƠN!", 360, 385, C["orange"], t, 66, 4, delay=luc(2, "Nghỉ"))
    return im

def S7(t, ss):    # chốt đơn, Bông cũng nộp đơn
    im = khung(); nen(im, "cho", t + 8); g = ss[1] - .1; het = luc(2, "luôn"); up = het + .3; b2 = ss[2] - .05
    kv = ease_out_back((t + .02) / .35); dan_sp(im, THE(480), 365, 720 + 8 * math.sin(t * 2.6), 3 * math.sin(t * 2), kv)
    hb = B(im, 165, 1300, 345, t, "happy" if t < g else ("laugh" if t < b2 else "smug"), arms=(20, 100 + 8 * math.sin(t * 7)), face=0, turn=1); sep(im, 560, 1300, 340, t, "normal" if t < g else ("brave" if t < up else "dizzy"), arms=(40, 45), turn=-1, look=(-2, -1) if t < g else (0, 0), rot=3 * math.sin(t * 6), sq=-.12 * max(0, 1 - abs(t - up - .08) / .12))
    d = ImageDraw.Draw(im); cart(d, 620, 560, .8, t) if t < g else may(im, 650, 640, 260, t, "cuoi", rot=8 * math.sin(t * 5), mieng="cuoi", ao=ao())
    if t > het: u = min(1, (t - het) / .3); don(im, 220 + 320 * u, 1000 - 60 * u - 220 * math.sin(math.pi * u), .5, 340 * u + 12 * (u == 1), "Bông")
    if t < g: label(im, "CHỌN ĐÚNG ĐỜI MÁY", 350, 368, C["red"], t, 54, -3, delay=luc(0, "đúng"))
    elif t > b2: label(im, "BÔNG CŨNG NGHỈ!", 360, 368, C["orange"], t, 60, 4, delay=ss[2])
    else: label(im, "GỬI SẾP HAY HÀNH CAMERA!", 360, 368, C["yellow"], t, 46, -4, delay=g + .4)
    d = ImageDraw.Draw(im); arrow_down(d, 362, 1085, t); small_caption(im, "Ảnh và thông tin theo mô tả của shop", 360, 440, t, .3); return im
SC = [S0, S1, S2, S3, S4, S5, S6, S7]
if __name__ == "__main__": run()
