"""Đầu phim chung. canh.py đặt NGHI, CHUYEN rồi exec file này: nạp xưởng phim, đồ vật, ánh sáng, thêm vài món và chuyển cảnh vẽ ở mức ảnh.

    CHUYEN = {cảnh: ("pha", hàm, trước, sau)}   hàm(A, B, p) -> ảnh, A và B là hai ảnh PIL 1080x1920, p từ 0 tới 1
    ve_lop(khóa, rộng, cao, hàm)                vẽ một lần bằng Skia rồi giữ thành lớp dán
    het()                                       gọi ở cuối canh.py"""
import os, sys
VD = os.environ.get("THU_MUC_VIDEO", os.getcwd()); GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
_BD = os.path.dirname(XUONG)
for _f in (XUONG, os.path.join(_BD, "do_vat.py"), os.environ.get("BO_ANH_SANG") or os.path.join(_BD, "anh_sang.py")): exec(open(_f, encoding="utf-8").read())
def full(c, h, a=1.0): c.drawRect(skia.Rect.MakeLTRB(-2500, -2500, 3600, 4500), skia.Paint(Color4f=_c4(h, a)))
_LOP = {}
def ve_lop(khoa, w, h, f, k=2, bong=0.0, sang=0.0):
    if khoa not in _LOP:
        s = skia.Surface(int(w * k), int(h * k)); q = s.getCanvas(); q.clear(0); q.scale(k, k); f(q); im = s.makeImageSnapshot()
        _LOP[khoa] = lam_lop(Image.fromarray(im.toarray(colorType=skia.kRGBA_8888_ColorType)), bong, sang, k=k) if bong or sang else Lop(im.withDefaultMipmaps(), w, h)
    return _LOP[khoa]
def hat(khoa, mau, n=9, k=6, do=16):                                  # tấm nền có vân nhiễu mịn, n: độ to vân
    if khoa not in _LOP:
        rd = np.random.RandomState(len(khoa)); a = np.zeros((960, 540), np.float32)
        for w, h, z in ((540, 960, .55), (180, 480, .7), (34, 60, .8), (9, 16, .8)): a += z * np.asarray(Image.fromarray(rd.randn(h, w).astype(np.float32)).resize((540, 960), Image.BICUBIC))
        q = np.clip(np.array(_hex(mau)[:3], np.float32)[None, None] + a[..., None] * do / 2, 0, 255).astype(np.uint8); _LOP[khoa] = Lop(_sk(Image.fromarray(q).resize((1080, 1920), Image.BICUBIC)), 1080, 1920)
    return _LOP[khoa]
def gio(i, j, tu, lan=1):                                             # giây (trong cảnh) của lần xuất hiện thứ `lan` của một chữ
    n = 0
    for w, x, _ in tu_gio(SCRIPT[i][j][1], SENT[i][j][1]):
        if _s(w) == _s(tu):
            n += 1
            if n == lan: return SENT[i][j][0] + x
    raise SystemExit(f"cảnh {i} câu {j}: không có '{tu}' lần {lan}")
def keu_mua(c, t, g, x=430, y=1400, kx=None, mau=VANG):               # nút giỏ hàng và mũi tên chỉ góc trái dưới
    if t < g: return
    k = nay((t - g) / .3); dan(c, nut_gio(), x, y, k * (1 + .03 * math.sin(t * 12))); sv(c, p_("M-22 -60 H22 V20 H56 L0 84 L-56 20 H-22 Z", mau), 120, y - 112 + 16 * abs(math.sin(t * 8)), k, 24)
def quang_cao(c): dan(c, dong_nho("Quảng cáo · Ảnh thật của shop", 28), 540, 224)
# ---------- chuyển cảnh mức ảnh ----------
_kh1 = khung_hinh
def khung_hinh(gt, chu=True):
    global GT
    for i, cc in CHUYEN.items():
        if cc[0] != "pha": continue
        tr, sa = (cc[2], cc[3]) if len(cc) > 3 else (.16, .24); t = gt - SC_START[i]
        if -tr <= t < sa:
            GT = gt; p = (t + tr) / (tr + sa); A = _thu(_ve_canh(i - 1, SC_LEN[i - 1] + min(t, 0) if t < 0 else SC_LEN[i - 1])[0]).convert("RGB"); B = _thu(_ve_canh(i, max(0, t))[0]).convert("RGB"); im = cc[1](A, B, p)
            if chu: s = skia.Surface(RONG, CAO); c = s.getCanvas(); phu_de(c, gt); L = Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)); im = im.convert("RGBA"); im.alpha_composite(L); im = im.convert("RGB")
            return im
    return _kh1(gt, chu)
def _mat_na(A, B, m, vien=None, day=0):                               # m: mặt nạ L cỡ 540x960, 255 là B
    o = A.copy()
    if vien: v = m.filter(ImageFilter.MaxFilter(2 * (day // 2) + 1)).resize(A.size, Image.BILINEAR); o.paste(Image.new("RGB", A.size, _hex(vien)[:3]), (0, 0), v)
    o.paste(B, (0, 0), m.resize(A.size, Image.BILINEAR)); return o
def lat_trang(A, B, p):                                               # lật trang album từ phải qua trái
    e = em(p); x = int(1080 * (1 - e)); o = B.copy(); o.paste(A.crop((0, 0, x, 1920)), (0, 0)); w = int(420 * math.sin(math.pi * p) + 1)
    if w > 8:
        m = A.transpose(Image.FLIP_LEFT_RIGHT).crop((0, 0, w * 2, 1920)).resize((w, 1920)); m = Image.blend(m, Image.new("RGB", m.size, (246, 236, 214)), .82); g = Image.linear_gradient("L").rotate(90).resize((w, 1920)); m = Image.composite(m, Image.new("RGB", m.size, (170, 140, 100)), g.point(lambda v: 110 + int(v * .57))); s = Image.new("L", A.size, 0); ImageDraw.Draw(s).rectangle((x - w - 60, 0, x + 40, 1920), fill=110); s = s.resize((270, 480)).filter(ImageFilter.GaussianBlur(12)).resize(A.size); o.paste(Image.new("RGB", A.size, (60, 40, 25)), (0, 0), s); o.paste(m, (x - w, 0))
    return o
def xe_doi(A, B, p):                                                  # xé đôi tờ giấy, hai nửa rơi ra hai bên
    rd = random.Random(3); P = [(540 + rd.uniform(-46, 46), y) for y in range(-20, 1960, 34)]; e = vo(p) ; dx = int(760 * e); o = B.copy()
    for s in (-1, 1):
        m = Image.new("L", A.size, 0); ImageDraw.Draw(m).polygon(P + ([(0, 1940), (0, -20)] if s < 0 else [(1080, 1940), (1080, -20)]), fill=255); g = m.filter(ImageFilter.MaxFilter(15)); q = Image.new("RGBA", A.size, (255, 250, 238, 255)); q.putalpha(g); a = A.convert("RGBA"); a.putalpha(m); q.alpha_composite(a); q = q.rotate(-s * 9 * e, center=(540 + s * 300, 1900)); o.paste(q, (s * dx, int(140 * e)), q)
    return o
def loe(A, B, p, mau=(255, 255, 250)):                                # đèn flash
    k = 1 - abs(2 * p - .7) / 1.3 if p > .35 else p / .35; im = A if p < .35 else B; return Image.blend(im, Image.new("RGB", im.size, mau), max(0, min(1, k if p < .35 else (1 - p) / .65)))
def vo_o(A, B, p, mau=None):                                          # vỡ thành ô vuông to rồi ráp lại
    q = 1 - abs(2 * p - 1); n = max(1, int(130 * q)); im = A if p < .5 else B; return im.resize((max(4, 1080 // n), max(7, 1920 // n)), Image.BOX).resize(im.size, Image.NEAREST) if n > 6 else im
def chay_nuoc(A, B, p, mau="#FFFFFF", tan=1.0, xuong=True):           # chất lỏng chảy tràn từ trên xuống (hoặc dâng lên) rồi rút
    w, h = 540, 960; x = np.arange(w); y0 = np.zeros(w)
    for a, f, ph in ((60, 3, 0), (42, 7, 1.3), (22, 13, 2.1)): y0 += a * np.sin(x / w * 6.283 * f / 2 + ph + p * 3) * tan
    yy = np.arange(h)[:, None]; lv1 = -140 + 1240 * min(1, p / .5); lv2 = -140 + 1240 * max(0, (p - .5) / .5); m1 = yy < (lv1 + y0)[None]; m2 = yy < (lv2 + y0)[None]
    if not xuong: m1, m2 = m1[::-1], m2[::-1]
    f = lambda m: Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)); o = A.copy(); o.paste(Image.new("RGB", A.size, _hex(mau)[:3]), (0, 0), f(m1).resize(A.size, Image.BILINEAR)); o.paste(B, (0, 0), f(m2).resize(A.size, Image.BILINEAR)); return o
def dai_cheo(A, B, p, mau=(DO, VANG, NGOC), goc=.35):                 # dải màu chéo quét qua
    o = A.copy(); n = len(mau); d = ImageDraw.Draw(o); e = lambda k: -900 + 3000 * em(_01((p * 1.5 - k * .12)))
    for k, h in enumerate(mau): x = e(k); d.polygon([(-2000, 0), (x, 0), (x - 1920 * goc, 1920), (-2000, 1920)], fill=_hex(h)[:3])
    x = e(n + .3); m = Image.new("L", A.size, 0); ImageDraw.Draw(m).polygon([(-2000, 0), (x, 0), (x - 1920 * goc, 1920), (-2000, 1920)], fill=255); o.paste(B, (0, 0), m); return o if p < .97 else B
def cua_cuon(A, B, p, ngang=False):                                   # hai nửa trên dưới tách ra như mở cửa
    e = em(p); o = B.copy(); 
    if ngang: d = int(540 * e); o.paste(A.crop((d, 0, 540, 1920)), (0, 0)); o.paste(A.crop((540, 0, 1080 - d, 1920)), (540 + d, 0))
    else: d = int(960 * e); o.paste(A.crop((0, d, 1080, 960)), (0, 0)); o.paste(A.crop((0, 960, 1080, 1920 - d)), (0, 960 + d))
    return o
def xoay_vong(A, B, p):                                               # xoáy nước hút vô giữa rồi nhả ra
    q = 1 - abs(2 * p - 1); im = (A if p < .5 else B).resize((540, 960)); a = np.asarray(im); y, x = np.mgrid[0:960, 0:540]; dx, dy = x - 270., y - 480.; r = np.hypot(dx, dy); g = np.arctan2(dy, dx) + 5 * q * q * np.exp(-r / 260) * (1 if p < .5 else -1); r2 = r * (1 + .9 * q * q); X = np.clip(270 + r2 * np.cos(g), 0, 539).astype(int); Y = np.clip(480 + r2 * np.sin(g), 0, 959).astype(int); return Image.fromarray(a[Y, X]).filter(ImageFilter.GaussianBlur(.6 + 2 * q)).resize((1080, 1920), Image.BILINEAR)
DIEN = ()
def tu_dien(hoi=1.25):                                                # chỗ hở tiếng lâu quá thì chèn tiếng nhẹ trong DIEN, lần lượt không lặp liền nhau
    n = 0
    for _ in range(60):
        T = sorted([0.0] + [moc(i, j, m) for i, j, m, *_r in TIENG] + [TOTAL]); g = max(zip(T, T[1:]), key=lambda q: q[1] - q[0])
        if g[1] - g[0] <= hoi: break
        x = (g[0] + g[1]) / 2; i = max(k for k in range(len(SC_START)) if SC_START[k] <= x); TIENG.append((i, 0, x - SC_START[i] - SENT[i][0][0], DIEN[n % len(DIEN)], .45, .5 * (-1) ** n)); n += 1
def het(CANH_):
    global CANH, TIENG, NHAC, NEN_TIENG, DIEN
    CANH = CANH_; TIENG, NHAC, NEN_TIENG = [], {0: "vui"}, {}
    if os.path.exists(f"{VD}/tieng.py"): exec(open(f"{VD}/tieng.py", encoding="utf-8").read(), globals())
    if DIEN: tu_dien()
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC, globals().get("LANG", ())); print(TOTAL)
    else: chay()
