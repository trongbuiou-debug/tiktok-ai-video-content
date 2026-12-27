"""Bộ khớp hai nhân vật: "G" bé gái, "T" cậu trai.

Mỗi nhân vật là một bộ xương: gốc > hông > eo/ngực > cổ > đầu; ngực > vai > khuỷu > cổ tay > bàn tay; hông > háng > gối > cổ chân.
Chân, thân, tóc là ảnh gốc phủ lên lưới tam giác, uốn theo xương nên không hở khớp. Tay vẽ bằng nét vector theo đúng góc khớp.
Bàn chân dùng IK: đặt đích ở đâu là chân đứng yên ở đó, gối tự gập theo hông, không bị trượt chân.

    can = skia.Surface(1080, 1920).getCanvas()
    ve(can, "G", tu_the(vaiL=70, khuyuL=170, tayL="xoe"), x=300, y=1500, co=1.2)

Đơn vị: điểm ảnh của ảnh gốc 864x1152. Góc: độ. Tay: 0 = buông thẳng, 90 = giang ngang, 180 = giơ thẳng lên (hai bên soi gương nhau).
"""
import json, math, os
from functools import lru_cache
import numpy as np
import skia
import net_ve as nv

O = os.path.dirname(os.path.abspath(__file__)); LOP = os.path.join(O, "lop"); Z = 4
TD = json.load(open(os.path.join(LOP, "toa-do.json")))
RAD = math.pi / 180

def _f(x): k = min(1., max(0., (x - 750) / 80)); return .78 + .14 * k * k * (3 - 2 * k)
def _guong(x, y): return 645 + (1287 - x - 645) * _f(y), y       # chân trái cậu trai soi từ chân phải
XUONG = {
    "G": dict(dat=(222, 1000), hong=(218, 772), eo=(222, 742), nguc=640, co=(246, 572), vai=((162, 602), (293, 607)), tay=(62, 56), day=28.5,
              chan=(((172, 800), (187, 878), (157, 966)), ((268, 800), (289, 872), (318, 958))), dung=((160, 968), (296, 962))),
    "T": dict(dat=(645, 1000), hong=(648, 756), eo=(650, 722), nguc=625, co=(655, 535), vai=((592, 598), (749, 602)), tay=(70, 60), day=30.5,
              chan=((_guong(698, 800), _guong(704, 868), _guong(695, 952)), ((698, 800), (704, 868), (695, 952))), dung=(_guong(695, 952), (695, 952))),
}
MAC_DINH = dict(
    dx=0., dy=0., xoay=0.,                       # cả người: dời, nhấc khỏi đất (dy âm = bay lên), nghiêng quanh chân
    hx=0., hy=0., hong=0.,                       # hông: đưa ngang, hạ xuống (dương), nghiêng
    than=0., tho=0., nen=0.,                     # ngực nghiêng so với hông; hơi thở; nén (âm = bẹp, dương = vươn)
    dau=0., quay=0., gat=0.,                     # đầu nghiêng; quay mặt -1..1; cúi (dương) ngước (âm) -1..1
    vaiL=14., khuyuL=6., coL=0., vaiR=14., khuyuR=6., coR=0.,       # góc bắp tay, góc cẳng tay, bẻ cổ tay
    nhunL=0., nhunR=0.,                          # nhún vai
    cLx=0., cLy=0., cLr=0., cRx=0., cRy=0., cRr=0.,                 # đích cổ chân so với thế đứng, và xoay bàn chân
    gL=1., gR=1.,                                # gối đưa ra ngoài (1) hay vô trong (-1)
    duoi=0., bay=0., ngon=0., toc=0.,                    # quán tính tóc: hai chùm đung đưa, hai chùm hất lên, cọng tóc đỉnh đầu, cả mái
    chop=0., nx=0., ny=0., noi=0., nhai=0., cuoi=0.,      # chớp 0..1, liếc, há miệng 0..1, bẹp miệng khi đổi nét, rung cười
    tayL="nam", tayR="nam", mat="vui", chan_da=False, da=1., tay_sau=(False, False))
def tu_the(**k):
    p = dict(MAC_DINH); p.update(k); return p

# ---------------- tiện ích
def S(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def rot(a): c, s = math.cos(a * RAD), math.sin(a * RAD); return np.array([[c, -s], [s, c]])
class Bien:      # phép dời hình p -> A p + b
    def __init__(s, A=None, b=(0, 0)): s.A = np.eye(2) if A is None else A; s.b = np.asarray(b, float)
    def __call__(s, p): return np.asarray(p, float) @ s.A.T + s.b
    def __matmul__(s, o): return Bien(s.A @ o.A, s.A @ o.b + s.b)
    def skia(s): return skia.Matrix.MakeAll(s.A[0, 0], s.A[0, 1], s.b[0], s.A[1, 0], s.A[1, 1], s.b[1], 0, 0, 1)
def quanh(c, a, sx=1., sy=1.): A = rot(a) @ np.diag([sx, sy]); c = np.asarray(c, float); return Bien(A, c - A @ c)
def doi(x, y): return Bien(None, (x, y))

@lru_cache(None)
def anh(ten):
    im = skia.Image.open(os.path.join(LOP, ten + ".png")); return im.withDefaultMipmaps() if hasattr(im, "withDefaultMipmaps") else im
LAY = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def ve_anh(can, ten, M=None, mo=1.):
    x, y = TD[ten]; can.save()
    if M is not None: can.concat(M.skia())
    can.translate(x, y); can.scale(1 / Z, 1 / Z)
    can.drawImage(anh(ten), 0, 0, LAY, skia.Paint(AntiAlias=True, Alphaf=mo)); can.restore()

@lru_cache(None)
def luoi(ten, b=5.):
    """Lưới tam giác phủ ảnh. Trả đỉnh, toạ độ ảnh, chỉ số."""
    im = anh(ten); x0, y0 = TD[ten]; w, h = im.width() / Z, im.height() / Z
    nx, ny = int(math.ceil(w / b)), int(math.ceil(h / b)); X, Y = np.meshgrid(np.linspace(0, w, nx + 1), np.linspace(0, h, ny + 1))
    P = np.stack([X.ravel() + x0, Y.ravel() + y0], 1); T = np.stack([X.ravel() * Z, Y.ravel() * Z], 1)
    i = (np.arange(ny)[:, None] * (nx + 1) + np.arange(nx)[None]).ravel(); I = np.stack([i, i + 1, i + nx + 1, i + 1, i + nx + 2, i + nx + 1], 1).ravel()
    return P, [skia.Point(*map(float, t)) for t in T], I.tolist()
@lru_cache(None)
def _son(ten): return skia.Paint(AntiAlias=True, Shader=anh(ten).makeShader(skia.TileMode.kDecal, skia.TileMode.kDecal, LAY))
def ve_luoi(can, ten, Q):
    _, T, I = luoi(ten)
    can.drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode, [skia.Point(float(a), float(b)) for a, b in Q], T, None, I), _son(ten))

@lru_cache(maxsize=4000)
def _dom(s):
    b = s.encode(); return skia.SVGDOM.MakeFromStream(skia.MemoryStream(b, True))      # True: chép dữ liệu, tránh đọc vùng nhớ đã trả
def ve_svg(can, body):
    if body: _dom(f'<svg xmlns="http://www.w3.org/2000/svg">{body}</svg>').render(can)

# ---------------- chân: IK hai khúc
def ik(A, C, l1, l2, ben, phia):
    """A háng, C cổ chân. Trả gối, tỉ lệ giãn. phia > 0: gối ra ngoài."""
    d = C - A; D = max(1e-6, float(np.hypot(*d))); k = max(1., D / ((l1 + l2) * .9995)); l1 *= k; l2 *= k
    q = (l1 * l1 + D * D - l2 * l2) / (2 * D); cao = math.sqrt(max(0., l1 * l1 - q * q)) * phia * (1 if ben else -1); u = d / D
    return A + u * q + cao * np.array([u[1], -u[0]]), k       # phia đổi dần từ -1 sang 1 vẫn liền mạch

def _khuc(a, b, a2, b2, phu=0.):     # xương ab -> a2b2: xoay, chỉ giãn theo chiều dọc
    u = np.subtract(b, a); v = np.subtract(b2, a2); L, M = np.hypot(*u), np.hypot(*v); u = u / L; v = v / M
    U = np.array([[u[0], -u[1]], [u[1], u[0]]]); V = np.array([[v[0], -v[1]], [v[1], v[0]]])
    A = V @ np.diag([M / L, 1]) @ U.T; return Bien(A, np.asarray(a2) - A @ np.asarray(a))

@lru_cache(None)
def _nang_chan(who, ben, ten):
    P = luoi(ten)[0]; h, g, c = [np.array(q, float) for q in XUONG[who]["chan"][ben]]
    u1 = (g - h) / np.hypot(*(g - h)); u2 = (c - g) / np.hypot(*(c - g)); n = u1 + u2; n /= np.hypot(*n)
    w1 = S(((P - h) @ np.array([0, 1.]) + 13) / 30); w2 = S(((P - g) @ n + (17 if who == "G" else 32)) / (34 if who == "G" else 64)); w3 = S(((P - c) @ u2 + (5 if who == "G" else 8)) / 10)
    if who == "G": w3 = w3 * 0      # bé gái: dép là khúc riêng, đè lên cổ chân
    return w1, w2, w3

def _goi(who, thua, g):      # bé gái đứng thẳng thì gối hơi khép như ảnh gốc, gập nhiều thì gối đưa ra
    return max(-1., min(1., g + (float(S((thua - 1) / 40)) - 1) * 1.35)) if who == "G" else g
def chan(can, who, ben, p, M):
    X = XUONG[who]; h, g, c = [np.array(q, float) for q in X["chan"][ben]]; k = "LR"[ben]
    ten = "g_chan" + k if who == "G" else "b_chan" + k
    A = M(h); C = np.array(X["dung"][ben], float) + (p["c" + k + "x"], p["c" + k + "y"])
    l1, l2 = np.hypot(*(g - h)), np.hypot(*(c - g)); G, kk = ik(A, C, l1, l2, ben, _goi(who, l1 + l2 - np.hypot(*(C - A)), p["g" + k]))
    B1 = _khuc(h, g, A, G); B2 = _khuc(g, c, G, C); r = rot(p["c" + k + "r"]); B3 = Bien(r, C - r @ c)
    P = luoi(ten)[0]; w1, w2, w3 = [w[:, None] for w in _nang_chan(who, ben, ten)]
    Q = M(P) * (1 - w1) + w1 * (B1(P) * (1 - w2) + w2 * (B2(P) * (1 - w3) + w3 * B3(P)))
    ve_luoi(can, ten, Q)
    if who == "G": ve_anh(can, "g_dep" + k, B3)
    return A, G, C

# ---------------- tay
def huong(ben, g): return np.array([(1 if ben else -1) * math.sin(g * RAD), math.cos(g * RAD)])
def ong(tam, ban):
    """Đường bao trơn của chuỗi hình tròn."""
    path = skia.Path(); path.setFillType(skia.PathFillType.kWinding)
    for (x, y), r in zip(tam, ban): path.addCircle(float(x), float(y), float(r), skia.PathDirection.kCW)
    for i in range(len(tam) - 1):
        a, b = tam[i], tam[i + 1]; d = b - a; L = math.hypot(*d)
        if L < 1e-6: continue
        n = np.array([d[1], -d[0]]) / L; q = [a + n * ban[i], b + n * ban[i + 1], b - n * ban[i + 1], a - n * ban[i]]
        path.addPoly([skia.Point(float(x), float(y)) for x, y in q], True)
    return path
def ve_ong(can, tam, ban, son):
    """Tô ống; tô thêm từng đốt nhỏ hơn bên trong để không còn vệt chỉ giữa các đốt."""
    can.drawPath(ong(tam, ban), son)
    for i in range(len(tam) - 1):
        w = 2 * float(min(ban[i], ban[i + 1])) - 1.6
        if w > 0: q = skia.Paint(son); q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(w); q.setStrokeCap(skia.Paint.kRound_Cap); can.drawLine(*map(float, tam[i]), *map(float, tam[i + 1]), q)
def to_mau(c): return skia.Paint(AntiAlias=True, Color=skia.Color(int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)))
def net_mau(c, w): q = to_mau(c); q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(w); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join); return q

class Tay:
    def __init__(s, who, ben, p, N):
        X = XUONG[who]; k = "LR"[ben]; U, V = X["tay"]; s.who, s.ben, s.p, s.kieu = who, ben, p, p["tay" + k]
        g1, g2 = p["vai" + k], p["khuyu" + k]; vai = N(X["vai"][ben]) + (0, -p["nhun" + k]); s.g2 = g2; s.bend = g2 - g1
        s.d1, s.d2 = huong(ben, g1), huong(ben, g2); E = vai + s.d1 * U; W = E + s.d2 * V; s.W, s.E = W, E
        # bo tròn khuỷu: đoạn cong nối giữa hai khúc
        c = 24; a, b = E - s.d1 * c, E + s.d2 * c; T = np.linspace(0, 1, 17)[:, None]
        s.P = np.concatenate([vai + (a - vai) * np.linspace(0, 1, 12)[:-1, None], (1-T)**2*a + 2*T*(1-T)*E + T*T*b, b + (W - b) * np.linspace(0, 1, 11)[1:, None]])
        q = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(s.P, axis=0).T))]); t = q / q[-1]; s.t = t
        s.R = X["day"] + 2.6 * np.sin(np.pi * np.clip(t * 1.1, 0, 1)) - 6.5 * S((t - .7) / .3)
        s.ao, s.bong, s.muc = nv.AO[who]
        s.v = S((t - .12) / .3)       # gần vai thì hết viền bóng, để tay liền với áo
    def sau(s, can): ve_ong(can, s.P, s.R + 1.8, to_mau(s.muc))
    def truoc(s, can):
        m = np.searchsorted(s.t, .36); ve_ong(can, s.P[m:], s.R[m:] + 1.8, to_mau(s.muc))
        trong = ong(s.P, s.R - 1.8); ve_ong(can, s.P, s.R - 1.8, to_mau(s.bong))
        ve_ong(can, s.P + np.array([-1.9, -4.6]) * s.v[:, None], s.R - 1.8 - 5.0 * s.v, to_mau(s.ao))
        # nếp gấp trong khuỷu, đậm dần khi gập
        k = min(1., max(0., (abs(s.bend) - 35) / 60))
        if k > .02:
            v = s.d2 - s.d1; L = max(1e-6, float(np.hypot(*v))); n = v / L; i = s.E + n * (6 * L + float(s.R[18]) - 1); u = np.array([-n[1], n[0]]) * (1 if s.ben else -1); q = skia.Path()
            q.moveTo(*map(float, i + u * 3)); q.quadTo(*map(float, i - n * 9 * k + u * 3), *map(float, i - n * (10 + 10 * k) - u * 5)); can.save(); can.clipPath(trong, True); can.drawPath(q, net_mau(s.muc, 2.4 * k)); can.restore()
        # cổ tay áo rồi bàn tay
        phi = (1 if s.ben else -1) * (180 - s.g2); w = float(s.R[-1]) - .5; can.save(); can.translate(*map(float, s.W)); can.rotate(phi); can.translate(0, -8)
        ve_svg(can, nv.co_tay_ao(s.who, w)); can.translate(0, -13); can.rotate((1 if s.ben else -1) * s.p["co" + "LR"[s.ben]])
        if s.ben: can.scale(-1, 1)
        ban_tay(can, s.who, s.kieu); can.restore()

_TINT = {}
def _tint(who, kieu):    # đổi màu da bàn tay cho khớp từng bạn
    f = {("G", "chi"): (1.008, 1.063, 1.153), ("T", "V"): (.992, .941, .867)}.get((who, kieu))
    if f and kieu not in _TINT:
        c = np.arange(256); t = [[int(min(255, v * (1 + (q - 1) * min(1, v / 150)))) for v in c] for q in f]; _TINT[kieu] = skia.TableColorFilter.MakeARGB(list(range(256)), *t)
    return _TINT.get(kieu) if f else None
def ban_tay(can, who, kieu):
    if kieu in ("V", "chi"):
        ten, (x, y), g, c = ("banV", (112, 577), 0, 1.0) if kieu == "V" else ("banChi", (513, 624), 18, 1.0); can.save()
        can.rotate(g); can.scale(c, c); tx, ty = TD[ten]; can.translate(tx - x, ty - y); can.scale(1 / Z, 1 / Z); q = skia.Paint(AntiAlias=True)
        t = _tint(who, kieu)
        if t: q.setColorFilter(t)
        can.drawImage(anh(ten), 0, 0, LAY, q); can.restore(); return
    can.save(); can.scale(.95 if who == "G" else 1.05, .95 if who == "G" else 1.05)
    if kieu == "nam": can.scale(-1, 1)
    ve_svg(can, nv.ban_tay(who, kieu)); can.restore()

# ---------------- đầu: lưới phồng theo hướng quay mặt, tóc có quán tính
MAT_TAM = {"G": (270, 488), "T": (636, 445)}
@lru_cache(None)
def _nang_dau(who):
    P = luoi("g_dau" if who == "G" else "b_dau")[0]; x, y = P.T; cx, cy = MAT_TAM[who]
    m = np.exp(-(((x - cx) / 95) ** 4 + ((y - cy) / 85) ** 4))
    if who == "G":
        a = S((142 - x) / 22) * (y < 445); b = S((x - 362) / 22) * (y < 440) * S((x - (330 + (y - 330) * .45)) / 14); n = S((312 - y) / 20) * (x > 262) * (x < 340)
        d = S((y - 470) / 110) * (S((190 - x) / 14) + S((x - 362) / 10))
        return m, [(a, (140, 356), 1), (b, (366, 352), 1), (n, (281, 313), 1.3)], d
    d = S((y - 470) / 60) * S((x - 745) / 8) * 0
    return m, [(S((330 - y) / 120), (650, 380), .32)], d
def _phong(who, p): return p["quay"] * 7., p["gat"] * 5.
def dau(can, who, p, D):
    ten = "g_dau" if who == "G" else "b_dau"; P = luoi(ten)[0]; m, duoi, buong = _nang_dau(who); u, v = _phong(who, p); Q = P.copy()
    for i, (w, c, k) in enumerate(duoi):
        g = {"G": (p["duoi"] + p["bay"], p["duoi"] - p["bay"], p["ngon"]), "T": (p["toc"],)}[who][i] * k
        th = (g * w) * RAD; dx, dy = P[:, 0] - c[0], P[:, 1] - c[1]; Q[:, 0] += dx * np.cos(th) - dy * np.sin(th) - dx; Q[:, 1] += dx * np.sin(th) + dy * np.cos(th) - dy
    Q[:, 0] += m * u - buong * p["duoi"] * .35; Q[:, 1] += m * v
    ve_luoi(can, ten, D(Q))
    can.save(); can.concat((D @ doi(u, v)).skia()); mat(can, who, p); can.restore()

def _bep(can, cx, cy, sx, sy): can.translate(cx, cy); can.scale(sx, sy); can.translate(-cx, -cy)
def mat(can, who, p):
    t = {"G": "g_", "T": "b_"}[who]; m = p["mat"]; ch = min(1., max(0., p["chop"])); noi = min(1., max(0., p["noi"])); goc = m == "goc"
    for ben in (0, 1):
        kieu = "goc" if goc else nv.MAT[m][ben]; cx, cy = nv.TAM_MAT[who][ben]; mo = kieu in ("goc", "mo", "to", "nua") and not (goc and who == "G" and ben == 1)
        if mo and ch > .72: ve_svg(can, nv.mat(who, ben, "nham", 0, 0)); continue
        can.save()
        if ch > 0 and mo: _bep(can, cx, cy + 9, 1 + .06 * ch, 1 - 1.12 * ch)
        if kieu == "goc": ve_anh(can, t + "mat" + "LR"[ben])
        else: ve_svg(can, nv.mat(who, ben, kieu, round(p["nx"], 2), round(p["ny"], 2)))
        can.restore()
    if goc: [ve_anh(can, t + "may" + c) for c in "LR"]
    else: can.save(); can.translate(0, 2.5 * ch); ve_svg(can, nv.may(who, nv.MAT[m][2])); can.restore()
    can.save(); cx, cy = nv.TAM_MIENG[who]; _bep(can, cx, cy, 1 - .12 * p["nhai"], 1 - .75 * p["nhai"])
    if goc and noi < .06: ve_anh(can, t + "mieng")
    else: ve_svg(can, nv.mieng(who, "goc" if goc else nv.MAT[m][3], round(noi, 2)))
    can.restore()

# ---------------- cả người
def xuong(who, p):
    """Tính các phép biến đổi. Trả dict để gắn đồ vật vào tay, đầu."""
    X = XUONG[who]; M = doi(p["hx"], p["hy"]) @ quanh(X["hong"], p["hong"])
    s = p["nen"]; N = M @ quanh(X["eo"], p["than"], 1 - .5 * s + .004 * p["tho"], 1 + s + .009 * p["tho"])
    D = Bien(None, N(X["co"]) - np.array(X["co"])) @ quanh(X["co"], p["hong"] + p["than"] + p["dau"])
    return dict(M=M, N=N, D=D, tay=[Tay(who, b, p, N) for b in (0, 1)])

def ve(can, who, p, x, y, co=1., lat=False, bong=True, cam=None):
    """x, y: chỗ đứng trên màn hình. co: phóng. lat: soi gương. cam(can, x, y): vẽ món đồ giữa hai bàn tay, dưới bàn tay."""
    X = XUONG[who]; t = {"G": "g_", "T": "b_"}[who]; can.save(); can.translate(x, y); can.scale(-co if lat else co, co)
    if bong:
        k = 1 / (1 + max(0, -p["dy"]) / 90); q = skia.Paint(AntiAlias=True, Color=skia.Color(60, 45, 60, int(62 * k)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))
        r = (92 if who == "G" else 104) * (.72 + .28 * k); xx = p["dx"] + .5 * (p["cLx"] + p["cRx"]); can.drawOval(skia.Rect.MakeLTRB(xx - r, -13, xx + r, 13), q)
    can.translate(p["dx"], p["dy"]); can.rotate(p["xoay"]); can.translate(-X["dat"][0], -X["dat"][1])
    J = xuong(who, p); M, N, D = J["M"], J["N"], J["D"]
    for b in (0, 1):
        J["tay"][b].sau(can)
        if p["tay_sau"][b]: J["tay"][b].truoc(can)
    if p["chan_da"]: P = luoi("b_chanK")[0]; w = S((P[:, 1] - 752) / 44)[:, None]; ve_luoi(can, "b_chanK", M(P) * (1 - w) + (M @ quanh((612, 778), -34 * (1 - p["da"])))(P) * w); c = chan(can, who, 1, p, M); J["chan"] = [c, c]
    else: J["chan"] = [chan(can, who, b, p, M) for b in (0, 1)]
    ve_anh(can, t + "hong", M)
    P = luoi(t + "ao")[0]; w = S((X["hong"][1] - 4 - P[:, 1]) / (X["hong"][1] - 4 - X["nguc"]))[:, None]
    ve_luoi(can, t + "ao", M(P) * (1 - w) + N(P) * w)
    dau(can, who, p, D)
    if cam: c = (J["tay"][0].W + J["tay"][1].W) / 2; cam(can, float(c[0]), float(c[1]))
    for b in (0, 1):
        if not p["tay_sau"][b]: J["tay"][b].truoc(can)
    if p.get("xem_khop"): _ve_khop(can, who, p, J)
    can.restore(); return J

def _ve_khop(can, who, p, J):
    """Vẽ xương và khớp đè lên hình, để kiểm tra."""
    X = XUONG[who]; mo = p["xem_khop"]; M, N, D = J["M"], J["N"], J["D"]; hong, eo, co = M(X["hong"]), N(X["eo"]), N(X["co"]); D_ = D(np.array(MAT_TAM[who]) - (0, 70)); doan = [(hong, eo), (eo, co), (co, D_)]; cham = [hong, eo, co]
    for b in (0, 1):
        t = J["tay"][b]; doan += [(co, t.P[0]), (t.P[0], t.E), (t.E, t.W)]; cham += [t.P[0], t.E, t.W]
        A, G, C = J["chan"][b]; doan += [(hong, A), (A, G), (G, C)]; cham += [A, G, C]
    v = net_mau("#ffffff", 5); v.setAlphaf(.85 * mo); x = net_mau("#ff4d6d", 2.6); x.setAlphaf(mo)
    for q in (v, x):
        for a, b in doan: can.drawLine(*map(float, a), *map(float, b), q)
    for c in cham:
        for m, r in (("#ffffff", 7.5), ("#ff4d6d", 5.2), ("#ffe14d", 2.6)): q = to_mau(m); q.setAlphaf(mo); can.drawCircle(float(c[0]), float(c[1]), r, q)
