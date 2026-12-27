"""Kho động tác và bộ ghép động tác. Mỗi động tác là hàm f(t, who) trả các thông số tư thế, liền mạch theo t (giây).

    ph = dung_phim("G", [(0, "dung"), (2, "chao"), (5, "nhay")], dai=8)      # đổi động tác tự hoà vào nhau
    ve(can, "G", ph(t), x, y, co)
Tóc có quán tính riêng, mắt tự chớp, đổi nét mặt luôn giấu dưới một cái chớp mắt nên không bị nhảy hình."""
import math
import numpy as np
from khop import MAC_DINH, tu_the, S
PI2 = 2 * math.pi; sin = lambda x: math.sin(PI2 * x)
def s1(t, a, b): x = min(1., max(0., (t - a) / (b - a))); return x * x * (3 - 2 * x)
def moc(t, *ds):         # nội suy êm qua các mốc (giây, giá trị)
    if t <= ds[0][0]: return ds[0][1]
    for (a, u), (b, v) in zip(ds, ds[1:]):
        if t < b: return u + (v - u) * s1(t, a, b)
    return ds[-1][1]

def dung(t, who):
    k = 0 if who == "G" else .37
    return dict(tho=sin(t / 2.8 + k), hx=2.2 * sin(t / 5.1 + k), than=.7 * sin(t / 5.1 + k + .1), dau=1.6 * sin(t / 4.3 + k), vaiL=15 + 1.6 * sin(t / 2.8 + k - .1), vaiR=15 + 1.6 * sin(t / 2.8 + k - .1), khuyuL=5 + 2 * sin(t / 2.8 + k - .2), khuyuR=5 + 2 * sin(t / 2.8 + k - .2), quay=.25 * sin(t / 6.3 + k), nx=.3 * sin(t / 6.3 + k), mat="vui")
def thu_khop(t, who):    # lần lượt cử động từng khớp
    k = 0 if who == "G" else .12; t = t + k; d = dung(t, who); a = s1(t, .2, .7)
    d.update(dau=9 * sin(t / 1.7) * a, quay=.9 * sin(t / 1.7 - .1) * a, than=5 * sin(t / 1.7 - .25) * a, hong=-3.5 * sin(t / 1.7 - .25) * a, hx=9 * sin(t / 1.7 - .2) * a, hy=9 * (1 - math.cos(PI2 * t / .85)) * a,
             vaiL=52 + 34 * sin(t / 1.7), khuyuL=80 + 62 * sin(t / 1.7 - .12), coL=16 * sin(t / 1.7 - .25), vaiR=52 - 34 * sin(t / 1.7), khuyuR=80 - 62 * sin(t / 1.7 - .12), coR=-16 * sin(t / 1.7 - .25), tayL="xoe", tayR="xoe"); return d
def chao(t, who):
    d = dung(t, who); p = t * 1.55; n = "R" if who == "T" else "L"; z = 1 if who == "T" else -1
    d.update({"vai" + n: 100 + 5 * sin(p - .1), "khuyu" + n: 158 - 21 * sin(p), "co" + n: 15 * sin(p - .2), "tay" + n: "xoe", "nhun" + n: 3}, mat="cuoi", dau=z * (5 + 2.2 * sin(p / 2)), than=-z * 2.2, hx=-z * 4 + 2 * sin(p / 2), hy=1.8 * (1 + sin(p)), quay=z * .3); return d
BUOC, CHU, CHAM = 34., .78, .56          # nửa sải chân, chu kì, phần chân chạm đất
def di(t, who, a=1.):
    """Đi sang phải. Tốc độ khớp đúng sải chân: VAN_TOC đơn vị mỗi giây."""
    d = dung(t, who); f = t / CHU + (0 if who == "G" else .3)
    for n, l in (("L", 0), ("R", .5)):
        q = (f + l) % 1
        if q < CHAM: x = 1 - 2 * q / CHAM; y = 0; r = -9 * S((.10 - q) / .10) + 14 * S((q - CHAM + .12) / .12)
        else:
            u = (q - CHAM) / (1 - CHAM); m = 2 * (1 - CHAM) / CHAM; h = ((2 * u - 3) * u * u + 1) * -1 + (u - 2 * u * u + u ** 3) * -m + (3 - 2 * u) * u * u + (u ** 3 - u * u) * -m; x = h; y = -30 * math.sin(math.pi * u) ** 1.3; r = 14 * (1 - S(u / .55)) + 10 * math.sin(math.pi * u) - 9 * S((u - .5) / .5)
        d["c" + n + "x"] = float(BUOC * x * a) + (5 if n == "L" else -5) * a; d["c" + n + "y"] = float(y * a); d["c" + n + "r"] = float(r * a)
    c = math.cos(PI2 * f)
    d.update(hy=a * (7 + 3.6 * math.cos(2 * PI2 * (f - .03))), hx=a * 3 * sin(f), hong=a * 2.2 * sin(f + .05), than=a * (3.2 - 2.6 * sin(f)), dau=a * (-1.5 + 1.8 * sin(2 * f + .1)), quay=.8 * a, gat=.15 * a * sin(2 * f), nx=.5 * a,
             vaiL=14 + a * (6 + 19 * c), vaiR=14 + a * (4 + 19 * c), khuyuL=6 + a * (6 + 15 * c), khuyuR=6 + a * (30 * c + 26), coL=8 * a * sin(f - .3), coR=8 * a * sin(f - .3), gL=1 - 1.3 * a, gR=1., mat="vui"); return d
VAN_TOC = 2 * BUOC / (CHAM * CHU)
def nhay(t, who, ck=1.25):
    d = dung(t, who); u = t % ck; T0, T1 = .34, .86; bay = 0 <= u - T0 <= T1 - T0; k = (u - T0) / (T1 - T0); h = 4 * k * (1 - k) if bay else 0
    lun = moc(u, (0, 0), (.24, 1), (T0, -.12), (T0 + .1, -.1), (T1 - .06, 0), (T1 + .09, .92), (ck - .06, 0)); tren = moc(u, (.2, 0), (T0 + .1, 1), (T1 - .12, 1), (T1 + .16, 0))
    d.update(dy=-128 * h, hy=36 * max(0, lun), nen=-.05 * lun, cLy=-30 * h ** .8 if bay else 0., cRy=-24 * h ** .8 if bay else 0., cLr=14 * h, cRr=-10 * h, cLx=-10 * h, cRx=10 * h, vaiL=15 + 14 * lun * (1 - tren) + 118 * tren, vaiR=15 + 14 * lun * (1 - tren) + 118 * tren, khuyuL=5 - 26 * lun * (1 - tren) + 152 * tren, khuyuR=5 - 26 * lun * (1 - tren) + 152 * tren,
             than=0., dau=0., gat=-.6 * tren + .5 * max(0, lun), tayL="xoe", tayR="xoe", mat="cuoi"); return d
def nhun(t, who, nhip=.5):       # nhún nhảy theo nhạc, nhịp = số giây mỗi phách
    d = dung(t, who); f = t / (4 * nhip); g = t / (2 * nhip); z = -1 if who == "T" else 1; a = z * math.sin(PI2 * g); e = math.tanh(1.8 * a) / math.tanh(1.8); n = .5 * (1 - math.cos(PI2 * t / nhip)); tr = .5 + .5 * math.tanh(2.6 * z * sin(f - .06)); ph = 1 - tr
    d.update(hx=15 * e, hy=6 + 15 * n, hong=5.5 * e, than=-9 * e, dau=6.5 * z * math.sin(PI2 * (g - .06)), quay=.8 * e, nen=-.02 * n, cLy=-13 * max(0, -e) ** 2 * 1., cRy=-13 * max(0, e) ** 2 * 0., cLr=0.,
             vaiL=34 + 84 * tr + 8 * a, khuyuL=-48 + 208 * tr + 14 * math.sin(PI2 * (g - .1)), vaiR=34 + 84 * ph - 8 * a, khuyuR=-48 + 208 * ph - 14 * math.sin(PI2 * (g - .1)), coL=12 * a * tr, coR=-12 * a * ph, tayL="nam", tayR="nam", mat="cuoi"); d["cLy"] = 0.; d["cRy"] = 0.; return d
def noi(t, k=0): return max(0., min(1., .42 + .3 * sin(t * 3.1 + k) + .3 * sin(t * 4.7 + 1.3 * k) * sin(t * .9))) * (1 - .9 * s1(sin(t / 1.9 + k), .72, .95))
def cam(t, who):         # ôm món đồ trước ngực, vừa khoe vừa nói
    d = dung(t, who); a = sin(t / 1.5 + (.3 if who == "T" else 0)); b = 6 * sin(t / 1.5 - .1)
    d.update(vaiL=38 + b, khuyuL=-62 + 1.4 * b, vaiR=38 + b, khuyuR=-62 + 1.4 * b, coL=0., coR=0., dau=5 * a, than=2.6 * a, hx=5 * a, hy=3 + 3 * sin(t / .75), quay=.4 * a, gat=.25 * sin(t / .75), noi=noi(t, .2 if who == "G" else .6), mat="vui"); return d
def giat(t, who):
    d = dung(t, who); q = 0 if who == "G" else .07; u = t - q; h = max(0., 1 - ((u - .27) / .17) ** 2) if u > .10 else 0; k = moc(u, (0, 0), (.09, -.25), (.26, 1.12), (.42, 1)); r = 3.2 * math.exp(-1.6 * max(0, u - .4)) * math.sin(PI2 * 8 * u) * s1(u, .35, .5)
    d.update(dy=-44 * h, cLy=-10 * h, cRy=-10 * h, hy=moc(u, (0, 0), (.09, 16), (.2, 0), (.44, 0), (.52, 15), (.72, 6)), nen=.03 * k, vaiL=15 + 58 * k + r, khuyuL=5 + 138 * k + r, vaiR=15 + 58 * k - r, khuyuR=5 + 138 * k - r, hx=r * .6, than=-3 * k if who == "G" else 3 * k, dau=-3 * k + r * .5, gat=-.8 * k, tayL="xoe", tayR="xoe", mat="soc"); return d
def cuoi(t, who):
    d = dung(t, who); f = t * 4.2; a = .5 - .5 * math.cos(PI2 * f); m = .75 + .25 * sin(t / 1.7)
    d.update(hy=5 + 4.5 * a * m, nen=-.014 * a * m, than=(5 if who == "T" else -5) + 1.5 * sin(t / 1.4), dau=(-6 if who == "T" else 6) + 2 * sin(t / 1.4 - .1), gat=-.7 + .35 * a, vaiL=42 + 2.5 * a, khuyuL=-58 + 3 * a, vaiR=42 + 2.5 * a, khuyuR=-58 + 3 * a, nhunL=3.5 * a, nhunR=3.5 * a, mat="cuoi"); return d
def goc(t, who):         # dáng chữ kí giống ảnh gốc
    d = dung(t, who); q = .06 if who == "T" else 0; u = t - q; h = max(0., 1 - ((u - .36) / .2) ** 2) if u > .1 else 0; k = moc(u, (0, 0), (.14, -.08), (.46, 1.06), (.66, 1)); n = moc(u, (0, 0), (.13, 24), (.22, 0), (.52, 0), (.62, 17), (.86, 0)) + 1.6 * (1 + sin(u / 1.4)) * s1(u, .9, 1.3)
    d.update(dy=-62 * h, cLy=-14 * h, cRy=-14 * h, hy=n, mat="goc")
    if who == "G": d.update(vaiL=15 + 45 * k, khuyuL=5 + 173 * k + 2 * sin(u / 1.4), vaiR=15 + 50 * k, khuyuR=5 + 150 * k - 2 * sin(u / 1.4), tayL="V" if u > .24 else "nam", tayR="V" if u > .24 else "nam", dau=3.5 * k + 1.2 * sin(u / 1.4), cRx=14 * k, hx=-3 * k)
    else: d.update(vaiL=15 + 25 * k, khuyuL=5 + 150 * k + 2 * sin(u / 1.4), tayL="chi" if u > .26 else "nam", vaiR=15 + 31 * k, khuyuR=5 - 45 * k, tayR="nam", dau=-1.5 * k + 1.2 * sin(u / 1.4), cRx=0., chan_da=u > .3, da=moc(u, (.3, 0), (.56, 1.12), (.74, 1)), hx=6 * k)
    return d
DONG_TAC = dict(dung=dung, thu_khop=thu_khop, chao=chao, di=di, nhay=nhay, nhun=nhun, cam=cam, giat=giat, cuoi=cuoi, goc=goc)

def _chop(u): return s1(u, 0, .07) * (1 - s1(u, .11, .24))
def dung_phim(who, kich_ban, dai, fps=60, hoa=.36, them=None):
    """kich_ban: [(giây bắt đầu, tên động tác hoặc hàm, thời gian hoà vào)]. Tính trước cả phim, trả hàm lấy tư thế theo giây."""
    kb = [(k[0], DONG_TAC[k[1]] if isinstance(k[1], str) else k[1], k[2] if len(k) > 2 else hoa) for k in kich_ban]; n = int(math.ceil(dai * fps)) + 2; F = []; doi_mat = []
    so = [k for k, v in MAC_DINH.items() if isinstance(v, float)]
    for i in range(n):
        t = i / fps; j = max(q for q in range(len(kb)) if kb[q][0] <= t + 1e-9); t0, f, h = kb[j]; p = tu_the(**f(t - t0, who))
        if j and t - t0 < h:
            a0, g, _ = kb[j - 1]; o = tu_the(**g(t - a0, who)); k = s1(t, t0, t0 + h)
            for c in so: p[c] = o[c] + (p[c] - o[c]) * k
            for c in ("tayL", "tayR"): p[c] = p[c] if k > .5 else o[c]
            if k < .4: p["mat"] = o["mat"]
        if them: p = them(t, p)
        F.append(p)
    # chớp mắt tự nhiên và chớp che lúc đổi nét mặt
    chop = [t for t in np.arange(1.1 if who == "G" else 1.9, dai, 2.7 if who == "G" else 3.1)]; dm = [i / fps for i in range(1, n) if F[i]["mat"] != F[i - 1]["mat"]]
    for i, p in enumerate(F):
        t = i / fps; c = max([_chop(t - x) for x in chop if not any(abs(x - y) < .5 for y in dm)] + [_chop(t - y + .09) for y in dm] + [0]); p["chop"] = max(p["chop"], c)
        p["nhai"] = max([p["nhai"]] + [max(0., 1 - abs(t - y) / .075) for y in dm])
    # quán tính tóc: lò xo có giảm chấn, bám theo góc và độ cao của đầu
    G = np.array([p["xoay"] + p["hong"] + p["than"] + p["dau"] + 2.2 * p["quay"] for p in F]); Y = np.array([p["dy"] + p["hy"] for p in F]); X = np.array([p["dx"] + p["hx"] for p in F]); dt = 1 / fps
    def lx(goc_, k, c, he):
        x = v = 0.; ra = []; g = np.gradient(np.gradient(goc_, dt), dt); g = np.convolve(np.pad(g, 3, mode="edge"), np.ones(7) / 7, "valid")
        for a in g:
            for _ in range(4): v += (-k * x - c * v - he * a) * dt / 4; x += v * dt / 4
            ra.append(x)
        return 1 * np.array(ra)
    em = lambda a, m: m * np.tanh(a / m)
    D, N, T = em(lx(G, 150, 9, .55), 16), em(lx(G, 95, 6, .8) + lx(X, 95, 6, .10), 24), em(lx(G, 210, 13, .5), 9); V = em(lx(Y, 150, 9, -.16), 20)
    for p, d, m, o, b in zip(F, D, N, T, V): p["duoi"], p["ngon"], p["toc"], p["bay"] = float(d), float(m), float(o), float(b)
    def lay(t): return F[max(0, min(n - 1, int(round(t * fps))))]
    lay.F = F; return lay
