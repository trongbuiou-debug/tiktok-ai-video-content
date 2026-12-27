"""Nợ và Đời trong bộ dựng video cũ. canh.py exec file này NGAY SAU engine.py. Không sửa gì trong skill-nguon.

    NO(im, x, y, cao, t, "chao", mat="cuoi", dau=5)      # Nợ, chân ở (x, y), cao tính bằng điểm trong khung()
    DOI(im, x, y, cao, t, "cam", cam=ham)                # Đời; cam(can, x, y) vẽ món đồ giữa hai tay
    NGUOI(...)["tay"] / ["dau"]                          # tọa độ bàn tay trái, phải và đỉnh đầu, để gắn đồ
    nen2(im, "comtam", t)                                # nền Sài Gòn có chuyển động; loại cũ thì chuyển cho nen()
Trong script.json vẫn ghi "B" cho Nợ, "M" cho Đời, thêm {"ten": "Nợ"} hoặc {"ten": "Đời"}. Miệng tự mở theo giọng."""
import skia
_NV = os.path.join(os.path.dirname(NO_DOI), "..")
sys.path.insert(0, os.path.join(_NV, "ma-nguon-khop"))
import khop, dong_tac
from PIL import Image as _I
CAO_GOC = 770.0                      # Đời cao khoảng 770 đơn vị, Nợ khoảng 715
def _chop_mat(t, lech): u = (t + lech) % 3.1; return max(0.0, 1 - abs(u - .1) / .1) if u < .2 else 0.0
def NGUOI(im, who, x, y, cao, t, dt="dung", xoay=0.0, cam=None, bong=True, lat=False, pha=0.0, hoa=None, **tt):
    """hoa=(động tác trước, t0): hoà từ động tác trước sang dt trong .3 giây kể từ t0."""
    f = lambda k, u: khop.tu_the(**(dong_tac.DONG_TAC[k](max(0.0, u), who)))
    p = f(dt, t - (hoa[1] if hoa else 0) + pha)
    if hoa and t - hoa[1] < .3:
        o = f(hoa[0], t + pha); k = ease((t - hoa[1]) / .3)
        for c, v in p.items():
            if isinstance(v, float) and isinstance(o.get(c), (int, float)): p[c] = o[c] + (v - o[c]) * k
    for k, v in tt.items(): p[k] = v
    p["noi"] = min(1.0, speaking("B" if who == "G" else "M", GT) * .95)
    p["chop"] = max(p["chop"], _chop_mat(GT, 0 if who == "G" else 1.4))
    p["duoi"] += 5 * math.sin(GT * 3.1); p["toc"] += 1.5 * math.sin(GT * 2.7); p["ngon"] += 6 * math.sin(GT * 3.7)
    co = cao / CAO_GOC; w, h = im.size; s = skia.Surface(w, h); c = s.getCanvas(); lon = im.size == (KW, KH); ox, oy = (OX, OY) if lon else (0, 0)
    c.translate(x + ox, y + oy)
    if xoay: c.rotate(xoay)
    m = c.getTotalMatrix(); J = khop.ve(c, who, p, 0, 0, co, lat=lat, bong=bong and not xoay, cam=cam)
    L = _I.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)); im.alpha_composite(L)
    dat = khop.XUONG[who]["dat"]; dau0 = khop.MAT_TAM[who]
    def ra(q):
        a = ((q[0] + p["dx"] - dat[0]) * (-co if lat else co), (q[1] + p["dy"] - dat[1]) * co); r = m.mapXY(*a) if hasattr(m, "mapXY") else m.mapPoints([skia.Point(*a)])[0]; return r.x() - ox, r.y() - oy
    return dict(tay=[ra([float(v) for v in J["tay"][b].W]) for b in (0, 1)], dau=ra([float(v) for v in J["D"](dau0)]))
def NO(im, x, y, cao, t, dt="dung", **k): return NGUOI(im, "G", x, y, cao, t, dt, **k)
def DOI(im, x, y, cao, t, dt="dung", **k): return NGUOI(im, "T", x, y, cao, t, dt, **k)

# ---------- nền Sài Gòn, thêm chuyển động ----------
exec(open(os.path.join(_NV, "boi-canh-sai-gon", "nen_sai_gon.py"), encoding="utf-8").read())
_chu_goc = _chu
def _chu(x, y, s, t, *a, **k): return _chu_goc(x, y, 9 if t == "NHỚ ĐÓNG TIỀN NHÀ" else s, t, *a, **k)      # tờ lịch hết tràn chữ
_sgp = {}
def _nghieng(im, b, g):                     # xoay cả nền quanh giữa khung, phóng vừa đủ để không lộ góc
    if abs(g) > .05:
        r = math.radians(abs(g)); s = math.cos(r) + 1.14 * im.height / im.width * math.sin(r); w, h = im.size
        b = b.rotate(g, resample=Image.BICUBIC, center=(w / 2, h * .55)); q = 1 / s
        b = b.resize((w, h), Image.BILINEAR, box=(w / 2 * (1 - q), h * .55 * (1 - q), w / 2 * (1 + q), h * .55 + h * .45 * q))
    im.paste(b, (0, 0))
def nen2(im, k, t=0.0, mo=0.0, nghieng=0.0):
    """nghieng: cả thành phố nghiêng bao nhiêu độ."""
    if k not in ("benthanh", "bensong", "comtam"): nen(im, k, t, mo); _nghieng(im, im.copy(), nghieng); return im
    if (k, mo) not in _sgp:
        a = nen_sg(k).convert("RGB"); _sgp[k, mo] = Image.blend(a, Image.new("RGB", (W, H), (255, 246, 226)), mo).convert("RGBA")
    a = _sgp[k, mo].copy(); d = ImageDraw.Draw(a)
    if k in ("benthanh", "comtam"):
        xe = _manh("xe", _xe, 236, 186); q = (t * .3 + .35) % 1; X = -260 + q * 1250
        if k == "comtam": _bay(a, xe, X, 800 + 3 * math.sin(t * 20))
        for z in range(5): u = (t * .5 + z / 5) % 1; r = 8 + 20 * u; x = 372 + 16 * math.sin(t * 2 + z * 1.7); y = 860 - 190 * u; o = Image.new("RGBA", (90, 90), (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse((45 - r, 45 - r, 45 + r, 45 + r), fill=(255, 255, 255, int(150 * (1 - u)))); _bay(a, o, x - 45, y - 45) if k == "comtam" else None
    if k == "bensong":
        for z in range(14): y = 776 + (z * 37) % 130; x = (z * 97 + 22 * math.sin(t * 1.3 + z)) % 700; d.line((x, y, x + 24 + 14 * math.sin(t * 2 + z), y), fill=(255, 224, 150), width=4)
    if im.size == (KW, KH):
        b = Image.new("RGBA", im.size); trai_nen(b, a); _nghieng(im, b, nghieng)
    else: im.paste(a, (0, 0))
    return im
