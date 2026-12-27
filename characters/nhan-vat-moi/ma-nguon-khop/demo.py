"""Video giới thiệu các động tác. python3 demo.py ra.mp4 [giây giây ...: chỉ xuất ảnh các khung đó]"""
import sys, subprocess, math
from multiprocessing import Pool
from khop import *; from dong_tac import *
W, H, FPS = 1080, 1920, 60; CO = 1.02; NEN_Y = 1500
CANH = [(0, "thu_khop", "Các khớp xương"), (3.6, "chao", "Vẫy tay chào"), (6.4, "di", "Đi bộ"), (10.0, "nhay", "Nhảy lên"), (12.5, "nhun", "Nhún nhảy"), (16.5, "cam", "Cầm sản phẩm, nói"), (19.7, "giat", "Giật mình"), (21.5, "cuoi", "Cười nắc nẻ"), (24.0, "goc", "Tạo dáng")]
DAI = 27.0; VT = {"G": 280, "T": 802}
T_DI, T_DUNG = 6.4, 9.75
def a_di(t): return s1(t, T_DI, T_DI + .55) * (1 - s1(t, T_DUNG - .55, T_DUNG))      # độ mạnh của bước chân
_q = np.concatenate([[0], np.cumsum([a_di((i + .5) / 600) / 600 * VAN_TOC for i in range(int(DAI * 600) + 60)])])
def troi(t): return float(np.interp(t * 600, np.arange(len(_q)), _q)) * CO                 # quãng máy quay đi theo
def x_nv(who, t): return VT[who]
def di_dung(t, who): return di(t, who, a_di(t + T_DI))
PH = {}
for w in "GT":
    kb = [(a, di_dung if n == "di" else n, .36 if n not in ("giat", "goc") else .12) for a, n, _ in CANH]; PH[w] = dung_phim(w, kb, DAI)
    for i, p in enumerate(PH[w].F): p["xem_khop"] = 1 - s1(i / 60, 3.1, 3.5)
MAU = ["#fff1cf", "#ffe3e6", "#dff3ea", "#e2ecff", "#ffe9d2", "#e9f6dc", "#f3e3ff", "#fff3c4", "#dff1f7"]
FO = os.environ.get("FONT_NV") or next(f for f in ("/mnt/project-files/github-repo/fonts/Baloo2.ttf", os.path.join(O, "../fonts/Baloo2.ttf")) if os.path.exists(f))
def chu(sz, w=800): tf = skia.Typeface.MakeFromFile(FO); q = skia.FontArguments(); c = skia.FontArguments.VariationPosition.Coordinate(skia.FourByteTag(119, 103, 104, 116) if hasattr(skia, "FourByteTag") else 0x77676874, w); q.setVariationDesignPosition(skia.FontArguments.VariationPosition(skia.FontArguments.VariationPosition.Coordinates([c]))); return skia.Font(tf.makeClone(q), sz)
def hop(can, x, y):      # hộp quà minh hoạ chỗ đặt sản phẩm thật
    y -= 20; can.save(); can.translate(x, y); m = net_mau("#4a2430", 3.4)
    for r, c in ((skia.Rect.MakeXYWH(-37, -36, 74, 62), "#ff8f6b"), (skia.Rect.MakeXYWH(-42, -48, 84, 20), "#ffa988")): can.drawRoundRect(r, 5, 5, to_mau(c)); can.drawRoundRect(r, 5, 5, m)
    can.drawRect(skia.Rect.MakeXYWH(-7, -46, 14, 70), to_mau("#ffe07a")); q = skia.Path(); q.moveTo(0, -48); q.cubicTo(-34, -78, -38, -44, 0, -48); q.cubicTo(38, -44, 34, -78, 0, -48); can.drawPath(q, to_mau("#ffe07a")); can.drawPath(q, m); can.restore()
def khung(can, t):
    i = max(j for j, c in enumerate(CANH) if c[0] <= t + 1e-9); u = t - CANH[i][0]; can.clear(to_mau(MAU[i]).getColor())
    k = s1(u, 0, .35) if i else 1
    if k < 1: can.clear(to_mau(MAU[i - 1]).getColor()); can.drawCircle(W / 2, 1000, 1500 * k, to_mau(MAU[i]))
    q = skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, 105)); can.drawOval(skia.Rect.MakeLTRB(-260, NEN_Y - 95, W + 260, NEN_Y + 760), q)
    X = troi(t)
    for n in range(-2, 9):      # bụi cỏ xa, sỏi gần: trôi khi hai bạn đi, để thấy chân bám đất
        x = (n * 260 - X * .45) % 2340 - 420; q = skia.Path(); q.setFillType(skia.PathFillType.kWinding); [q.addCircle(x + e * 40, NEN_Y - 84 - (e == 0) * 14, 38) for e in (-1, 0, 1)]; can.drawPath(q, skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, 120)))
    for n in range(24):
        x = (n * 137 - X) % (24 * 137) - 300; y = NEN_Y + 8 + (n * 53) % 150; can.drawOval(skia.Rect.MakeXYWH(x, y, 20 + n % 3 * 7, 8 + n % 2 * 3), skia.Paint(AntiAlias=True, Color=skia.Color(120, 90, 100, 60)))
    for w in "TG":
        p = PH[w](t); do = None; gt = (s1(t, 16.62, 16.9) * (1 - s1(t, 19.62, 19.8)))
        if gt > .01: do = lambda c, x, y, g=gt: (c.save(), c.translate(x, y), c.scale(g, g), c.translate(-x, -y), hop(c, x, y), c.restore())
        ve(can, w, p, x_nv(w, t), NEN_Y, CO, cam=do)
    if k > .1 or not i:
        f = chu(74); s = CANH[i][2]; b = f.measureText(s); z = 1 if not i else 1 + .25 * math.exp(-9 * u) * math.cos(16 * u) * (u > 0); a = s1(u, .02, .16) if i else 1; can.save(); can.translate(W / 2, 330); can.scale(z, z); r = skia.Rect.MakeXYWH(-b / 2 - 46, -78, b + 92, 118); g = to_mau("#3a2a30"); g.setAlphaf(a); can.drawRoundRect(r, 59, 59, g); g = to_mau("#ffffff"); g.setAlphaf(a); can.drawString(s, -b / 2, 2, f, g); can.restore()
def _f(i):
    s = skia.Surface(W, H); khung(s.getCanvas(), i / FPS); a = s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType); return a[..., :3].tobytes()
if __name__ == "__main__":
    ts = [float(x) for x in sys.argv[2:]]
    if ts:
        from PIL import Image
        cot = 5; w, h = 420, 436; o = Image.new("RGB", (w * cot, h * -(-len(ts) // cot)))
        with Pool(4) as P:
            for i, b in enumerate(P.imap(_f, [int(round(t * FPS)) for t in ts], 4)): o.paste(Image.frombytes("RGB", (W, H), b).crop((0, 460, W, 2044) if 0 else (0, 500, W, 1620)).resize((w, 436)).crop((0, 0, w, 436)) , (i % cot * w, i // cot * h))
        o.save(sys.argv[1]); sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", sys.argv[1]], stdin=subprocess.PIPE)
    with Pool(4) as P:
        for b in P.imap(_f, range(int(DAI * FPS)), 6): ff.stdin.write(b)
    ff.stdin.close(); ff.wait()
