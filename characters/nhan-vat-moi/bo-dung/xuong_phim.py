"""Xưởng phim 1080x1920 cho Nợ và Đời (bản 2). canh.py exec file này rồi viết các hàm cảnh S0(c, t), S1(c, t)...

Cách vẽ: mọi thứ vẽ ở cỡ gấp đôi (2160x3840) rồi thu về 1080x1920. Từng món là một lớp PNG trong suốt do Pillow làm
(viền cùng độ dày, vệt sáng mép trên trái, bóng đổ mềm xuống phải), Skia chỉ dời, xoay, phóng các lớp đó nên không giật điểm ảnh.
Toạ độ luôn tính theo 1080x1920. Vùng không bị TikTok che: x 60..888, y 207..1460."""
import os, sys, math, json, random, subprocess, wave, io
from functools import lru_cache
import numpy as np, skia
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
_DAY = os.path.dirname(os.path.abspath(XUONG)); _NV = os.path.join(_DAY, "..")
sys.path[:0] = [os.path.join(_NV, "ma-nguon-khop"), os.path.join(GOI, "scripts")]
import khop, dong_tac, net_ve
SS = float(os.environ.get("SS", "2")); RONG, CAO, FPS_ = 1080, 1920, 30
# bảng 5 màu dùng xuyên suốt + mực viền + trắng kem
MUC, KEM_, DO, VANG, NGOC, TIM = "#33211F", "#FFF6E4", "#F0525A", "#FFC93C", "#35B5AC", "#22264B"
XANH = "#2FAE66"; VIEN = 7
_hex = lambda h, a=255: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) + (a,)
F1, F2 = os.path.join(GOI, "fonts", "Baloo2.ttf"), os.path.join(GOI, "fonts", "Nunito.ttf")
LAY_ = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)

# ---------- nhịp ----------
def _01(x): return 0.0 if x < 0 else 1.0 if x > 1 else x
def ra(x): x = _01(x); return 1 - (1 - x) ** 4                   # nhanh lúc đầu, chậm dần lúc dừng
def vo(x): x = _01(x); return x ** 3
def em(x): x = _01(x); return x * x * (3 - 2 * x)
def nay(x, qua=1.9):                                              # phóng quá cỡ một chút rồi co về
    x = _01(x); return 1 + (qua + 1) * (x - 1) ** 3 + qua * (x - 1) ** 2 if x > 0 else 0.0
def kf(t, *m):                                                    # (giây, giá trị[, hàm]) nối nhau
    if t <= m[0][0]: return m[0][1]
    for a, b in zip(m, m[1:]):
        if t < b[0]: return a[1] + (b[1] - a[1]) * (b[2] if len(b) > 2 else ra)((t - a[0]) / (b[0] - a[0]))
    return m[-1][1]
def tat(t, t0, dai=.35): u = (t - t0) / dai; return (1 - u) ** 2 if 0 <= u < 1 else 0.0     # cú giật tắt dần
def lac(t, t0, dai=.4, bien=18): k = bien * tat(t, t0, dai); return k * math.sin(t * 83), k * math.cos(t * 97)
def rot_nay(t, t0, tu=-900, dai=.34):                             # rơi xuống rồi nảy: trả (y lệch, co giãn)
    u = (t - t0) / dai
    if u < 0: return tu, 0
    if u < 1: return tu * (1 - u * u), .06
    v = (u - 1) * dai; return -60 * abs(math.sin(v * 11)) * math.exp(-v * 7), -.22 * math.exp(-v * 9) * math.cos(v * 26)

# ---------- lớp ----------
class Lop:
    def __init__(s, im, w, h): s.im, s.w, s.h = im, w, h
def _sk(a): return skia.Image.fromarray(np.ascontiguousarray(np.array(a.convert("RGBA"))), colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()
def lam_lop(a, bong=1.0, sang=1.0, trong=VIEN + 2, k=2.0):
    """a: ảnh PIL ở cỡ gấp k. Thêm vệt sáng mép trên trái và bóng đổ mềm."""
    p = int(44 * k); n = Image.new("RGBA", (a.width + 2 * p, a.height + 2 * p), (0, 0, 0, 0)); al = Image.new("L", n.size, 0); al.paste(a.getchannel("A"), (p, p))
    if bong:
        b = Image.new("L", n.size, 0); b.paste(al, (int(9 * k), int(15 * k))); b = b.resize((n.width // 4, n.height // 4)).filter(ImageFilter.GaussianBlur(11 * k / 4)).resize(n.size).point(lambda v: int(v * .34 * bong)); q = Image.new("RGBA", n.size, _hex(MUC)); q.putalpha(b); n = q
    d = Image.new("RGBA", n.size, (0, 0, 0, 0)); d.paste(a, (p, p)); n.alpha_composite(d)
    if sang:
        z = max(1, int(trong * k * .5)); nho = al.resize((al.width // 2, al.height // 2)).filter(ImageFilter.MinFilter(2 * (z // 2) + 1)).filter(ImageFilter.MinFilter(3)); dich = Image.new("L", nho.size, 0); o = int(4.5 * k / 2 + 1); dich.paste(nho, (o, o + 1))
        r = ImageChops.subtract(nho, dich).resize(al.size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(.8 * k)).point(lambda v: int(v * .5 * sang)); q = Image.new("RGBA", n.size, (255, 255, 255, 255)); q.putalpha(r); n.alpha_composite(q)
    return Lop(_sk(n), n.width / k, n.height / k)
def dan(c, L, x, y, k=1.0, rot=0.0, sx=1.0, sy=1.0, mo=1.0, neo=(.5, .5)):
    """Dán lớp, điểm neo đặt tại (x, y)."""
    if k <= .01 or mo <= .01: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k * sx, k * sy)
    c.drawImageRect(L.im, skia.Rect.MakeXYWH(-L.w * neo[0], -L.h * neo[1], L.w, L.h), LAY_, skia.Paint(AntiAlias=True, Alphaf=min(1, mo))); c.restore()
@lru_cache(None)
def pfont(co, f=1):
    q = ImageFont.truetype(F1 if f == 1 else F2, int(co))
    try: q.set_variation_by_axes([800])
    except Exception: pass
    return q
@lru_cache(None)
def lop_svg(body, w, h, bong=1.0, sang=1.0, defs="", k=2.0):
    import cairosvg
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w*k)}" height="{int(h*k)}" viewBox="0 0 {w} {h}"><defs>{defs}</defs><g stroke-linejoin="round" stroke-linecap="round">{body}</g></svg>'
    return lam_lop(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert("RGBA"), bong, sang, k=k)
def r_(x, y, w, h, f, r=0, v=VIEN, them=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"' + (f' stroke="{MUC}" stroke-width="{v}"' if v else "") + f' {them}/>'
def p_(d, f="none", v=VIEN, s=MUC, them=""): return f'<path d="{d}" fill="{f}"' + (f' stroke="{s}" stroke-width="{v}"' if v else "") + f' stroke-linejoin="round" stroke-linecap="round" {them}/>'
def c_(x, y, r, f, v=VIEN, ry=None): return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}" fill="{f}"' + (f' stroke="{MUC}" stroke-width="{v}"' if v else "") + "/>"
def g_(b, t): return f'<g transform="{t}">{b}</g>'
def sv(c, body, x=0, y=0, k=1.0, rot=0.0, bong=True):            # hình đổi dáng theo từng khung, vẽ thẳng
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    f = lambda q: khop._dom(f'<svg xmlns="http://www.w3.org/2000/svg">{body}</svg>').render(q)
    co_bong(c, f) if bong else f(c)
    c.restore()
def co_bong(c, f, dx=8, dy=13, mo=9, dam=80):
    """Vẽ f(canvas) kèm bóng đổ mềm. Bóng làm ở cỡ 1/4 màn hình nên nhanh hơn đổ bóng thẳng trên khung 2160x3840 cả chục lần."""
    r = skia.PictureRecorder(); q = r.beginRecording(skia.Rect.MakeLTRB(-6000, -6000, 6000, 6000)); kq = f(q); p = r.finishRecordingAsPicture(); M = c.getTotalMatrix(); n = 4; s = skia.Surface(RONG // n, CAO // n); d = s.getCanvas()
    z = 1 / (n * SS); d.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(mo / n, mo / n), ColorFilter=skia.ColorFilters.Blend(skia.Color(51, 33, 31, dam), skia.BlendMode.kSrcIn))); d.scale(z, z); d.concat(M); d.drawPicture(p); d.restore()
    al = s.toarray()[..., 3]; hg, ct = np.flatnonzero(al.any(1)), np.flatnonzero(al.any(0))      # chỉ vẽ phần có bóng, nhanh hơn nhiều
    if len(hg):
        b = skia.Rect.MakeLTRB(max(0, int(ct[0]) - 2), max(0, int(hg[0]) - 2), min(s.width(), int(ct[-1]) + 3), min(s.height(), int(hg[-1]) + 3)); c.save(); c.resetMatrix(); c.translate(dx * SS, dy * SS); c.scale(n * SS, n * SS); c.drawImageRect(s.makeImageSnapshot(), b, b, skia.SamplingOptions(skia.FilterMode.kLinear), None, skia.Canvas.kStrict_SrcRectConstraint); c.restore()
    c.drawPicture(p); return kq
@lru_cache(None)
def nhan(to, nho="", mau=DO, chu="#FFFFFF", co=74, xoay=-3):
    """Miếng dán chữ: dòng nhỏ ở trên, dòng to ở dưới."""
    k = 2; f = pfont(co * k); fn = pfont(co * .5 * k); w = max(f.getlength(to), fn.getlength(nho) if nho else 0) + co * .9 * k; h = (co * 1.32 + (co * .62 if nho else 0)) * k; v = VIEN * k
    a = Image.new("RGBA", (int(w + 2 * v), int(h + 2 * v + 10 * k)), (0, 0, 0, 0)); d = ImageDraw.Draw(a); d.rounded_rectangle((0, 8 * k, a.width - 1, a.height - 1), co * .3 * k, fill=_hex(MUC)); d.rounded_rectangle((0, 0, a.width - 1, a.height - 1 - 9 * k), co * .3 * k, fill=_hex(MUC)); d.rounded_rectangle((v, v, a.width - 1 - v, a.height - 1 - 9 * k - v), co * .22 * k, fill=_hex(mau))
    y = v + h * .5
    if nho: d.text((a.width / 2, v + co * .40 * k), nho, font=fn, fill=_hex(chu), anchor="mm"); y = v + co * 1.24 * k
    d.text((a.width / 2, y), to, font=f, fill=_hex(chu), anchor="mm"); a = a.rotate(-xoay, resample=Image.BICUBIC, expand=True) if xoay else a
    return lam_lop(a, 1, 0)
def dan_nhan(c, t, t0, x, y, *a, den=9e9, **k):                   # hiện ra kiểu phóng quá cỡ rồi co về, hết giờ thì thu lại
    if t0 <= t < den: dan(c, nhan(*a, **k), x, y, nay((t - t0) / .3) * (1 - vo((t - den + .12) / .12)) * (1 + .012 * math.sin(t * 5)), 5 * tat(t, t0, .5) * math.sin(t * 30))
@lru_cache(None)
def chu_to(s, mau=KEM_, co=150, vien=14):
    k = 2; f = pfont(co * k); w = int(f.getlength(s) + 4 * vien * k); a = Image.new("RGBA", (w, int(co * 1.5 * k)), (0, 0, 0, 0)); ImageDraw.Draw(a).text((w / 2, a.height / 2), s, font=f, fill=_hex(mau), stroke_width=vien * k, stroke_fill=_hex(MUC), anchor="mm"); return lam_lop(a, 1.3, 0)
@lru_cache(None)
def dong_nho(s, co=30):
    k = 2; f = pfont(co * k, 2); w = int(f.getlength(s) + 36 * k); a = Image.new("RGBA", (w, int(co * 1.7 * k)), (0, 0, 0, 0)); d = ImageDraw.Draw(a); d.rounded_rectangle((0, 0, w - 1, a.height - 1), 14 * k, fill=_hex(TIM, 205)); d.text((w / 2, a.height / 2), s, font=f, fill=(255, 255, 255, 255), anchor="mm"); return lam_lop(a, 0, 0)

# ---------- máy quay nhiều lớp ----------
class May:
    """Lớp gần chạy nhanh, lớp xa chạy chậm. sau: 0 là đứng yên (rất xa), 1 là ngang nhân vật, >1 là tiền cảnh."""
    def __init__(s, c, z=1.0, x=540, y=960, rot=0.0, dich=(0, 0)): s.c, s.z, s.x, s.y, s.rot, s.d = c, z, x, y, rot, dich
    def lop(s, sau=1.0, rot=True):
        c = s.c; c.save(); z = s.z ** sau if sau <= 1 else s.z ** sau; c.translate(540 + s.d[0] * sau, 960 + s.d[1] * sau); c.rotate(s.rot if rot else 0); c.scale(z, z); c.translate(-540 - (s.x - 540) * sau, -960 - (s.y - 960) * sau); return _Tra(c)
class _Tra:
    def __init__(s, c): s.c = c
    def __enter__(s): return s.c
    def __exit__(s, *a): s.c.restore()

def ngua_len(c, k=.22, day=1920):
    """Góc từ dưới lên: càng lên cao càng thu nhỏ lại, vật ở giữa khung trông to và oai. Gọi trong c.save()/c.restore()."""
    M = skia.Matrix(); M.setAll(1, 0, 0, 0, 1, 0, 0, -k / 1920, 1); c.translate(540, day); c.concat(M); c.translate(-540, -day)

# ---------- nền ----------
exec(open(os.path.join(GOI, "scripts", "ve_co_ban.py"), encoding="utf-8").read().replace("def ease_out_back", "def _eob"), _co := {"GOI": GOI, "__name__": "co"})
_co["np"] = np; _co["lru_cache"] = lru_cache; exec("def dan(" + open(os.path.join(GOI, "scripts", "bear_d.py"), encoding="utf-8").read().split("def dan(")[1], _co)
for _f in (os.path.join(GOI, "scripts", "nen_viet.py"), os.path.join(_NV, "boi-canh-sai-gon", "nen_sai_gon.py")): exec(open(_f, encoding="utf-8").read(), _co)
_cg = _co["_chu"]; _co["_chu"] = lambda x, y, s, t, *a, **k: _cg(x, y, 9 if t == "NHỚ ĐÓNG TIỀN NHÀ" else s, t, *a, **k)
@lru_cache(None)
def nen_lop(k, mo=7.0, nhat=.16, tx=0.0, s=2.0, dat=1440):
    """Hậu cảnh phố phường: nhạt và mờ nhẹ. tx: dời ngang trong tranh gốc. dat: độ cao mặt đất trên màn hình."""
    if k in ("benthanh", "bensong", "comtam"): b, df = _co["_tinh_sg"](k)
    else: b, df = _co["_tinh"](k)
    import cairosvg
    q = f'<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="3200" viewBox="0 0 720 1280"><defs>{df}</defs><g stroke-linejoin="round" stroke-linecap="round">{b}</g></svg>'
    a = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=q.encode()))).convert("RGB"); a = Image.blend(a, Image.new("RGB", a.size, _hex(KEM_)[:3]), nhat).filter(ImageFilter.GaussianBlur(mo * 2.5 / s)); return _sk(a), tx, s, dat
def ve_nen(c, k, **kw):
    im, tx, s, dat = nen_lop(k, **kw); w, h = 720 * s, 1280 * s; c.drawImageRect(im, skia.Rect.MakeXYWH(540 - w / 2 + tx, dat - 945 * s, w, h), LAY_, skia.Paint(AntiAlias=True))
    # vá trên dưới khi máy lùi hoặc nghiêng
@lru_cache(None)
def _toi_goc():
    y, x = np.mgrid[0:480, 0:270]; r = np.hypot((x - 135) / 190, (y - 225) / 330); a = np.zeros((480, 270, 4), np.uint8); a[..., :3] = _hex(MUC)[:3]; a[..., 3] = np.clip((r - .72) / .75, 0, 1) ** 1.6 * 120; return _sk(Image.fromarray(a))
def toi_goc(c, k=1.0): c.drawImageRect(_toi_goc(), skia.Rect.MakeWH(RONG, CAO), LAY_, skia.Paint(Alphaf=k))
def nen_mau(c, t, mau, dam, tia=0.0, cx=540, cy=900):
    """Nền một màu nhạt có quầng sáng, tia quay chậm và vài đốm mờ trôi."""
    q = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(cx, cy), 1250, [skia.Color(*_hex(mau)[:3]), skia.Color(*_hex(dam)[:3])])); c.drawRect(skia.Rect.MakeLTRB(-900, -900, 1980, 2900), q)
    if tia:
        p = skia.Path()
        for i in range(12): a = t * .22 + i * math.pi / 6; b = a + math.pi / 13; p.moveTo(cx, cy); p.lineTo(cx + 2300 * math.cos(a), cy + 2300 * math.sin(a)); p.lineTo(cx + 2300 * math.cos(b), cy + 2300 * math.sin(b)); p.close()
        c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(cx, cy), 1300, [skia.Color(255, 255, 255, int(150 * tia)), skia.Color(255, 255, 255, 0)])))
    rd = random.Random(4)
    for i in range(11): x = rd.uniform(-50, 1130) + 26 * math.sin(t * .5 + i); y = (rd.uniform(0, 1900) - t * (14 + 10 * rd.random())) % 1950; c.drawCircle(x, y, rd.uniform(8, 30), skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, 60)))

# ---------- hiệu ứng ----------
def tia_toc(c, t, k=1.0, cx=540, cy=900, mau="#FFFFFF", trong=430):     # vạch tốc độ chĩa vô giữa
    if k <= .02: return
    rd = random.Random(int(t * 15)); p = skia.Path()
    for i in range(46): a = rd.random() * 6.283; r = trong + rd.random() * 260 + 500 * (1 - k); w = .012 + .02 * rd.random(); p.moveTo(cx + r * math.cos(a), cy + r * 1.35 * math.sin(a)); p.lineTo(cx + 1900 * math.cos(a - w), cy + 1900 * math.sin(a - w)); p.lineTo(cx + 1900 * math.cos(a + w), cy + 1900 * math.sin(a + w)); p.close()
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(*_hex(mau)[:3], int(215 * k))))
def giay_mau(c, t, t0, x=540, y=900, n=46, manh=1.0):                   # pháo giấy bung ra rồi rơi
    u = t - t0
    if not 0 <= u < 2.4: return
    rd = random.Random(9)
    for i in range(n):
        a = rd.uniform(-2.9, -.25); v = rd.uniform(700, 1700) * manh; k = (1 - math.exp(-2.6 * u)) / 2.6; X = x + v * math.cos(a) * k; Y = y + v * math.sin(a) * k + 420 * u * u; c.save(); c.translate(X, Y); c.rotate(rd.uniform(0, 360) + 420 * u * rd.choice((-1, 1))); c.scale(1, abs(math.cos(u * rd.uniform(5, 10) + i)) + .1)
        c.drawRect(skia.Rect.MakeXYWH(-13, -8, 26, 16), skia.Paint(AntiAlias=True, Color=skia.Color(*_hex((DO, VANG, NGOC, KEM_, TIM)[i % 5])[:3], int(255 * _01((2.4 - u) / .5))))); c.restore()
def vong_song(c, t, t0, x, y, r=150, mau=VANG, day=13, dai=.55, ry=None):      # vòng tròn loang ra chỉ chỗ
    u = (t - t0) / dai
    if 0 <= u < 1: q = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=day * (1 - u) + 2, Color=skia.Color(*_hex(mau)[:3], int(255 * (1 - u)))); R = r * (.5 + .9 * ra(u)); k = (ry or r) / r; c.drawOval(skia.Rect.MakeLTRB(x - R, y - R * k, x + R, y + R * k), q)
def no_sao(c, t, t0, x, y, chu, mau=DO, r=170, den=9e9):             # bong bóng nổ kiểu truyện tranh
    if not t0 <= t < den: return
    dan(c, _sao(chu, mau, r), x, y, nay((t - t0) / .22, 2.6) * (1 - vo((t - den + .12) / .12)), -8 + 7 * tat(t, t0, .5) * math.sin(t * 40))
@lru_cache(None)
def _sao(chu, mau, r):
    k = 2; R = int(r * 1.35 * k); a = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0)); d = ImageDraw.Draw(a); rd = random.Random(len(chu))
    P = [(R + (r * k if i % 2 == 0 else r * .74 * k) * (1.22 if i % 2 == 0 else 1.1) * math.cos(i * math.pi / 13) * (1 + .06 * rd.random()), R + (r * k if i % 2 == 0 else r * .74 * k) * .86 * math.sin(i * math.pi / 13)) for i in range(26)]
    d.polygon(P, fill=_hex(mau)); d.line(P + P[:2], fill=_hex(MUC), width=VIEN * k, joint="curve"); co = int(r * .62 * k)
    while pfont(co).getlength(chu) > r * 1.55 * k: co -= 2
    d.text((R, R), chu, font=pfont(co), fill=_hex(KEM_), stroke_width=6 * k, stroke_fill=_hex(MUC), anchor="mm"); return lam_lop(a, 1, 0)
def loe_trang(c, k):
    if k > .01: c.drawRect(skia.Rect.MakeWH(RONG, CAO), skia.Paint(Color=skia.Color(255, 250, 235, int(255 * _01(k)))))
def bong_san(c, x, y, rx, ry=None, k=1.0):                       # bóng dưới chân, dưới đồ vật
    c.drawOval(skia.Rect.MakeLTRB(x - rx, y - (ry or rx * .16), x + rx, y + (ry or rx * .16)), skia.Paint(AntiAlias=True, Color=skia.Color(51, 33, 31, int(105 * k)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 11)))
def mui_ten(c, x0, y0, x1, y1, mau=DO, v=20):
    a = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0); sv(c, p_(f"M0 {-v*.5} H{L-v*2} V{-v*1.35} L{L} 0 L{L-v*2} {v*1.35} V{v*.5} H0 Z", mau), x0, y0, 1, math.degrees(a))

# ---------- nhân vật ----------
def _chop(t, lech): u = (t + lech) % 2.9; return max(0.0, 1 - abs(u - .09) / .09) if u < .18 else 0.0
DANG = {"tay_hong": dict(vaiL=44, khuyuL=-52, vaiR=44, khuyuR=-52), "chi_trai": dict(vaiL=86, khuyuL=116, tayL="chi"), "chi_phai": dict(vaiR=86, khuyuR=116, tayR="chi"), "len_phai": dict(vaiR=118, khuyuR=165, tayR="xoe", vaiL=44, khuyuL=-52), "la_lang": dict(vaiL=88, khuyuL=166, vaiR=88, khuyuR=166, tayL="xoe", tayR="xoe"), "xoe": dict(vaiL=62, khuyuL=140, vaiR=62, khuyuR=140, tayL="xoe", tayR="xoe"), "xoe_phai": dict(vaiR=66, khuyuR=150, tayR="xoe"), "xoe_trai": dict(vaiL=66, khuyuL=150, tayL="xoe"), "om": dict(vaiL=38, khuyuL=-62, vaiR=38, khuyuR=-62), "gay_co": dict(vaiR=52, khuyuR=168, tayR="xoe"), "len_troi": dict(vaiL=128, khuyuL=168, vaiR=128, khuyuR=168, tayL="xoe", tayR="xoe")}
def nv(c, who, x, y, cao, t, dang="", tu=None, dt="dung", moc_=0.0, cam=None, bong=True, noi=None, vien_bong=True, **tt):
    """who: "G" Nợ, "T" Đời. dang: tư thế tay; tu=(tư thế cũ, giây đổi) để tay chạy mượt sang tư thế mới. dt: động tác trong dong_tac.py, tính từ giây moc_."""
    p = khop.tu_the(**dong_tac.DONG_TAC[dt](max(0.0, t - moc_), who))
    def ap(q, ten):
        for a, b in DANG.get(ten, {}).items(): q[a] = b
        return q
    moi = ap(dict(p), dang)
    if tu:
        cu = ap(dict(p), tu[0]); k = nay((t - tu[1]) / .28, 1.2) if t > tu[1] else 0
        for a, b in moi.items(): moi[a] = cu[a] + (b - cu[a]) * k if isinstance(b, float) or (isinstance(b, int) and not isinstance(b, bool)) else (b if k > .4 else cu[a])
    p = moi; p.update(tt); p["noi"] = min(1.0, noi_muc(who, GT) * 1.05) if noi is None else noi
    p["chop"] = max(p["chop"], 0 if p["mat"] == "soc" else _chop(GT, 0 if who == "G" else 1.3)); p["duoi"] += 6 * math.sin(GT * 3.1); p["toc"] += 2 * math.sin(GT * 2.7); p["ngon"] += 7 * math.sin(GT * 3.7)
    if p["noi"] > .1: p["gat"] += .35 * math.sin(GT * 11) * p["noi"]; p["dau"] += 1.6 * math.sin(GT * 7)
    co = cao / 770.0; dat = khop.XUONG[who]["dat"]
    f = lambda q: khop.ve(q, who, p, x, y, co, bong=bong, cam=cam); J = co_bong(c, f) if vien_bong else f(c)
    v = lambda q: (x + (float(q[0]) + p["dx"] - dat[0]) * co, y + (float(q[1]) + p["dy"] - dat[1]) * co)
    return dict(tay=[v(J["tay"][b].W) for b in (0, 1)], dau=v(J["D"](khop.MAT_TAM[who])), co=v(J["N"](khop.XUONG[who]["co"])))
def dau_nam(c, x, y, k, goc, mat="vui", chop=0.0, noi=0.0, who="T", **tt):
    """Cái đầu nằm ngang (đỉnh đầu hướng trái), chân cổ ở (x, y), goc > 0 là ngóc lên."""
    p = khop.tu_the(mat=mat, chop=chop, noi=noi, **tt); cx, cy = khop.XUONG[who]["co"]; c.save(); c.translate(x, y); c.rotate(-90 + goc); c.scale(k, k); c.translate(-cx, -cy); co_bong(c, lambda q: khop.dau(q, who, p, khop.Bien())); c.restore()
def tay_minh(c, x, y, k, rot, kieu="xoe", who="G"):               # góc thứ nhất: bàn tay mình từ mép dưới đưa vào
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); co_bong(c, lambda q: _tay_minh(q, who, kieu)); c.restore()
def _tay_minh(c, who, kieu):
    ao, bong, muc = net_ve.AO[who]
    khop._dom(f'<svg xmlns="http://www.w3.org/2000/svg">{net_ve.to("M-26 0 C-34 60 -44 190 -50 420 L-58 1000 H58 L50 420 C44 190 34 60 26 0 Z", ao, 3.6, muc)}{net_ve.to("M-24 8 C-32 60 -42 190 -47 416 L-55 997 H-30 L-24 416 C-22 200 -14 70 -10 8 Z", bong)}</svg>').render(c); khop._dom(f'<svg xmlns="http://www.w3.org/2000/svg">{net_ve.co_tay_ao(who, 27)}</svg>').render(c); c.translate(0, -13); khop.ban_tay(c, who, kieu)

# ---------- lời thoại, giờ giấc ----------
SCRIPT = json.load(open(f"{VD}/script.json", encoding="utf-8")); DURS = json.load(open(f"{VD}/durs.json")); PAUSE, CUOI = .12, .16
NGHI, SC_START, SC_LEN, SENT = globals().get("NGHI", {}), [], [], []; _t = 0.0
for i, ds in enumerate(DURS):
    r = 0.0; L = []; SC_START.append(_t)
    for j, d in enumerate(ds): r += NGHI.get((i, j), 0); L.append((r, d)); r += d + PAUSE
    SENT.append(L); SC_LEN.append(r - PAUSE + CUOI + NGHI.get((i, "cuoi"), 0)); _t += SC_LEN[-1]
TOTAL = _t; NF = int(TOTAL * FPS_) + 4; TALK = {"B": np.zeros(NF), "M": np.zeros(NF), "X": np.zeros(NF)}
for i, sc in enumerate(SCRIPT):
    for j, x in enumerate(sc):
        with wave.open(f"{VD}/vo/{i}_{j}.wav") as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.; sr = w.getframerate()
        h = sr // FPS_; m = np.array([np.sqrt(np.mean(a[k:k + h] ** 2)) for k in range(0, len(a) - h, h)]); m = np.clip(m / (np.percentile(m, 90) + 1e-6), 0, 1); s = int((SC_START[i] + SENT[i][j][0]) * FPS_); n = min(len(m), NF - s); TALK[x[0]][s:s + n] = m[:n]
for k in TALK: TALK[k] = np.convolve(TALK[k], [.25, .5, .25], "same")
def noi_muc(who, gt): f = int(gt * FPS_); return float(TALK["B" if who == "G" else "M"][min(NF - 1, max(0, f))])
def _khe(p):                                                      # các quãng lặng từ 0,09 giây trở lên trong một câu đã thu
    with wave.open(p) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.; h = w.getframerate() // 100
    e = np.array([np.sqrt(np.mean(a[k:k + h] ** 2)) for k in range(0, len(a) - h, h)]); q = list(e < .06 * np.percentile(e, 95)) + [False]; o = []; st = None
    for k, v in enumerate(q):
        if v and st is None: st = k
        if not v and st is not None:
            if k - st >= 9: o.append((st / 100, k / 100))
            st = None
    return o
KHE = {x[1]: _khe(f"{VD}/vo/{i}_{j}.wav") for i, sc in enumerate(SCRIPT) for j, x in enumerate(sc)}
@lru_cache(None)
def tu_gio(text, dur):
    """Giờ của từng chữ: chia theo độ dài chữ, nhưng ghim chỗ có dấu câu vô đúng quãng lặng thật trong bản thu."""
    ws = text.split(); q = [len(w) + 2 for w in ws]; q5 = [v + (5 if w[-1] in ",.?!:" else 0) for w, v in zip(ws, q)]; gh = []; truoc = 0
    for i, w in enumerate(ws[:-1]):
        if w[-1] in ",.?!:":
            uoc = (sum(q5[:i + 1]) - 2.5) / sum(q5) * dur; k = [g for g in KHE.get(text, []) if g[0] > truoc + .05 and abs(sum(g) / 2 - uoc) < .42]
            if k: g = max(k, key=lambda g: (g[1] - g[0]) - .3 * abs(sum(g) / 2 - uoc)); gh.append((i, g)); truoc = g[1]
    o = []; a = 0; t0 = 0.0
    for i, (t1, t2) in gh + [(len(ws) - 1, (dur, dur))]:
        s = sum(q[a:i + 1]); x = 0
        for w, v in zip(ws[a:i + 1], q[a:i + 1]): o.append((w, t0 + x / s * (t1 - t0), t0 + (x + v) / s * (t1 - t0))); x += v
        a = i + 1; t0 = t2
    return o
_s = lambda w: w.lower().strip(",.?!:")
def moc(i, j, m):
    if isinstance(m, tuple): return moc(i, j, m[0]) + m[1]
    a, d = SENT[i][j]; a += SC_START[i]
    if m == "cuoi": return a + d
    if isinstance(m, str):
        for w, x, _ in tu_gio(SCRIPT[i][j][1], d):
            if _s(w) == _s(m): return a + x
        sys.exit(f"Cảnh {i} câu {j} không có chữ '{m}'")
    return a + m
def luc(j, m, i=None): i = SC if i is None else i; return moc(i, j, m) - SC_START[i]
SC = 0; GT = 0.0
# phụ đề: từng chữ hiện theo lời, chữ đang nói sáng nhất
_PD = []
for i, sc in enumerate(SCRIPT):
    for j, x in enumerate(sc):
        if (i, j) in globals().get("AN_PHU_DE", set()): continue
        a0 = SC_START[i] + SENT[i][j][0]; cau = [[]]
        for w in tu_gio(x[1], SENT[i][j][1]):                     # ngắt theo dấu câu, ý dài quá thì chẻ đôi cho cân
            if cau[-1] and (cau[-1][-1][0][-1] in ".?!:" or (cau[-1][-1][0][-1] == "," and sum(len(q[0]) + 1 for q in cau[-1]) > 13)): cau.append([])
            cau[-1].append(w)
        for ws in cau:
            dai = [len(q[0]) + 1 for q in ws]; n = math.ceil(sum(dai) / 34); cum = [[] for _ in range(n)]; do_ = 0
            for q, l in zip(ws, dai): cum[min(n - 1, int((do_ + l / 2) / sum(dai) * n))].append(q); do_ += l
            _PD += [(x[0], [(q, a0 + a, a0 + b) for q, a, b in k]) for k in cum if k]
@lru_cache(None)
def _chu_pd(w, mau, co=60):
    k = 2; f = pfont(co * k, 1); a = Image.new("RGBA", (int(f.getlength(w) + 12 * k), int(co * 1.5 * k)), (0, 0, 0, 0)); ImageDraw.Draw(a).text((6 * k, a.height / 2), w, font=f, fill=_hex(mau), anchor="lm"); return Lop(_sk(a), a.width / k, a.height / k)
def phu_de(c, gt, y=PD_Y if "PD_Y" in globals() else 290):
    n = [q for q in _PD if q[1][0][1] - .03 <= gt]
    if not n: return
    who, ws = n[-1]
    if gt > ws[-1][2] + .28: return
    dong, d, l = [], [], 0; tran = max(17, sum(len(w[0]) + 1 for w in ws) / 2 + 3)
    for w in ws:
        if d and l + len(w[0]) > tran: dong.append(d); d, l = [], 0
        d.append(w); l += len(w[0]) + 1
    dong.append(d); vm = {"B": "#FF8FA3", "X": "#C9A2FF"}.get(who, "#5FD6CC")
    for d in dong:
        hien = [w for w in d if w[1] - .03 <= gt]
        if not hien: break
        tong = sum(_chu_pd(w[0], KEM_).w + 6 for w in d); x = 540 - tong / 2; x1 = x + sum(_chu_pd(w[0], KEM_).w + 6 for w in hien[:-1]) + (_chu_pd(hien[-1][0], KEM_).w + 6) * ra((gt - hien[-1][1] + .05) / .12)
        o = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 20, y - 41, x1 + 14, y + 41), 20, 20); c.drawRRect(o, skia.Paint(AntiAlias=True, Color=skia.Color(*_hex(TIM)[:3], 236))); c.drawRRect(o, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color=skia.Color(*_hex(vm)[:3])))
        for w in hien: L = _chu_pd(w[0], VANG if w is hien[-1] and gt < w[2] + .1 else KEM_); k = nay((gt - w[1] + .04) / .16, 2.2); dan(c, L, x + L.w / 2, y + 3, .7 + .3 * k, mo=_01((gt - w[1] + .05) / .07)); x += L.w + 6
        y += 88

# ---------- chuyển cảnh ----------
CHUYEN = globals().get("CHUYEN", {})      # {cảnh: ("quet", hướng)} | ("chui", x, y) | ("bay", hàm vẽ(c, p)) ; không khai là cắt thẳng, món chính tự bật vào
def _ve_canh(i, t):
    global SC
    SC = i; s = skia.Surface(int(RONG * SS), int(CAO * SS)); c = s.getCanvas(); c.scale(SS, SS); c.clear(skia.Color(*_hex(KEM_)[:3])); CANH[i](c, t); return s, c
def _pil(s): return Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert("RGB")
def _thu(s): a = _pil(s); return a.resize((RONG, CAO), Image.BOX if SS == 2 else Image.LANCZOS) if a.size != (RONG, CAO) else a
def khung_hinh(gt, chu=True):
    global GT
    GT = gt; i = max(k for k in range(len(CANH)) if SC_START[k] - (CHUYEN.get(k, ("",))[0] in ("quet", "chui", "bay")) * .16 <= gt or k == 0); t = gt - SC_START[i]; cc = CHUYEN.get(i); D = .16
    if cc and i and t < .2 and cc[0] != "cat":
        p = _01((t + D) / (D + .2)); a, _ = _ve_canh(i - 1, SC_LEN[i - 1] + min(t, .16)) if (p < .5 or cc[0] == "quet") else (None, None); b, _ = _ve_canh(i, max(0, t)) if (p >= .5 or cc[0] == "quet") else (None, None)
        if cc[0] == "quet":
            h = cc[1]; e = p * p * (3 - 2 * p); e = e * e * (3 - 2 * e); A, B = _thu(a), _thu(b); o = Image.new("RGB", (RONG, CAO)); dx = int(RONG * e); o.paste(A, (-h * dx, 0)); o.paste(B, (h * (RONG - dx), 0)); v = 1 - abs(2 * p - 1); 
            q = int(105 * v ** 2); im = o.filter(ImageFilter.BoxBlur((q, 0))).filter(ImageFilter.BoxBlur((q // 2, 0))) if q > 1 else o
        elif cc[0] == "chui":
            X, Y = cc[1:3]; im = _thu(a if p < .5 else b); z = 1 + 5 * (p / .5) ** 3 if p < .5 else 1 + .7 * (1 - (p - .5) / .5) ** 2; fx, fy = (X, Y) if p < .5 else (540, 900); w, hh = RONG / z, CAO / z; x0, y0 = min(max(fx - w / 2, 0), RONG - w), min(max(fy - hh / 2, 0), CAO - hh); im = im.resize((RONG, CAO), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + hh))
            if abs(p - .5) < .2: im = im.filter(ImageFilter.GaussianBlur(14 * (1 - abs(p - .5) / .2)))
        else: s = a or b; cc[1](s.getCanvas(), p); im = _thu(s)
    else: s, _ = _ve_canh(i, max(0, t)); im = _thu(s)
    if chu: s = skia.Surface(RONG, CAO); c = s.getCanvas(); phu_de(c, gt); L = Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)); im = im.convert("RGBA"); im.alpha_composite(L); im = im.convert("RGB")
    return im
CHE_ = [(0, 0, 1080, 201), (894, 878, 1080, 1778), (0, 1470, 894, 1785), (0, 1785, 1080, 1920)]
def chay():
    """canh.py - 1,2.5,8 : ảnh tĩnh (CHE=1 phủ vùng TikTok che).  canh.py hinh.mp4 [a b] : dựng khung a..b."""
    if sys.argv[1] == "-":
        for g in sys.argv[2].split(","):
            im = khung_hinh(float(g))
            if os.environ.get("CHE"): l = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(l); [d.rectangle(o, fill=(230, 30, 60, 90)) for o in CHE_]; im = im.convert("RGBA"); im.alpha_composite(l); im = im.convert("RGB")
            im.save(f"{VD}/st_{float(g):06.2f}.jpg", quality=88)
        return
    n = int(TOTAL * FPS_); a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, n); b = min(b, n)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{RONG}x{CAO}", "-r", str(FPS_), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-threads", "2", sys.argv[1]], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(khung_hinh(f / FPS_).tobytes())
    p.stdin.close(); sys.exit(p.wait())
def ghi_gio(tieng, nhac, lang=()):
    json.dump({"total": int(TOTAL * FPS_) / FPS_, "nhip": 1, "vo": [[SC_START[i] + a for a, _ in s] for i, s in enumerate(SENT)], "events": sorted([max(0, moc(i, j, m)), k, (x[0] if x else 1.0), (x[1] if len(x) > 1 else 0)] for i, j, m, k, *x in tieng), "nen": [[SC_START[i], SC_START[i] + SC_LEN[i], *v] for i, v in sorted(globals().get("NEN_TIENG", {}).items())], "lang": [list(q) for q in lang], "nhac": [[SC_START[i], m] for i, m in sorted(nhac.items())]}, open(f"{VD}/timeline.json", "w"))
