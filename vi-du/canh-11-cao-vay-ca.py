"""Kính bảo vệ camera 2 tầng, bản "lau camera như cạo vảy cá". Học cách kể của video mẫu 22/12: hiểu lầm bựa ở hook,
sản phẩm có mặt mũi đứng xem từ khung hình đầu, mỗi câu một hình, công dụng nói bằng ẩn dụ, nói luôn giới hạn thật, cuối phim quay lại hàng xóm."""
import os
GOI = os.environ["GOI_SKILL"]; VD = os.environ["THU_MUC_VIDEO"]
TEN_PHU = "Dì Sáu"
NGHI = {(0, "cuoi"): .2, (1, 1): .3, (1, "cuoi"): .3, (2, 1): .6, (2, 2): .15, (2, "cuoi"): .2, (3, 1): .1, (3, 2): .25, (3, "cuoi"): .25, (4, 0): .3, (4, 1): .2, (4, 2): .35, (4, "cuoi"): .25,
        (5, 1): .1, (5, 2): .1, (5, "cuoi"): .3, (6, 1): .2, (6, "cuoi"): .3, (7, 0): .35, (7, 1): .2, (7, 2): .1, (7, "cuoi"): .3, (8, 1): .4, (8, "cuoi"): .35, (9, "cuoi"): 1.1}
CHUYEN = {1: "lia", 2: "cat", 3: "cat", 4: ("tron", {"x": 360, "y": 700}), 5: "cat", 6: "lia", 7: "cat", 8: ("tron", {"x": 200, "y": 900}), 9: "lia"}
NHAC = {0: "bua", 2: "vui", 3: "cang", 4: "hung", 5: "bua", 7: "cang", 8: "vui", 9: "bua"}
AN_PHU_DE = {(0, 0)}
MEME = [(0, 0, ("cuoi", .02), "dap", .4, 380, 600), (2, 1, -.42, "chop", .22), (2, 2, 0, "dap", .35, 180, 950), (3, 3, "bốc", "dap", .35, 360, 800), (5, 2, "nhúng", "dap", .35, 420, 850), (7, 0, -.3, "xam", .45, 360, 760), (7, 1, ("cuoi", .02), "xam", .4, 480, 900), (9, 1, ("cuoi", .55), "dap", .4, 540, 900)]
TIENG = [(0, 0, 0, "rop"), (0, 0, .35, "rop", .8), (0, 0, "nồi", "keng"), (0, 0, ("cuoi", .02), "boom"),
         (1, 0, 0, "rop"), (1, 0, .4, "rop"), (1, 0, .8, "rop"), (1, 0, "tưởng", "nghi", .8), (1, 0, "vảy", "quac"), (1, 1, -.2, "chuong"), (1, 1, ("cuoi", .05), "ngo"),
         (2, 0, 0, "lap_lanh", .7), (2, 1, -.42, "chup"), (2, 1, 0, "quay_so"), (2, 1, ("cuoi", .02), "dun_dun", .8), (2, 2, 0, "set"), (2, 2, ("cuoi", .05), "g_que"),
         (3, 0, "gà", "slurp"), (3, 0, "áo", "bum"), (3, 1, "trượt", "huyt_len"), (3, 1, ("cuoi", .0), "hihi"), (3, 2, 0, "vut"), (3, 3, "bốc", "buzz"), (3, 3, ("cuoi", .05), "quac"),
         (4, 0, -.3, "thien_than"), (4, 0, "tầng", "tada", .7), (4, 1, 0, "slurp", .7), (4, 2, 0, "len_cap", .8), (4, 2, "trượt", "huyt_xuong"), (4, 2, "khỏe", "lap_lanh"),
         (5, 0, "AR", "ding"), (5, 1, "phở", "ruc", .7), (5, 2, 0, "whoosh"), (5, 2, "nhúng", "boom", .8), (5, 2, "cuoi", "nuoc", .8),
         (6, 0, "Sapphire", "lap_lanh"), (6, 0, "chín", "ding"), (6, 0, "bảy!", "bup"), (6, 1, 0, "don", .7), (6, 1, "nghề", "bonk"),
         (7, 0, -.3, "vo"), (7, 0, "ráng", "vi_cam"), (7, 1, "răng", "rop"), (7, 2, 0, "g_oi_doi_oi"), (7, 2, "đồ", "ding"),
         (8, 0, "lau", "vut", .6), (8, 0, "êm", "lap_lanh"), (8, 1, -.3, "chuong"), (8, 1, ("cuoi", .1), "de"),
         (9, 0, "giỏ", "kaching"), (9, 0, "đúng", "ding"), (9, 1, "cạo", "rop"), (9, 1, ("cuoi", .1), "vut"), (9, 1, ("cuoi", .55), "bonk"), (9, 1, ("cuoi", .6), "boom", .8), (9, 1, ("cuoi", .75), "g_cuoi", .8)]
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
def ro(im, x, y, s=1.0, rot=0.0, ca=False):     # cái rổ của dì Sáu
    k = "ro%d" % ca
    if k not in _nv:
        o = "".join(_p(f"M{x} 128 Q{x-30} 60 {x+18} 40 Q{x+44} 74 {x+26} 128 Z M{x+18} 40 l-22 -26 h44 Z", m, 6) + _c(x + 6, 100, 5, "#2B2B33", 0) for x, m in ((96, "#8FB8CC"), (176, "#A8C7B0"))) if ca else ""
        _nv[k] = _svg(o + _c(150, 130, 124, "#B97F45", 7, 34) + _p("M26 132 Q44 250 110 256 H190 Q256 250 274 132 Q220 172 150 172 Q80 172 26 132 Z", "#E3B06A", 7) + "".join(_p(f"M{150+a*118} 158 L{150+a*62} 250", s="#B97F45", v=5) for a in (-.75, -.45, -.15, .15, .45, .75)) + _p("M42 186 Q150 232 258 186 M58 216 Q150 252 242 216", s="#B97F45", v=5), 300, 300)
    n = int(300 * s); dan_sp(im, _nv[k].resize((n, n), Image.BILINEAR), x, y, rot)
def ga_ran(im, x, y, s, rot=0.0):
    if "garan" not in _nv: _nv["garan"] = _svg(_p("M168 176 L226 236 Q250 226 252 246 Q256 262 236 262 Q236 280 218 274 Q206 266 214 250 L156 192 Z", "#FFF3E0", 6) + _p("M60 70 Q110 16 168 62 Q214 110 184 182 Q160 206 120 186 Q40 160 60 70 Z", "#D98A3A", 7) + "".join(_c(a, b, 9, "#F0B25E", 0) for a, b in ((92, 84), (128, 66), (150, 112), (108, 128), (142, 156), (84, 116))), 300, 300)
    n = int(300 * s); dan_sp(im, _nv["garan"].resize((n, n), Image.BILINEAR), x, y, rot)
def to_pho(im, x, y, w, t):
    d = ImageDraw.Draw(im); K = INK5; h = w * .5; d.chord((x - w / 2, y - h * .9, x + w / 2, y + h), 0, 180, fill=(250, 250, 246), outline=K, width=6); d.arc((x - w * .42, y - h * .5, x + w * .42, y + h * .72), 25, 155, fill=(62, 119, 182), width=8); d.ellipse((x - w / 2, y - h * .2, x + w / 2, y + h * .3), fill=(233, 196, 120), outline=K, width=6)
    for q in range(5): X = x - w * .3 + q * w * .15; d.arc((X - 34, y - h * .06, X + 34, y + h * .2), 0, 200, fill=(255, 250, 236), width=7)
    for X, m in ((-.2, (190, 96, 80)), (.08, (190, 96, 80)), (.25, (98, 176, 84)), (-.05, (98, 176, 84))): d.ellipse((x + X * w - 24, y - h * .05, x + X * w + 24, y + h * .12), fill=m, outline=K, width=3)
def khoi(im, x, y, t, r=1.0):                  # khói nóng
    L = Image.new("RGBA", (300, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for q in range(7): u = (t * .45 + q / 7) % 1; X = 150 + 60 * math.sin(q * 2.3 + t * 1.5); R = 22 + 40 * u; Y = 400 - 330 * u; d.ellipse((X - R, Y - R, X + R, Y + R), fill=(255, 255, 255, int(150 * (1 - u))))
    dan_sp(im, L, x, y - 200 * r, 0, r)
def bua(im, x, y, s, rot=0.0):
    if "bua" not in _nv: _nv["bua"] = _svg(_r(136, 90, 28, 200, "#C98F5C", 8, 6) + _r(70, 34, 160, 74, "#8F99A6", 12, 7) + _r(82, 44, 60, 12, "#C9D1DA", 5, 0), 300, 300)
    n = int(300 * s); dan_sp(im, _nv["bua"].resize((n, n), Image.BILINEAR), x, y, rot)
def khoanh(im, x, y, rx, ry, k):               # khoanh đỏ vẽ tay
    if k > 0: d = ImageDraw.Draw(im); [d.arc((x - rx - q, y - ry - q, x + rx + q, y + ry + q), -100 + q * 4, -100 + 372 * min(1, k), fill=(226, 40, 50), width=9) for q in (0, 5)]
def rot_(d, x, y, t, n=5, r=(80, 150)):        # tia ma sát
    for q in range(n): a = q / n * 6.283 + math.sin(t * 20) * .3; d.line((x + r[0] * math.cos(a), y + r[0] * math.sin(a), x + r[1] * math.cos(a), y + r[1] * math.sin(a)), fill=(255, 214, 64), width=11)
def tuong(im, t, vach=405):                    # nhà hàng xóm sát vách
    d = ImageDraw.Draw(im); d.rectangle((vach, -62, 870, 950), fill=(122, 176, 190)); [d.rectangle((x, -62, x + 26, 950), fill=(134, 188, 201)) for x in range(vach + 30, 870, 62)]; d.rectangle((vach, 950, 870, 1540), fill=(92, 138, 152)); d.rectangle((vach, 928, 870, 950), fill=(70, 108, 122), outline=INK5, width=4)
    d.rounded_rectangle((520, 470, 610, 560), 8, fill=(255, 246, 226), outline=INK5, width=5); d.text((565, 515), "CÁ", font=font(44), fill=C["red"], anchor="mm")
    d.rectangle((vach - 14, -70, vach + 14, 1545), fill=(196, 134, 82), outline=INK5, width=5); [d.line((vach - 12, y, vach + 12, y), fill=INK5, width=3) for y in range(-20, 1540, 60)]
def di_sau(im, x, y, sz, t, mood, arms, **k):
    h = A(im, x, y, sz, t, mood, arms=arms, **k); non_la(im, x, y - sz * 1.25, sz / 310, -4); return h

def chum_lau(im, x, y, h, t, mit, mat="nham", toc=17, bien=62, rot=6, sach=False, ao_=(), co=.62, mieng="meo"):   # điện thoại đang bị chà
    g = may(im, x, y, h, t, mat, rot=rot + 2.5 * math.sin(t * toc), mieng=mieng, ao=ao_); a, b = g(84, 88); dx = bien * math.sin(t * toc); X, Y = a + dx, b + bien * .35 * math.cos(t * toc * .5)
    tay_gau(im, mit[0], mit[1], X + 26, Y + 26, 50, "M"); gie(im, X, Y, co, 14 * math.sin(t * toc), sach); return X, Y

def S0(t, ss):    # hook: Mít chà camera rột rột như chà nồi
    im = khung(); nen(im, "phong", t + 1); het = SENT[0][0][0] + SENT[0][0][1]
    M(im, 545, 1245, 325, t, "brave", arms=(60, 40), face=0, turn=-1, look=(-2, -1), rot=4 * math.sin(t * 17))
    X, Y = chum_lau(im, 400, 740, 500, t, (505, 1000), toc=24 if t < het else 2, bien=66); d = ImageDraw.Draw(im); rot_(d, X, Y, t, 7, (100, 168)); mo_hoi(d, 520, 640, t, 1.4)
    h, q = nhay(t, .1, .35, .3); hb = B(im, 160, 1245, 310, t, "angry", arms=(30, 118), face=0, turn=1, look=(2, -2), hop=h, sq=q, rot=3 * math.sin(t * 12)); cam_mat(im, (hb[1][0] - 2, hb[1][1] + 10), 225, t, "so", (1, -1), -6 + 5 * math.sin(t * 14))
    if t < SC_LEN[0] - .06: chu_hook(im, [("LAU CAMERA", C["white"]), ("HAY CẠO NỒI?!", C["yellow"])], t, 205, 0, 104)
    return may_quay(im, 1 + .015 * t, 380, 720)

def S1(t, ss):    # sát vách: dì Sáu tưởng nhà kế bên cạo vảy cá
    im = khung(); nen(im, "phong", t + 4); tuong(im, t); qua = ss[1] - .3; tg = luc(0, "tưởng")
    M(im, 205, 1230, 285, t, "brave" if t < qua else "shock", arms=(40, 60), face=0, turn=0, look=(0, -1) if t < qua else (2, -1), rot=4 * math.sin(t * 20) if t < qua else 0)
    if t < qua: X, Y = chum_lau(im, 225, 770, 330, t, (300, 1010), toc=26, bien=48, co=.46); d = ImageDraw.Draw(im); rot_(d, X, Y, t, 6, (74, 124))
    else: may(im, 225, 790, 330, t, "so", rot=6, look=(1, 0), mieng="so")
    dan_sp(im, the_mat(165, "so" if t < qua else "cuoi", (1, 0), t), 78, 760, -6)
    x = kf(t, (tg - .4, 900), (tg, 560), (qua, 560), (qua + .25, 530)); nghe = t < qua
    hm = di_sau(im, x, 1220, 285, t, "shock" if nghe else "love", (118, 30) if nghe else (110, 40), face=0, turn=-1, look=(-2, 0), rot=-6 if nghe else 5 * math.sin(t * 9))
    if nghe and t > tg: d = ImageDraw.Draw(im); [d.arc((425 - r, 860 - r, 425 + r, 860 + r), -40, 40, fill=(255, 255, 255), width=8) for r in (30 + (t * 90) % 40, 70 + (t * 90) % 40)]
    if not nghe: ro(im, hm[0][0] + 6, hm[0][1] + 14, .58, 6 * math.sin(t * 9)); bong_noi(im, "Bán dì một ký!", 520, 600, t, luc(1, "Bán"), 36, (.3, 1))
    for q, (a, b, m) in enumerate(((150, 420, "yellow"), (290, 500, "orange"), (140, 575, "red"))): label(im, "RỘT!", a, b, C[m], t, 60, (-6, 5, -4)[q], delay=.05 + q * .38) if t < qua else None
    if t > tg and nghe: label(im, "TƯỞNG CẠO VẢY CÁ?", 420, 372, C["red"], t, 50, -3, delay=tg + .3)
    elif not nghe: label(im, "HÀNG XÓM XÁCH RỔ QUA", 370, 372, C["green"], t, 48, -3, delay=qua + .1)
    return im

def S2(t, ss):    # chụp Bông ra cái bánh bao
    im = khung(); nen(im, "hem", t + 2); chup = ss[1] - .42; gian = ss[2] - .05
    if "bao" not in _nv:   # ảnh nhòe thật sự lấy từ hình Bông
        q = Image.new("RGBA", (W, H)); nen(q, "hem", 1.0); B(q, 360, 1165, 440, 1.0, "happy", arms=(0, 0), face=0); q = q.crop((60, 560, 660, 1160)); b = q.resize((21, 21), Image.BOX).resize((600, 600), Image.BICUBIC).filter(ImageFilter.GaussianBlur(9)); _nv["bao"] = Image.blend(b, Image.new("RGBA", b.size, (245, 226, 180, 255)), .22)
    if t < chup:
        hb = B(im, 170, 1235, 315, t, "love" if t > luc(0, "Bông") else "happy", arms=(120, 112), face=0, turn=1, look=(1, 0), rot=5 * math.sin(t * 6)); cam_mat(im, hb[1], 200, t, "cuoi", (1, 0), 6)
        hm = M(im, 550, 1240, 310, t, "smug", arms=(112, 50), face=0, turn=-1, look=(-2, 0)); may_truoc(im, 430, 820, 330, 0, -6); d = ImageDraw.Draw(im); [sparkle(d, 430 + a, 760 + b, 26 * abs(math.sin(t * 5 + a)), C["yellow"]) for a, b in ((-90, -80), (95, 40))]
        label(im, "SẠCH BONG?!", 380, 425, C["yellow"], t, 64, -4, delay=.25); return may_quay(im, 1 + .03 * t, 360, 800)
    g = t > gian; h, q = nhay(t, gian, .4, 1.0)
    hb = B(im, 165, 1235, 300, t, "angry" if g else "shock", arms=(130, 130) if g else (20, 100), face=0, turn=1, look=(2, -2), hop=h, sq=q); cam_mat(im, hb[1], 175, t, "gian" if g else "so", (0, -1), 6 * math.sin(t * 12) * g)
    M(im, 560, 1235, 295, t, "panic" if g else "worry", arms=(110, 40), face=0, turn=-1, look=(-1, -2) if not g else (-2, 0))
    u = ease_out_back((t - chup - .08) / .35); tam_anh(im, _nv["bao"], 370, 655, 390, 4 + 1.5 * math.sin(t * 3), u, "BÁNH BAO NHÂN GÌ?"); khoi(im, 370, 640, t, .7) if u > .9 else None
    if g: label(im, "BÁNH BAO LÀ TUI ĐÓ!", 370, 390, C["red"], t, 56, -4, delay=gian + .15)
    else: label(im, "BÔNG ĐÂU MẤT TIÊU?", 370, 390, C["orange"], t, 52, 3, delay=ss[1] + .5)
    return im

def rink(im, t):  # mặt kính camera thành sân patin
    if "rink" not in _nv:
        o = _r(0, 0, W, H, "url(#a)", 0, 0) + _c(360, 640, 470, "#17181F", 0, 560) + _c(360, 640, 440, "#8F959D", 6, 528) + _c(360, 640, 400, "url(#b)", 6, 486) + _p("M130 420 Q210 270 370 250", s="#8FA2E8", v=20, them='opacity=".5"') + _p("M-20 950 H740 V1300 H-20 Z", "#BFE6F5", 7) + _p("M-20 950 H740", s="#fff", v=8) + "".join(_p(f"M{x} {y} q60 16 130 -4", s="#fff", v=6) for x, y in ((60, 1000), (330, 1030), (520, 990), (180, 1090), (470, 1130)))
        o += _r(210, 640, 300, 54, "#E2483D", 14, 6) + _chu(360, 678, 31, "SÂN PATIN MẶT KÍNH"); _nv["rink"] = _svg(o, defs=_lg("a", "#20264A", "#3A2E5C") + _lg("b", "#4A5AA8", "#2B3268", "#1C2148"))
    trai_nen(im, _nv["rink"]); d = ImageDraw.Draw(im)
    for q in range(14): x = -20 + q * 60; y = 455 + 26 * math.sin(q * 1.05) ** 2; d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=((255, 220, 80), (226, 72, 61), (98, 200, 130), (100, 180, 240))[(q + int(t * 5)) % 4], outline=INK5, width=3)
def truot(im, t, n=5, mat="cuoi", y=905, v=1.0):   # cát và mỡ trượt patin
    for q in range(n):
        a = t * (1.5 + .25 * q) * v + q * 1.9; x = 320 + 240 * math.sin(a); Y = y + 62 * (q % 2) - 26 * abs(math.sin(t * 5 + q)); r = 46 if q % 2 == 0 else 40; d = ImageDraw.Draw(im); s = 1 if math.cos(a) > 0 else -1
        [d.line((x - s * (60 + 22 * k), Y + 20 + 14 * k, x - s * (110 + 30 * k), Y + 20 + 14 * k), fill=(255, 255, 255), width=5) for k in range(2)]
        mini(im, x, Y, r, t, mat, (226, 190, 120) if q % 2 == 0 else (255, 200, 70), "vun" if q % 2 == 0 else "giot", .8, 16 * s, q)
        d = ImageDraw.Draw(im); [d.ellipse((x + k * r * .5 - 9, Y + r * 1.18, x + k * r * .5 + 9, Y + r * 1.18 + 18), fill=(226, 72, 61), outline=INK5, width=3) for k in (-1, 1)]
def S3(t, ss):    # vì sao mờ: gà rán, chùi áo, cát với mỡ mở hội trên mặt kính
    im = khung(); vo = ss[1] - .08
    if t < vo:
        nen(im, "phong", t + 9); ch = luc(0, "chùi"); a = t > ch - .1
        hm = M(im, 330, 1240, 400, t, "love" if not a else "smug", arms=(40, 112) if not a else (60, 40), face=0, look=(1, -1) if not a else (0, 1), acc=("phong",) if not a else (), rot=3 * math.sin(t * 9))
        if not a: ga_ran(im, hm[1][0] + 8, hm[1][1] - 74, .8, 8 * math.sin(t * 8)); label(im, "MỚI ĂN GÀ RÁN XONG", 360, 390, C["orange"], t, 52, -3, delay=luc(0, "gà"))
        else: x = 60 * math.sin(t * 20); gie(im, 330 + x * .4, 1050, .85, 8 * math.sin(t * 20)); tay_gau(im, 470, 1000, 370 + x, 1030, 54, "M"); label(im, "CHÙI VÔ ÁO!", 360, 390, C["red"], t, 66, -4, delay=ch)
        dan_sp(im, the_mat(210, "so" if a else "gian", (1, 0), t), 100, 800, -7 + 3 * math.sin(t * 10)); return may_quay(im, 1.02, 340, 800)
    rink(im, t); tay = ss[2] - .05; mang = ss[3] - .05; truot(im, t, 5 if t < tay else 6, "le_luoi" if t < tay else "cuoi", 880 if t < mang else 800)
    if t < tay: dan_sp(im, the_mat(215, "so", (-1, 1) if math.sin(t * 2) < 0 else (1, 1), t), 520, 700, 6 + 4 * math.sin(t * 9)); label(im, "MỠ + CÁT TRƯỢT PATIN", 360, 390, C["yellow"], t, 50, -3, delay=luc(1, "trượt")); bong_noi(im, "Đã quá!", 190, 690, t, luc(1, "vui"), 36, (.2, 1))
    else:
        Y = kf(t, (tay, 100), (tay + .4, 800), (mang, 780), (mang + .25, 640)); tay_gau(im, 420, -80, 360 + 40 * math.sin(t * 8), Y, 96, "M"); d = ImageDraw.Draw(im)
        for q in range(4): u = (t * 1.3 + q / 4) % 1; X = 330 + q * 26; d.ellipse((X - 9, Y + 60 + 130 * u - 12, X + 9, Y + 60 + 130 * u + 12), fill=(255, 200, 70), outline=INK5, width=3)
        if t < mang: label(im, "LAU BẰNG NGÓN TAY?", 360, 390, C["orange"], t, 52, 3, delay=tay + .2); dan_sp(im, the_mat(215, "so", (0, -1), t), 130, 720, -8)
        else: h, q = nhay(t, mang, .4, .8); hb = B(im, 180, 1245, 320, t, "angry", arms=(40, 128), face=0, turn=1, look=(2, -2), hop=h, sq=q); cam_mat(im, hb[1], 215, t, "gian", (0, -1), 6 * math.sin(t * 13)); label(im, "TAY CŨNG DÍNH MỠ GÀ!", 360, 390, C["red"], t, 50, -3, delay=mang + .15)
    return may_quay(im, 1.0, 360, 700)

def S4(t, ss):    # lộ hàng thật rồi gắn từng vòng
    im = khung(); lap = ss[1] - .1; xong = ss[2] - .15
    if t < lap:
        nen(im, "loto", t, .04); tia_nhan(im, max(0, 1 - t / .7), 360, 700, r=330, t=t); ba = luc(0, "Ba"); k = ease_out_back((t - .08) / .45); x = kf(t, (ba - .2, 350), (ba + .1, 235))
        dan_sp(im, THE(470), x, 690 + 7 * math.sin(t * 2.4), 4 * math.sin(t * 1.8), k); d = ImageDraw.Draw(im); [sparkle(d, x + a, 690 + b, 28 * abs(math.sin(t * 4 + a)), C["yellow"]) for a, b in ((-190, -180), (195, -120), (-190, 160))]
        for q in range(3):
            u = ease_out_back((t - ba - .1 - q * .22) / .3)
            if u > .03: dan_sp(im, anh_sp(SP, 170, VONG[q], 5), 500 + (q % 2) * 62, 540 + q * 145 + 6 * math.sin(t * 5 + q), 0, u); once(f"v{q}", "pop", t, ba + .1 + q * .22)
        B(im, 165, 1235, 270, t, "happy", arms=(20, 120), face=0, turn=1, look=(1, -2)); M(im, 560, 1235, 265, t, "love", arms=(60, 60), face=0, turn=-1, look=(-1, -2))
        label(im, "KÍNH CAMERA 2 TẦNG", 360, 362, C["green"], t, 54, -3, delay=luc(0, "Kính")); small_caption(im, "Ảnh thật, thông tin theo mô tả của shop", 360, 436, t, .4); return may_quay(im, kf(t, (0, 1.25), (.4, 1.0)), 360, 700)
    an = luc(1, "ấn"); g = [an + .05, an + .45, an + .85]; n = sum(t > q + .22 for q in g); nen(im, "caphe", t, .3); d = ImageDraw.Draw(im); d.rounded_rectangle((-40, 1030, 880, 1560), 20, fill=(196, 134, 82), outline=INK5, width=6); [d.line((-30, y, 870, y), fill=(168, 110, 64), width=4) for y in (1090, 1160, 1240)]
    hm = M(im, 575, 1235, 255, t, "normal" if t < xong else "love", arms=(40, 40), face=0, turn=-1, look=(-1, -2)); B(im, 125, 1235, 255, t, "happy" if t < xong else "laugh", arms=(20, 60), face=0, turn=1, look=(2, -1))
    diem = may(im, 455, 730, 620, t, "nham" if t < an else ("cuoi" if n == 3 else "mo"), rot=6, look=(-2, 0), mieng="cuoi", ao=ao(n)); dan_sp(im, the_mat(400, "cuoi" if t > xong else "mo", (1, 0), t), 140, 740, -7 + 1.5 * math.sin(t * 2))
    if t < an: x = 60 * math.sin(t * 12); a, b = diem(84, 88); gie(im, a + x, b, .5, x * .3, True)
    for q, t0 in enumerate(g):
        if t0 - .15 < t < t0 + .22: u = ease((t - t0 + .15) / .37); a, b = diem(*MAT_CAM[q]); x0, y0 = ((95, 690), (110, 830), (185, 760))[q]; dan_sp(im, anh_sp(SP, 120, VONG[q], 0), x0 + (a - x0) * u, y0 + (b - y0) * u - 150 * math.sin(math.pi * u), 200 * (1 - u), 1 + .5 * math.sin(math.pi * u))
        once(f"g{q}", "click", t, t0 + .2, 1.3)
        if t0 + .2 < t < t0 + .55: d = ImageDraw.Draw(im); a, b = diem(*MAT_CAM[q]); r = 50 + 160 * (t - t0 - .2); d.ellipse((a - r, b - r, a + r, b + r), outline=(255, 255, 255), width=7)
    if t > xong:   # cát, mỡ trượt trên nón rồi văng ra
        for q in range(4): u = ((t - xong) * .75 + q / 4) % 1; a, b = diem(-20 + 190 * u, 40 + 20 * math.sin(u * 9)); a += 190 * max(0, u - .7); b += 700 * max(0, u - .7) ** 1.5; mini(im, a, b, 30, t, "le_luoi" if u < .7 else "so", (226, 190, 120) if q % 2 else (255, 200, 70), "vun" if q % 2 else "giot", .9, 400 * max(0, u - .7), q)
    if t < an - .05: label(im, "1. LAU SẠCH BỤI", 330, 362, C["blue"], t, 56, -3, delay=ss[1])
    elif t < xong: label(im, "2. ẤN KHÍT TỪNG VÒNG", 360, 362, C["green"], t, 50, -3, delay=an)
    else: label(im, "TRƯỢT THÌ TRƯỢT TRÊN NÓN!", 360, 362, C["yellow"], t, 46, -3, delay=luc(2, "trượt"))
    return im

def S5(t, ss):    # chữ in thật trên tấm: AR + AF
    im = khung(); pho = ss[1] - .08; nhung = ss[2] - .05
    if t < pho:
        nen(im, "loto", t, .04); x, y = 350, 740; dan_sp(im, THE(560), x, y, 0, ease_out_back((t + .1) / .3)); q = 560 / 338; k = (t - luc(0, "AR") + .1) / .35; khoanh(im, x + (293 - 340) * q, y + (267 - 406) * q, 74, 40, k)
        u = ease((t - .15) / .3); B(im, 118, 1240, 260, t, "happy", arms=(20, 20), face=0, turn=1, look=(1, -2)); tay_gau(im, 218, 1130, 236 - 60 * (1 - u), 640 + 300 * (1 - u) + 6 * math.sin(t * 8), 56, "B"); M(im, 565, 1235, 270, t, "normal", arms=(30, 112), face=0, turn=-1, look=(-2, -2))
        s = luc(0, "chống"); label(im, "AR + AF", 330, 362, C["yellow"], t, 58, -4, delay=luc(0, "AR")) if t < s else label(im, "CHỐNG MỜ SƯƠNG", 340, 362, C["green"], t, 58, -3, delay=s); small_caption(im, "Ảnh thật, thông tin theo mô tả của shop", 360, 436, t, .3); return im
    nen(im, "caphe", t); d = ImageDraw.Draw(im); xb = kf(t, (nhung, -200), (nhung + .2, 160)); hm = M(im, 540, 1180, 330, t, "love" if t < nhung else "panic", arms=(112, 40), face=0, turn=-1, look=(-2, 1))
    d = ImageDraw.Draw(im); d.rounded_rectangle((-40, 1070, 880, 1560), 16, fill=(62, 119, 182), outline=INK5, width=6); to_pho(im, 330, 1040, 330, t)
    Y = kf(t, (pho, 700), (nhung - .1, 790), (nhung + .35, 830), (nhung + .6, 700)); may(im, 370, Y, 330, t, "mo" if t < nhung else "so", rot=-28 + 4 * math.sin(t * 7), look=(-1, 2), mieng="cuoi" if t < nhung else "so", ao=ao()); khoi(im, 330, 1010, t, 1.0)
    if t > nhung: hb = B(im, xb, 1235, 300, t, "angry", arms=(30, 118), face=0, turn=1, look=(2, -1)); cam_mat(im, hb[1], 190, t, "so", (1, 0), 7 * math.sin(t * 14)); label(im, "ĐỪNG NHÚNG VÔ TÔ!", 360, 380, C["red"], t, 56, -4, delay=luc(2, "đừng"))
    else: dan_sp(im, the_mat(210, "so", (1, 0), t), 110, 830, -6); label(im, "CHỤP TÔ PHỞ BỐC KHÓI", 360, 380, C["orange"], t, 48, 3, delay=ss[1] + .3)
    return im

def ngoc(im, x, y, s, t):       # viên sapphire
    if "ngoc" not in _nv: _nv["ngoc"] = _svg(_p("M70 40 H230 L286 116 L150 280 L14 116 Z", "#3E7BE0", 8) + _p("M14 116 H286 M70 40 L104 116 L150 280 L196 116 L230 40 M104 116 L150 40 L196 116", s="#A9CCFF", v=5) + _p("M70 40 L104 116 H14 Z", "#7FB0FF", 0) + _p("M70 40 H230 L286 116 L150 280 L14 116 Z", v=8), 300, 300)
    n = int(300 * s); dan_sp(im, _nv["ngoc"].resize((n, n), Image.BILINEAR), x, y, 4 * math.sin(t * 3)); d = ImageDraw.Draw(im); [d.ellipse((x + a * 30 * s * 1.6 - 13, y - 26 * s - 13, x + a * 30 * s * 1.6 + 13, y - 26 * s + 13), fill=(255, 255, 255), outline=INK5, width=4) for a in (-1, 1)]; [d.ellipse((x + a * 48 * s - 6, y - 26 * s - 4, x + a * 48 * s + 6, y - 26 * s + 8), fill=INK5) for a in (-1, 1)]; d.chord((x - 20, y - 8, x + 20, y + 24), 0, 180, fill=(184, 74, 90), outline=INK5, width=4)
def bang(im, x, y, chu, mau, k):
    if k <= .05: return
    L = Image.new("RGBA", (150, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(L); d.rectangle((68, 110, 82, 168), fill=(160, 106, 66), outline=INK5, width=3); d.rounded_rectangle((8, 6, 142, 122), 18, fill=(255, 255, 255), outline=INK5, width=6); d.text((75, 66), chu, font=font(96), fill=mau, anchor="mm"); dan_sp(im, L, x, y, 0, k)
def S6(t, ss):    # chấm điểm độ cứng, rồi Mít xách búa
    im = khung(); b_ = ss[1] - .1
    if t < b_:
        nen(im, "loto", t, .04); s1 = luc(0, "Sapphire"); d = ImageDraw.Draw(im); [(d.rounded_rectangle((x - 95, y, x + 95, 1080), 10, fill=m, outline=INK5, width=6)) for x, y, m in ((165, 860, (62, 119, 182)), (555, 950, (226, 172, 112)))]
        dan_sp(im, THE(400), 360, 660, 3 * math.sin(t * 2)); ngoc(im, 165, 780, .56, t); mini(im, 555, 885, 50, t, "cuoi" if t < luc(0, "bảy!") else "so", (226, 190, 120), "vun", .3, 0, 0)
        bang(im, 130, 610, "9", C["blue"] if "blue" in C else (40, 90, 200), ease_out_back((t - luc(0, "chín")) / .3)); bang(im, 580, 735, "7", C["red"], ease_out_back((t - luc(0, "bảy!")) / .3))
        B(im, 215, 1245, 210, t, "happy", arms=(20, 110), face=0, turn=1, look=(1, -2)); M(im, 480, 1245, 210, t, "normal", arms=(30, 30), face=0, turn=-1, look=(1, -2))
        label(im, "SHOP GHI PHỦ SAPPHIRE", 360, 362, C["green"], t, 48, -3, delay=.15) if t < s1 + .3 else label(im, "SAPPHIRE THIỆT 9 · CÁT 7", 360, 362, C["yellow"], t, 48, -3, delay=s1 + .3)
        small_caption(im, "Thang Mohs. Shop không ghi độ cứng lớp phủ", 360, 436, t, s1); return im
    nen(im, "cho", t); d = ImageDraw.Draw(im); K = INK5; cat = luc(1, "cất"); d.rounded_rectangle((150, 1050, 470, 1086), 8, fill=(226, 172, 112), outline=K, width=5); d.rectangle((180, 1086, 440, 1200), fill=(196, 134, 82), outline=K, width=5)
    hm = M(im, 530, 1235, 320, t, "brave" if t < cat else "worry", arms=(40, 130) if t < cat else (30, 60), face=0, turn=-1, look=(-2, 0)); bua(im, hm[1][0] - 20, hm[1][1] - 60, .85, (-20 + 18 * math.sin(t * 13)) if t < cat else 60)
    dan_sp(im, the_mat(300, "so", (1, -1), t), 310, 890, 4 * math.sin(t * 26)); d = ImageDraw.Draw(im); mo_hoi(d, 400, 760, t, 1.2)
    hb = B(im, 145, 1240, 300, t, "angry", arms=(30, 124), face=0, turn=1, look=(2, -1), rot=4 * math.sin(t * 11)); label(im, "LỚP PHỦ THÔI NHA!", 340, 385, C["orange"], t, 58, -4, delay=luc(1, "lớp")) if t < cat else label(im, "CẤT ĐỒ NGHỀ!", 360, 385, C["red"], t, 72, -4, delay=cat); bong_noi(im, "Cứu tui!", 290, 660, t, b_ + .3, 36, (.2, 1))
    return im

def S7(t, ss):    # giới hạn thật + đồ tháo có sẵn trên tấm
    im = khung(); r_ = ss[0] - .3; can = ss[1] - .1; th = ss[2] - .05; nen(im, "nha", t)
    if t < can:
        roi = min(1, t / max(.1, r_)); mh = luc(0, "màn")
        hm = M(im, 570, 1235, 290, t, "shock" if t < mh else "cry", arms=(120, 120), face=0, turn=-1, look=(-2, 0)); hb = B(im, 145, 1235, 285, t, "worry" if t < mh else "smug", arms=(20, 110), face=0, turn=1, look=(2, -1)); cam_mat(im, hb[1], 180, t, "mo", (1, -1), 4)
        if t < r_: may(im, 360, 300 + 480 * roi ** 2, 380, t, "so", rot=200 * (1 - roi), mieng="so", ao=ao())
        else: may(im, 235, 690, 400, t, "cuoi", rot=-6, mieng="xiu", ao=ao()); may_truoc(im, 480, 690, 400, min(1, (t - r_) / .12), 6); d = ImageDraw.Draw(im); cham_than(d, 480, 560, t, r_, 1.0, "RẮC!"); label(im, "CAMERA: CÓ NÓN", 200, 872, C["green"], t, 31, -3, delay=luc(0, "camera,")); label(im, "MÀN HÌNH: HÔNG!", 520, 900, C["red"], t, 33, 3, delay=mh)
        label(im, "NÓI TRƯỚC CHO CHẮC", 360, 385, C["yellow"], t, 52, -3, delay=ss[0] + .2); return may_quay(im, 1.0, 360, 700, rung(t, r_, .4, 20))
    if t < th:
        hm = M(im, 400, 1240, 400, t, "brave", arms=(100, 100), face=0, look=(0, -1), rot=4 * math.sin(t * 22)); may(im, 390, 990, 300, t, "so", rot=82 + 5 * math.sin(t * 22), mieng="so", ao=ao()); d = ImageDraw.Draw(im); rot_(d, 330, 960, t, 5, (120, 165)); dan_sp(im, the_mat(210, "so", (1, 0), t), 110, 800, -6 + 4 * math.sin(t * 14))
        label(im, "CẠY BẰNG RĂNG?!", 360, 390, C["orange"], t, 62, 3, delay=luc(1, "cạy")); return im
    x, y = 340, 740; dan_sp(im, THE(560), x, y, 0, ease_out_back((t - th + .1) / .3)); q = 560 / 338; k = (t - luc(2, "đồ") + .1) / .35; khoanh(im, x + (375 - 340) * q, y + (266 - 406) * q, 96, 62, k)
    d = ImageDraw.Draw(im); hb = B(im, 135, 1240, 270, t, "angry" if t < th + .8 else "smug", arms=(20, 124), face=0, turn=1, look=(2, -2)); M(im, 570, 1240, 270, t, "dizzy", arms=(30, 60), face=0, turn=-1, look=(-2, -2))
    label(im, "ĐỒ THÁO CÓ SẴN NÈ!", 350, 375, C["green"], t, 56, -3, delay=luc(2, "đồ")); small_caption(im, 'Trên tấm in: "LENS REMOVAL TOOL"', 360, 446, t, luc(2, "đồ")); return im

def S8(t, ss):    # quay lại vách nhà: êm ru, dì Sáu hụt cá
    im = khung(); nen(im, "phong", t + 14); tuong(im, t); q = ss[1] - .3
    M(im, 205, 1230, 285, t, "happy", arms=(40, 60), face=0, look=(0, -1) if t < q else (2, 0)); chum_lau(im, 225, 770, 330, t, (300, 1010), "cuoi", 3.2, 40, sach=True, ao_=ao(), co=.4, mieng="cuoi"); d = ImageDraw.Draw(im); [sparkle(d, 225 + a, 690 + b, 26 * abs(math.sin(t * 4 + a)), (255, 255, 255)) for a, b in ((-90, -40), (100, 60), (60, -110))]
    dan_sp(im, the_mat(165, "cuoi", (1, 0), t), 78, 760, -6)
    x = kf(t, (0, 565), (q, 565), (q + .3, 535)); hm = di_sau(im, x, 1220, 285, t, "worry" if t < q else "cry", (118, 30) if t < q else (100, 40), face=0, turn=-1, look=(-2, 0)); ro(im, hm[0][0] + 30, hm[0][1] - 26 + (40 if t < q else 0), .6, 3 * math.sin(t * 2))
    if t < q: label(im, "ÊM RU!", 230, 400, C["green"], t, 72, -4, delay=luc(0, "êm")); bong_noi(im, "Sao im re?", 545, 640, t, .5, 34, (.2, 1))
    else: label(im, "DÌ SÁU HỤT CÁ", 400, 385, C["blue"], t, 58, -3, delay=ss[1] + .2)
    return im

def S9(t, ss):    # chốt đơn ở sạp, cái rổ bay lên đầu Mít
    im = khung(); nen(im, "hem", t + 8); g = ss[1] - .1; het = SENT[9][1][0] + SENT[9][1][1]; up = het + .55; sap(im, 190, 1175, 330, t, THE(128))
    B(im, 185, 1140, 290, t, "happy" if t < g else "laugh", arms=(20, 100 + 8 * math.sin(t * 7)), face=0, turn=1); sap_quay(im, 190, 1175, 330, THE(80))
    kv = ease_out_back((t - .05) / .4); dan_sp(im, THE(370) if t > .1 else THE(370), 470, 640 + 8 * math.sin(t * 2.6), 5 + 3 * math.sin(t * 2), kv); M(im, 560, 1215, 300, t, "normal" if t < g else ("brave" if t < up else "dizzy"), arms=(30, 45), face=0, turn=-1, look=(-2, -1) if t < g else (0, 0), rot=3 * math.sin(t * 6), sq=-.12 * max(0, 1 - abs(t - up - .08) / .12))
    may(im, 630, 1110, 205, t, "cuoi", rot=12, ao=ao(), mieng="cuoi")
    if t > het + .1: u = min(1, (t - het - .1) / .45); ro(im, -60 + 620 * u, 760 + 95 * u - 330 * math.sin(math.pi * u), .85, 540 * u); d = ImageDraw.Draw(im); bong_noi(im, "Trả rổ cho dì!", 420, 690, t, up + .1, 36, (1, 1)) if t > up else None
    d = ImageDraw.Draw(im)
    if t < g: cart(d, 640, 520, .7, t); label(im, "CHỌN ĐÚNG ĐỜI MÁY", 350, 372, C["red"], t, 52, -3, delay=luc(0, "đúng"))
    else: label(im, "GỬI ĐỨA HAY CẠO VẢY CÁ!", 360, 372, C["yellow"], t, 48, -4, delay=g + .5)
    arrow_down(d, 70, 1075, t); small_caption(im, "Ảnh và thông tin theo mô tả của shop", 360, 440, t, .5); return im
SC = [S0, S1, S2, S3, S4, S5, S6, S7, S8, S9]
if __name__ == "__main__": run()
