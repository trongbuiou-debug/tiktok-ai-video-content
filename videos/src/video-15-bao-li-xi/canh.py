"""Bao lì xì Tết Đinh Mùi 2027, bản 1 phút: "Vụ tờ năm trăm đi lạc". Kiểu hook: phim lệch thể loại (trinh thám).
Cú lật: mật mã bao nào nhiều tiền bị tụi nhỏ biết hết, đứa nào cũng đòi bao dê vàng."""
import os
GOI = os.environ["GOI_SKILL"]; VD = os.environ["THU_MUC_VIDEO"]
NGHI = {(0, 1): .25, (4, 1): .1, (7, 1): .15, (8, "cuoi"): .2}
CHOT = {(2, 1): (.75, 420, 900), (6, 0): (.65, 330, 900), (7, 1): (1.05, 360, 680)}
CHUYEN = {1: ("lao", {"x": 360, "y": 960}), 2: "cat", 3: "lia", 4: "cat", 5: "cat", 6: "lia", 7: ("tron", {"x": 360, "y": 800}), 8: "cat"}
NHAC = {0: "cang", 1: "cang", 2: "bua", 3: "vui", 4: "hung", 5: "vui", 6: "bua", 7: "cang", 8: "vui"}
AN_PHU_DE = {(0, 0)}
MEME = [(0, 0, "lộn", "dap", .4, 330, 860), (2, 0, "hai", "chop", .2), (5, 1, "hình", "chop", .2)]
TIENG = [(0, 0, 0, "bao_dong", .7), (0, 0, "Tờ", "dun_dun", .7), (0, 0, "lộn", "huyt_xuong", .7), (0, 0, ("cuoi", 0), "boom"), (0, 1, "một", "ding", .7), (0, 1, "mọi", "buzz", .6),
         (1, 0, 0, "nghi", .6), (1, 0, "xanh,", "lap_lanh", .7), (1, 0, "nhầm", "vut"), (1, 1, "bao", "vut"), (1, 1, "nhau,", "whoosh"), (1, 1, "bó", "ngo", .8),
         (2, 0, "dính", "chut"), (2, 0, "hai", "rop"), (2, 0, ("cuoi", 0), "quac"), (2, 1, "Tí", "hihi"), (2, 1, ("cuoi", .05), "bum", 1.2), (2, 1, ("cuoi", .35), "g_que"),
         (3, 0, "từng", "tic"), (3, 0, "tách", "vut", .8), (3, 0, ("cuoi", 0), "phich", .7), (3, 1, "một", "click"), (3, 1, "hai", "click"), (3, 1, ("cuoi", 0), "len_cap", .7),
         (4, 0, 0, "dung_dia", .7), (4, 0, "đếm", "tic"), (4, 0, ("cuoi", 0), "bonk"), (4, 1, -.1, "thien_than"), (4, 1, "Tết", "tada", .7), (4, 1, "mỗi", "pop"), (4, 1, "mệnh", "pop"), (4, 1, "giá", "pop"),
         (5, 0, "Một,", "ding"), (5, 0, "con", "pop"), (5, 0, "Phúc", "pop"), (5, 0, "vàng", "kaching", .7), (5, 1, "Hai,", "ding"), (5, 1, "hình", "chup", 1.2), (5, 1, "Ba,", "ding"), (5, 1, ("cuoi", -.1), "thud"),
         (6, 0, "sẵn", "boing"), (6, 0, ("cuoi", .05), "clink"), (6, 0, ("cuoi", .3), "de"), (6, 1, 0, "gay", .8), (6, 1, "mẫu", "click"), (6, 1, "số", "click"),
         (7, 0, 0, "tim", .7), (7, 0, "hai", "nghi", .6), (7, 1, "Ủa,", "set", .5), (7, 1, "đứa", "huyt_len"), (7, 1, ("cuoi", .05), "boom"), (7, 1, ("cuoi", .4), "g_ua_gi_vay"),
         (8, 0, "giỏ", "kaching"), (8, 0, "lộn,", "thang", .6), (8, 0, "giấu", "bup")]
exec(open(os.path.join(GOI, "scripts", "engine.py"), encoding="utf-8").read())
INK5 = C["ink"]; SP = "sp_01.png"; MO_TA = "Ảnh thật, thông tin theo mô tả của shop"; GIAY = "Tờ giấy ghi số: hình minh họa"
# bốn góc từng bao đo trên ảnh gốc 1254x1254: trên trái, dưới trái, dưới phải, trên phải
GOC = {"con": (874, 349, 890, 549, 975, 553, 987, 349), "loc": (265, 151, 277, 348, 371, 347, 377, 147), "vang": (867, 983, 889, 1191, 973, 1191, 979, 983)}
TEN = {"con": "20", "loc": "50", "vang": "500"}; BA = ("con", "loc", "vang")
GOC_ANH = Image.open(f"{VD}/anh/{SP}").convert("RGB")
@lru_cache(maxsize=80)
def bao(k, cao, mat=None, nh=False, lx=0):
    """Bao lì xì thật nắn thẳng từ ảnh shop. mat: thêm cặp mắt nhô phía trên, không che mặt bao."""
    cao = int(cao); w = int(cao * .53); a = GOC_ANH.transform((w * 2, cao * 2), Image.QUAD, GOC[k], Image.BICUBIC).resize((w, cao), Image.LANCZOS); r = cao * .11; t0 = int(r * 1.9) if mat else 0
    L = Image.new("RGBA", (w + 16, cao + 16 + t0), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if mat:
        for q in (-1, 1):
            x = L.width / 2 + q * r * 1.05; y = r * 1.2 + 3; z = r * (1.15 if mat == "so" else 1); d.ellipse((x - z, y - z, x + z, y + z), fill=(255, 255, 255), outline=INK5, width=4)
            if nh or mat == "cuoi": d.arc((x - r * .5, y - r * .4, x + r * .5, y + r * .6), 195, 345, fill=INK5, width=5)
            else: p = r * (.3 if mat == "so" else .46); X = x + lx * r * .28; d.ellipse((X - p, y - p, X + p, y + p), fill=INK5)
    d.rounded_rectangle((0, t0, w + 15, cao + 15 + t0), 12, fill=INK5); d.rounded_rectangle((3, t0 + 3, w + 12, cao + 12 + t0), 10, fill=(255, 255, 255))
    m = Image.new("L", (w, cao), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, cao - 1), 7, fill=255); L.paste(a, (8, t0 + 8), m); return L
def ve_bao(im, k, x, y, cao, t=0.0, mat=None, lx=0, rot=0.0, s=1.0): dan_sp(im, bao(k, int(cao), mat, mat == "mo" and t % 3.1 < .12, lx), x, y, rot, s)
@lru_cache(maxsize=40)
def _to(so, w, mat):
    """Tờ giấy màu ghi số, cố ý không giống tờ tiền thật."""
    h = int(w * .5); L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(L); mau = {"20": (92, 164, 214), "500": (84, 150, 208), "50": (224, 142, 150)}[so]
    d.rounded_rectangle((2, 2, w - 3, h - 3), 14, fill=mau, outline=INK5, width=5); f = font(int(h * .52)); d.text((w / 2, h * (.36 if mat else .52)), so, font=f, fill=(255, 255, 255), stroke_width=4, stroke_fill=INK5, anchor="mm")
    if mat:
        for q in (-1, 1): X = w / 2 + q * h * .2; d.ellipse((X - 6, h * .7 - 6, X + 6, h * .7 + 6), fill=INK5)
        d.arc((w / 2 - 11, h * .7, w / 2 + 11, h * .7 + 18), 20, 160, fill=INK5, width=4)
    return L
def to_so(im, so, x, y, w, rot=0.0, k=1.0, mat=True): dan_sp(im, _to(so, int(w), mat), x, y, rot, k)
def kinh(im, x, y, r=74, rot=0):     # kính lúp thám tử
    d = ImageDraw.Draw(im); a = math.radians(50 + rot); d.line((x + r * math.cos(a), y + r * math.sin(a), x + r * 2.1 * math.cos(a), y + r * 2.1 * math.sin(a)), fill=INK5, width=34); d.line((x + r * math.cos(a), y + r * math.sin(a), x + r * 2.05 * math.cos(a), y + r * 2.05 * math.sin(a)), fill=(150, 90, 50), width=22)
    d.ellipse((x - r, y - r, x + r, y + r), outline=INK5, width=20); d.ellipse((x - r + 5, y - r + 5, x + r - 5, y + r - 5), outline=(255, 214, 64), width=10); d.arc((x - r * .66, y - r * .66, x + r * .66, y + r * .66), 200, 260, fill=(255, 255, 255), width=8)
    return x + r * 1.9 * math.cos(a), y + r * 1.9 * math.sin(a)
def ban(im, y=1080):
    d = ImageDraw.Draw(im); d.rectangle((-40, y + 24, 880, 1560), fill=(166, 106, 66), outline=INK5, width=6); d.rounded_rectangle((-50, y, 890, y + 34), 10, fill=(214, 150, 96), outline=INK5, width=6)
def day_bang(im, y, t):              # dây vàng kiểu phim trinh thám
    d = ImageDraw.Draw(im); d.rectangle((-60, y - 27, 900, y + 27), fill=(255, 214, 64), outline=INK5, width=5); f = font(34)
    for q in range(4): d.text((-30 + q * 330 - (t * 40) % 330, y + 1), "ĐANG TÌM TỜ 500", font=f, fill=INK5, anchor="lm")
def buoc(im, n):
    d = ImageDraw.Draw(im)
    for q in range(3):
        x = 248 + q * 112
        if q < 2: d.line((x + 34, 452, x + 78, 452), fill=INK5, width=8)
        d.ellipse((x - 32, 420, x + 32, 484), fill=(67, 163, 94) if n > q + 1 else ((255, 206, 60) if n == q + 1 else (236, 232, 224)), outline=INK5, width=5)
        if n > q + 1: d.line((x - 15, 453, x - 3, 466, x + 17, 438), fill=(255, 255, 255), width=9, joint="curve")
        else: d.text((x, 452), str(q + 1), font=font(44), fill=INK5, anchor="mm")
def lung(im, x, y, h, cham, k=1.0):  # mặt sau bao, vẽ minh họa, có chấm bút chì
    w = h * .53; d = ImageDraw.Draw(im); d.rounded_rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), 14, fill=(206, 40, 48), outline=INK5, width=6); d.polygon([(x - w / 2 + 4, y - h / 2 + 4), (x + w / 2 - 4, y - h / 2 + 4), (x + w * .3, y - h * .3), (x - w * .3, y - h * .3)], fill=(176, 28, 38), outline=INK5)
    for q in range(cham): X = x + (q - (cham - 1) / 2) * 44; Y = y + h * .22; d.ellipse((X - 14, Y - 14, X + 14, Y + 14), fill=(255, 246, 226), outline=INK5, width=4)
def but(im, x, y):
    d = ImageDraw.Draw(im); p = [(x, y), (x + 34, y - 60), (x + 124, y - 214), (x + 164, y - 190), (x + 74, y - 38)]; d.polygon([p[1], p[2], p[3], p[4]], fill=(255, 206, 60), outline=INK5); d.line(p + p[:1], fill=INK5, width=6, joint="curve"); d.polygon([p[0], p[1], p[4]], fill=(250, 226, 190), outline=INK5); d.ellipse((x - 5, y - 8, x + 9, y + 6), fill=INK5)
def anh_shop(cao=500): return anh_sp(SP, cao, None, 7, 40)

def S0(t, ss):    # hook: thám tử Mít xét năm cái bao y chang nhau
    im = khung(); nen(im, "nha", t); s1 = ss[1] - .08; n = luc(0, "lộn")
    M(im, 250, 1075, 400, t, ("angry" if t < n else "panic") if t < s1 else "worry", arms=(40, 60) if t < s1 else (30, 110), face=0, turn=1 if t < s1 else 2, look=(math.sin(t * 3) * 2, 1) if t < s1 else (2, 0), rot=3 * math.sin(t * 12) if t > n else 0)
    B(im, 560, 1070, 350, t, "normal" if t < s1 else "smug", arms=(20 if t < s1 else 104, 20), face=0, turn=-1, look=(-2, 0)); ban(im, 1088)
    x = kf(t, (0, 200), (.9, 520), (1.8, 200), (2.8, 480), (3.6, 330))
    for q in range(5):
        X = 82 + q * 138; g = abs(x - X) < 75 and t < s1; run_ = 5 * math.sin(t * 38 + q) if g or t > s1 else 0
        if q == 3: to_so(im, "500", X + 34, 900 + 6 * math.sin(t * 6), 120, 62, 1, False)
        ve_bao(im, "vang", X + run_, 985, 190, t + .5 + q * .4, "so" if g or n < t < s1 else "mo", 1 if x > X else -1, run_ * .4)
    if t < s1: hx, hy = kinh(im, x, 950, 78); tay_gau(im, 330, 1150, hx, hy, 40, "M")
    day_bang(im, 1150, t)
    if t < s1: chu_hook(im, [("TỜ 500 LỘN", C["white"]), ("VÔ BAO 20!!!", C["yellow"])], t, 205, 0, 104)
    else: label(im, "MỘT KIỂU BAO = DỄ LỘN", 360, 392, C["red"], t, 56, -3, delay=luc(1, "một"))
    return may_quay(im, 1 + .008 * t, 360, 760, rung(t, n, .3, 16))

def S1(t, ss):    # vì sao: cùng tông xanh, rồi bị xáo trong bao y chang nhau
    im = khung(); nen(im, "nha", t + 5, .3); s1 = ss[1] - .06; nh = luc(0, "nhầm")
    B(im, 150, 1290, 340, t, "normal" if t < s1 else "laugh", arms=(20, 118) if t < s1 else (20, 30), face=0, turn=1, look=(2, -2)); M(im, 560, 1290, 350, t, "shock" if t < s1 else "dizzy", arms=(50, 50), face=0, turn=-1, look=(-2, -2), rot=0 if t < s1 else 8 * math.sin(t * 7))
    if t < s1:
        u = ease((t - nh) / .35); a, b = 200 + 320 * u, 520 - 320 * u; z = 60 * math.sin(math.pi * u)
        to_so(im, "20", a, 640 - z + 6 * math.sin(t * 4), 290, -5, ease_out_back((t + .1) / .3)); to_so(im, "500", b, 640 + z + 6 * math.sin(t * 4 + 2), 290, 5, ease_out_back((t + .02) / .3)); ve_bao(im, "vang", 360, 860, 210, t, "so" if t > nh else "mo", 0)
        label(im, "CÙNG TÔNG XANH", 360, 400, C["blue"], t, 62, -3, delay=luc(0, "cùng")) if t < nh else label(im, "CẦM NHẦM LIỀN!", 360, 400, C["red"], t, 64, 3, delay=nh); small_caption(im, GIAY, 360, 474, t, .2)
    else:
        v = t - s1
        for q in range(3): a = v * 5.2 + q * 2.094; ve_bao(im, "vang", 350 + 190 * math.cos(a), 700 + 50 * math.sin(a), 290 + 30 * math.sin(a), t, "so", 0, 6 * math.sin(a))
        label(im, "BAO NÀO LÀ 500???", 360, 400, C["orange"], t, 62, -3, delay=luc(1, "bao"))
    return im

def S2(t, ss):    # tiền mới dính nhau; thằng Tí nịnh
    im = khung(); nen(im, "nha", t + 9, .3); s1 = ss[1] - .06; h = luc(0, "hai")
    if t < s1:
        B(im, 150, 1290, 340, t, "normal" if t < h else "shock", arms=(20, 118), face=0, turn=1, look=(2, -2)); M(im, 560, 1290, 350, t, "normal" if t < h else "shock", arms=(60, 40), face=0, turn=-1, look=(-2, -2))
        u = ease_out_back((t - h) / .35) if t > h else .05 * math.sin(t * 9) * (t > luc(0, "dính")); ve_bao(im, "vang", 565, 700, 240, t, "mo" if t < h else "so", -1, 6); to_so(im, "500", 270 + 40 * u, 770 + 0 * u, 330, 7 * u); to_so(im, "500", 270 - 30 * u, 740 - 150 * max(0, u), 330, -7 * u)
        label(im, "TIỀN MỚI HAY DÍNH NHAU", 360, 396, C["orange"], t, 54, -3, delay=luc(0, "tiền")) if t < h else label(im, "RA HAI TỜ LUÔN!", 360, 396, C["red"], t, 64, 3, delay=h); small_caption(im, "Nguồn: Ngân hàng Trung ương Anh, tiền polymer mới", 360, 472, t, .3)
        return im
    M(im, 300, 1230, 460, t, "smug", arms=(30, 96), face=0, turn=1, look=(2, 1), rot=2 * math.sin(t * 3)); mini(im, 590, 1010 - 22 * abs(math.sin(t * 7)), 78, t, "cuoi", (255, 214, 92), "tron", 1, 0, 1); ve_bao(im, "vang", 590, 830 - 22 * abs(math.sin(t * 7)), 170, t, "cuoi", 0, 5 * math.sin(t * 7))
    if not dang_chot(GT): bong_noi(im, "Anh Mít đẹp trai quá!", 420, 590, t, luc(1, "Tí"), 44, (3, 1))
    label(im, "TẾT NĂM NGOÁI", 360, 396, C["blue"], t, 56, -3, delay=s1 + .05); return im

def S3(t, ss):    # mẹo khỏi mua: xong từng xấp, chấm bút chì
    im = khung(); nen(im, "nha", t + 12, .3); s1 = ss[1] - .06
    if t < s1:
        B(im, 360, 1060, 360, t, "happy", arms=(60, 60), face=0, look=(0, 2)); ban(im, 1088); so = "20"
        for q, (k, x) in enumerate((("20", 110), ("50", 360), ("500", 610))):
            for z in range(3): to_so(im, k, x, 1060 - z * 16, 180, 0, 1, z == 2)
        v = t * 1.7; u = min(1, (v % 1) / .7); ve_bao(im, "vang", 590, 690, 260, t, "mo", -1); X, Y = kf(u, (0, 110), (1, 575)), kf(u, (0, 1010), (.5, 620), (1, 560)); to_so(im, "20", X, Y, 170, 20 * u, 1 - .35 * u) if u < 1 else None
        d = ImageDraw.Draw(im); [(d.rounded_rectangle((x - 52, 1010, x + 52, 1060), 12, fill=(255, 246, 226), outline=INK5, width=5), d.text((x, 1036), "CHỜ", font=font(34), fill=INK5, anchor="mm")) for x in (360, 610)]
        label(im, "XONG TỪNG XẤP MỘT", 360, 396, C["green"], t, 56, -3, delay=luc(0, "từng")) if t < luc(0, "tách") else label(im, "TÁCH TỪNG TỜ RA", 360, 396, C["yellow"], t, 58, 3, delay=luc(0, "tách")); return im
    a = luc(1, "một") + .1; b = luc(1, "hai") if False else luc(1, "chục,") + .15; c = b + .35
    lung(im, 200, 720, 400, int(t > a)); lung(im, 500, 720, 400, int(t > b) + int(t > c)); X, Y = (kf(t, (s1, 330), (a, 200), (a + .3, 200), (b, 478), (c, 522), (c + .4, 600)), kf(t, (s1, 900), (a, 808), (a + .25, 780), (b, 808), (b + .17, 780), (c, 808), (c + .4, 860)))
    B(im, 130, 1300, 300, t, "happy", arms=(20, 90), face=0, turn=1, look=(1, -2)); M(im, 590, 1300, 300, t, "shock" if t < c else "happy", arms=(50, 30), face=0, turn=-1, look=(-1, -2)); ve_bao(im, "vang", 360, 1080, 190, t, "cuoi", 0); but(im, X, Y)
    label(im, "1 CHẤM = 20", 190, 560, C["blue"], t, 40, -3, delay=a); label(im, "2 CHẤM = 50", 510, 560, C["orange"], t, 40, 3, delay=c)
    label(im, "MẸO KHỎI TỐN TIỀN", 360, 392, C["green"], t, 58, -3, delay=s1 + .05); small_caption(im, "Mặt sau bao: hình minh họa", 360, 462, t, s1 + .1); return im

def S4(t, ss):    # đếm chấm thì kỳ, nên lộ hàng
    im = khung(); s1 = ss[1] - .1
    if t < s1:
        nen(im, "hem", t); d_ = luc(0, "đếm"); B(im, 580, 1270, 330, t, "normal" if t < d_ else "laugh", arms=(40, 20), face=0, turn=-1, look=(-2, 0)); M(im, 200, 1270, 430, t, "smug" if t < d_ else "worry", arms=(30, 112), face=0, turn=1, look=(2, -1), rot=3 * math.sin(t * 5))
        f = math.cos(t * 5); ve_bao(im, "vang", 455, 790, 230, t, "so", 0, 10 * f) if t < luc(0, "lật") else lung(im, 455, 790, 250, 2); kinh(im, 455 + 14 * math.sin(t * 6), 845, 66) if t > d_ else None
        label(im, "KHOAN! ĐỂ CON ĐẾM CHẤM", 360, 396, C["orange"], t, 50, -3, delay=luc(0, "lật")); return im
    nen(im, "loto", t, .04); m = luc(1, "mỗi") - .1; tia_nhan(im, max(0, 1 - (t - s1) / .7), 360, 720, r=330, t=t)
    if t < m: dan_sp(im, anh_shop(500), 360, 715 + 6 * math.sin(t * 2.4), 1.5 * math.sin(t * 2), ease_out_back((t - s1 + .08) / .35))
    else: [ve_bao(im, k, 150 + q * 210, 700 + 8 * math.sin(t * 3 + q), 350, t, None, 0, (q - 1) * 5, ease_out_back((t - m - q * .16) / .3)) for q, k in enumerate(BA)]
    B(im, 120, 1300, 290, t, "happy", arms=(20, 120), face=0, turn=1, look=(1, -2)); M(im, 600, 1300, 290, t, "love", arms=(60, 60), face=0, turn=-1, look=(-1, -2))
    label(im, "BAO LÌ XÌ NĂM DÊ 2027", 360, 362, C["red"], t, 56, -3, delay=s1 + .12) if t < m else label(im, "MỖI MỆNH GIÁ MỘT KIỂU", 360, 362, C["green"], t, 54, 3, delay=m); small_caption(im, MO_TA, 360, 436, t, s1 + .2); return may_quay(im, 1 + .2 * max(0, 1 - (t - s1) / .4), 360, 700)

def S5(t, ss):    # ba bước
    im = khung(); nen(im, "nha", t + 3, .3); h2 = ss[1] - .06; h3 = luc(1, "Ba,") - .05; n = 1 if t < h2 else (2 if t < h3 else 3)
    if n == 1:
        for q, (k, tu) in enumerate(zip(BA, ("con", "Phúc", "vàng"))):
            g = luc(0, tu) - .1; x = 140 + q * 220; on_ = t > g; ve_bao(im, k, x, 690 - (14 * math.sin(min(1, (t - g) / .3) * math.pi) if on_ else 0), 340, t, None, 0, 0, 1 if on_ else .86)
            to_so(im, TEN[k], x, 900, 170, -4 + 4 * q, ease_out_back((t - g - .1) / .3)) if on_ else None
    elif n == 2:
        g = luc(1, "hình"); d = ImageDraw.Draw(im); d.rounded_rectangle((70, 520, 650, 940), 46, fill=(45, 45, 62), outline=INK5, width=6); d.rounded_rectangle((100, 548, 620, 912), 24, fill=(255, 246, 226), outline=INK5, width=4)
        for q, k in enumerate(BA): ve_bao(im, k, 190 + q * 170, 690, 220); to_so(im, TEN[k], 190 + q * 170, 846, 104, 0, 1, False)
        d = ImageDraw.Draw(im); e = 24 if t < g else 0; [d.line((x, y + sy * 50, x, y, x + sx * 50, y), fill=(230, 50, 60), width=9) for x, sx in ((118 + e, 1), (602 - e, -1)) for y, sy in ((566 + e, 1), (894 - e, -1))]
        loe(im, t, g, .3); label(im, "ĐỂ NHỚ", 560, 545, C["red"], t, 44, 8, delay=g + .12)
    else:
        for q, k in enumerate(BA):
            x = 140 + q * 220; y = kf(t, (h3 + q * .1, 200), (h3 + .3 + q * .1, 0)); [ve_bao(im, k, x + z * 9 - 9, 720 - z * 12 - y, 270) for z in range(3)]
            d = ImageDraw.Draw(im); d.rounded_rectangle((x - 95, 820, x + 95, 935), 14, fill=(226, 172, 112), outline=INK5, width=6); to_so(im, TEN[k], x, 878, 130, 0, 1, False)
    B(im, 120, 1300, 290, t, "happy", arms=(20, 100), face=0, turn=1, look=(2, -2)); M(im, 600, 1300, 290, t, "normal" if n < 3 else "brave", arms=(60, 40), face=0, turn=-1, look=(-2, -2))
    label(im, ("1. CHỌN KIỂU", "2. CHỤP LẠI KẺO QUÊN", "3. ĐỂ RIÊNG TỪNG XẤP")[n - 1], 360, 362, (C["blue"], C["orange"], C["green"])[n - 1], t, 54, -3, delay=(.02, h2, h3)[n - 1]); buoc(im, n); return im

def S6(t, ss):    # có sẵn tiền không? và nhắc coi kỹ mẫu
    im = khung(); s1 = ss[1] - .06; nen(im, "loto", t + 3, .1)
    if t < s1:
        M(im, 260, 1240, 450, t, "love" if t < luc(0, "trỏng") else "worry", arms=(30, 118), face=0, turn=1, look=(2, -1)); g = 14 * math.sin(t * 16); ve_bao(im, "vang", 520, 760, 270, t, None, 0, 180 + g); u = max(0, t - luc(0, "sẵn")); d = ImageDraw.Draw(im)
        for q in range(3): Y = 920 + 170 * ((u * .8 + q / 3) % 1); X = 520 + 26 * math.sin(t * 4 + q * 2); d.ellipse((X - 9, Y - 9, X + 9, Y + 9), fill=(236, 226, 206), outline=INK5, width=3)
        label(im, "TIỀN ĐÂU RA?", 360, 396, C["orange"], t, 60, -3, delay=luc(0, "sẵn")); return im
    k = luc(1, "mẫu"); sl = luc(1, "số"); dan_sp(im, anh_shop(470), 360, 705, 0, ease_out_back((t - s1 + .08) / .3)); d = ImageDraw.Draw(im)
    for q, (x, y) in enumerate(((245, 608), (475, 608), (245, 832), (475, 832))):
        if t > k + q * .12: d.ellipse((x - 112, y - 100, x + 112, y + 100), outline=(255, 230, 60), width=9)
    B(im, 120, 1300, 300, t, "smug", arms=(20, 120), face=0, turn=1, look=(2, -2)); M(im, 600, 1300, 290, t, "cry" if t < k else "normal", arms=(40, 40), face=0, turn=-1, look=(-2, -2))
    label(im, "KHÔNG KÈM TIỀN NHA", 360, 362, C["red"], t, 56, -3, delay=s1 + .05) if t < k else label(im, "COI KỸ MẪU, SỐ LƯỢNG", 360, 362, C["yellow"], t, 54, 3, delay=k); small_caption(im, MO_TA, 360, 436, t, s1 + .15); return im

def S7(t, ss):    # cú lật: tụi nhỏ biết mật mã
    im = khung(); nen(im, "nha", t + 6); s1 = ss[1] - .08; dv = luc(1, "đứa")
    if t < s1:
        M(im, 220, 1240, 420, t, "smug", arms=(30, 100), face=0, turn=2, look=(2, 0), acc=("kinh",)); B(im, 560, 1240, 380, t, "happy", arms=(60, 20), face=0, turn=-2, look=(-2, 0)); [ve_bao(im, k, 250 + q * 110, 580, 160, t, "mo", 0, (q - 1) * 8) for q, k in enumerate(BA)]
        for q in range(2):       # tụi nhỏ núp ló đầu
            if t > luc(0, "chỉ"): mini(im, 60 + q * 610, kf(t, (luc(0, "chỉ"), 1240), (luc(0, "chỉ") + .4, 1075)), 60, t, "cuoi", ((255, 214, 92), (255, 160, 180))[q], "tron", 0, 0, q)
        label(im, "BÍ MẬT HAI ĐỨA", 360, 396, C["blue"], t, 60, -3, delay=luc(0, "bí")); return im
    B(im, 190, 1120, 370, t, "shock", arms=(40, 124), face=0, turn=1, look=(2, -1), rot=3 * math.sin(t * 9)); M(im, 560, 1120, 380, t, "panic", arms=(110, 40), face=0, turn=-1, look=(-2, 1), rot=4 * math.sin(t * 13)); ve_bao(im, "vang", 375, 640, 260, t, "so", 0, 6 * math.sin(t * 15))
    for q, c in enumerate(((255, 214, 92), (255, 160, 180), (140, 200, 240), (160, 214, 130))):
        y = kf(t, (dv - .1 + q * .07, 1400), (dv + .2 + q * .07, 1085)) - 34 * abs(math.sin(t * 8 + q)); mini(im, 100 + q * 175, y, 72, t, "cuoi", c, "tron", 1, 0, q)
    if t > dv + .3 and not dang_chot(GT): bong_noi(im, "Dê vàng!", 120, 955, t, dv + .3, 40, (0, 1)); bong_noi(im, "Dê vàng!", 590, 960, t, dv + .5, 40, (0, 1))
    label(im, "LỘ BÍ MẬT RỒI!", 360, 396, C["red"], t, 66, -4, delay=luc(1, "vậy")); return may_quay(im, 1.02, 360, 760, rung(t, dv, .35, 14))

def S8(t, ss):    # chốt đơn
    im = khung(); nen(im, "nha", t + 8); g = luc(0, "Gửi") - .08; z = luc(0, "giấu")
    for q, k in enumerate(BA): ve_bao(im, k, 150 + q * 205, 680 + 7 * math.sin(t * 3 + q), 330, t, None, 0, (q - 1) * 5, ease_out_back((t + .1 - q * .08) / .3))
    B(im, 140, 1300, 335, t, "happy" if t < g else "laugh", arms=(20, 100 + 8 * math.sin(t * 7)), face=0, turn=1); M(im, 580, 1300, 340, t, "normal" if t < g else ("brave" if t < z else "smug"), arms=(60, 45), face=0, turn=-1, look=(-2, -1) if t < g else (0, 0), rot=3 * math.sin(t * 6)); d = ImageDraw.Draw(im); cart(d, 640, 480, .55, t) if t < g else None
    if t > z: mini(im, 360, 1010 - 40 * math.sin(min(1, (t - z) / .4) * 1.57), 62, t, "cuoi", (255, 214, 92), "tron", 1, 0, 0)
    label(im, "LÌ XÌ KHỎI LỘN NỮA", 340, 368, C["green"], t, 54, -3, delay=.1) if t < g else label(im, "GỬI ĐỨA HAY LÌ XÌ LỘN!", 360, 368, C["yellow"], t, 50, -4, delay=g + .1)
    d = ImageDraw.Draw(im); arrow_down(d, 362, 1085, t) if t < z else None; small_caption(im, "Ảnh và thông tin theo mô tả của shop", 360, 440, t, .3); return im
SC = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
if __name__ == "__main__": run()
